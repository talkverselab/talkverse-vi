import 'dart:convert';
import 'dart:io';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/embed_env.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';

/// 그림 글자·제목·숫자를 이어 붙인 글이 넓은 틀(「{0}일」「{0}개」)에 먼저 걸려 깨지지 않는다 — 모든 화면 언어(2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  test('팁·메모·회화 제목·문장 뜻을 이어 붙인 글이 모두 온전히 옮겨진다', () async {
    final dir = Directory.systemTemp.createTempSync('vi_lead');
    addTearDown(() => dir.deleteSync(recursive: true));
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger.setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path);
    SharedPreferences.setMockInitialValues({});
    dynamic read(String f) => jsonDecode(File('assets/data/$f').readAsStringSync());
    final tips = <String>{}, titles = <String>{}, kos = <String>{};
    void dig(dynamic o) {
      if (o is Map) {
        for (final k in ['tip', 'note']) if (o[k] is String && (o[k] as String).isNotEmpty) tips.add(o[k]);
        o.values.forEach(dig);
      } else if (o is List) o.forEach(dig);
    }
    dig(read('grammar/sense_course.json'));
    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'))) {
      final j = jsonDecode(f.readAsStringSync());
      if (j['turns'] == null) continue;
      titles.add(j['title']);
      for (final t in j['turns']) { kos.add(t['ko']); if (t['ko_f'] != null) kos.add(t['ko_f']); if ((t['note'] ?? '') != '') tips.add(t['note']); }
    }
    kos.removeWhere((k) => k.contains('{'));
    final han = RegExp('[가-힣]');
    Map<String, String> source(String c) {
      final ui = (read('i18n/$c.json')['s'] as Map).keys.toSet();
      final out = <String, String>{};
      for (final f in Directory('data/i18n/content_tr/$c').listSync().whereType<File>().where((f) => f.path.endsWith('.json')).toList()..sort((a, b) => a.path.compareTo(b.path))) {
        (jsonDecode(f.readAsStringSync()) as Map).forEach((k, v) {
          if (v is String && v.isNotEmpty && !ui.contains(k) && !(k as String).contains('{name}')) out[k] = v;
        });
      }
      return out;
    }
    expect(tips.length, greaterThan(200));
    expect(titles.length, greaterThan(200));
    for (final c in UiLang.langs.map((l) => l.$1)) {
      if (c == 'ko') continue;
      for (final x in {c, 'en'}) {
        File('${dir.path}/${pk('i18n_content')}_$x.json').writeAsStringSync(jsonEncode({'s': source(x), 't': [], 'c': {}}));
      }
      await UiLang.set(c);
      final j = read('i18n/$c.json');
      final tpl = {for (final e in j['t']) e[0] as String: e[1] as String};
      final bad = <String, List<String>>{};
      void chk(String name, String raw, String want) {
        final got = UiLang.tr(raw);
        if (got != want) (bad[name] ??= []).add('$raw => $got');
        else if (han.hasMatch(got)) (bad['$name/한글'] ??= []).add('$raw => $got');
      }
      String fill(String p, List<String> a) {
        var o = tpl[p];
        if (o == null) return '틀 없음 $p';
        for (var i = 0; i < a.length; i++) o = o!.replaceAll('{$i}', UiLang.tr(a[i]));
        return o!;
      }
      for (final t in tips) chk('💡', '💡 $t', '💡 ${UiLang.tr(t)}');
      for (final t in titles) {
        chk('☕', '☕ $t', '☕ ${UiLang.tr(t)}');
        chk('말하기 연습', '말하기 연습 · $t', fill('말하기 연습 · {0}', [t]));
        chk('단계', '$t · 2단계', fill('{0} · {1}단계', [t, '2']));
      }
      for (final t in kos) {
        final g = UiLang.tr(t);
        if (han.hasMatch(g)) (bad['뜻 한글'] ??= []).add('$t => $g');
        chk('인식', '$t\n인식: abc', fill('{0}\n인식: {1}', [t, 'abc']));
      }
      expect(bad, isEmpty, reason: c);
    }
    await UiLang.set('ko');
  });
}
