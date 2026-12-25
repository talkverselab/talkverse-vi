import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/embed_env.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';

/// 이름이 든 문장 틀 — 고른 화면 언어로 나온다(영어 뜻풀이 틀이 먼저 맞아 영어로 나오던 것, 2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('영어 틀은 고른 언어 틀 뒤에 쓰고, 고른 언어에 없을 때만 쓴다', () async {
    final dir = Directory.systemTemp.createTempSync('vi_tpl');
    addTearDown(() => dir.deleteSync(recursive: true));
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
        .setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path);
    SharedPreferences.setMockInitialValues({});
    void put(String c, List<List<String>> t) => File('${dir.path}/${pk('i18n_content')}_$c.json').writeAsStringSync(jsonEncode({'s': {}, 't': t, 'c': {}}));
    put('en', [['시험 {0}의 방', "{0}'s room"], ['시험 {0}의 집', "{0}'s house"]]);
    put('ja', [['시험 {0}의 방', '{0}の部屋']]);
    await UiLang.set('ja');
    expect(UiLang.tr('시험 Alex의 방'), 'Alexの部屋');
    expect(UiLang.tr('시험 Alex의 집'), "Alex's house");
    await UiLang.set('en');
    expect(UiLang.tr('시험 Alex의 방'), "Alex's room");
    await UiLang.set('ko');
  });

  test('깔린 앱도 고쳐지게 화면 문구 묶음에 그 언어의 이름 틀이 모두 있다', () {
    final names = <String>{
      for (final f in Directory('data/i18n/content_tr/en').listSync().whereType<File>())
        for (final k in (jsonDecode(f.readAsStringSync()) as Map).keys.cast<String>())
          if (k.contains('{name}')) k.replaceAll('{name}', '{0}')
    };
    expect(names.length, greaterThanOrEqualTo(20));
    Map<String, String> pack(String c) => {
          for (final e in (jsonDecode(File('assets/data/i18n/$c.json').readAsStringSync())['t'] as List)) e[0] as String: e[1] as String
        };
    final en = pack('en');
    for (final c in UiLang.langs.map((l) => l.$1)) {
      if (c == 'ko' || c == 'en') continue;
      final t = pack(c);
      for (final k in names) {
        expect(t[k], isNotNull, reason: '$c $k');
        expect(t[k], isNot(en[k]), reason: '$c $k');
      }
    }
  });
}
