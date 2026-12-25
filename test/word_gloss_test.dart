import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/embed_env.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/services/art_service.dart';
import 'package:vietnamese_universe/widgets/lemma_chips.dart';

/// 낱말 뜻이 엉뚱하게 나오지 않게(2026-12-26) — 화면 문구 번역·두 번 찾기·그림 목록의 옛 뜻.
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final dir = Directory.systemTemp.createTempSync('vi_gloss');
  setUpAll(() => TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
      .setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path));
  tearDownAll(() async {
    await UiLang.set('ko');
    dir.deleteSync(recursive: true);
  });

  dynamic read(String f) => jsonDecode(File('assets/data/$f').readAsStringSync());
  final words = <Map<String, dynamic>>[
    for (final f in ['cliff/words_vi.json', 'freq/freq_vi.json', 'wordsets/csat_vi.json']) ...(read(f)['words'] as List).cast(),
    ...(read('words/vi_conv_words.json')['entries'] as List).cast(),
    for (final u in read('wordsets/opi_vi.json')['units'] as List) ...(u['words'] as List).cast(),
  ];

  test('모든 화면 언어: 낱말 화면에 나올 글자가 낱말 뜻 번역과 같다', () async {
    SharedPreferences.setMockInitialValues({});
    final kos = {for (final w in words) if (w['x'] == null && RegExp('[가-힣]').hasMatch(w['ko'] as String? ?? '')) w['ko'] as String};
    expect(kos.length, greaterThan(3000));
    for (final c in UiLang.langs.map((l) => l.$1)) {
      if (c == 'ko') continue;
      final tr = <String, String>{};
      final files = Directory('data/i18n/content_tr/$c').listSync().whereType<File>().where((f) => f.path.endsWith('.json')).toList()
        ..sort((a, b) => a.path.compareTo(b.path));
      for (final f in files) {
        (jsonDecode(f.readAsStringSync()) as Map<String, dynamic>).forEach((k, v) {
          if (v is String && v.isNotEmpty) tr[k] = v;
        });
      }
      final gloss = {for (final k in kos) if (tr[k] != null) k: tr[k]!};
      File('${dir.path}/${pk('i18n_content')}_$c.json').writeAsStringSync(jsonEncode({'s': {}, 't': [], 'c': gloss}));
      await UiLang.set(c);
      for (final k in kos) {
        expect(gloss[k], isNotNull, reason: '$c 번역 없음: $k');
        expect(UiLang.show(UiLang.trWord(k)), gloss[k], reason: '$c $k');
      }
    }
  });

  test('낱말 창·카드는 뜻을 화면 문구가 아니라 낱말 뜻 번역으로 찾는다', () {
    final bad = <String>[];
    for (final f in ['lib/widgets/lemma_chips.dart', 'lib/widgets/episode_word_intro.dart', 'lib/screens/word_freq_screen.dart', 'lib/screens/word_flashcard_screen.dart', 'lib/screens/word_quiz_screen.dart', 'lib/screens/tone_drill_screen.dart', 'lib/screens/alphabet_screen.dart']) {
      for (final m in RegExp(r'(Text\((w|c|word|art)\.ko\b|UiLang\.tr\(w\.ko\)|Text\(gloss!?[,.)])[^\n]*').allMatches(File(f).readAsStringSync())) {
        bad.add('$f ${m[0]}');
      }
    }
    expect(bad, isEmpty);
  });

  test('회화 낱말 칩의 뜻은 그림 목록보다 단어장이 먼저', () async {
    SharedPreferences.setMockInitialValues({
      pk('art_manifest_vi_v1'): jsonEncode({
        'base': 'https://x/',
        'items': [
          {'word': 'rút', 'ko': '줄어들다', 'reading': '룻', 'key_512': 'a.webp', 'key_1024': 'a.webp'},
          {'word': 'chỉ-có-그림', 'ko': '그림만', 'reading': '', 'key_512': 'b.webp', 'key_1024': 'b.webp'},
        ]
      }),
      pk('art_manifest_vi_at'): DateTime.now().millisecondsSinceEpoch,
    });
    final w = await ArtService.instance.word('rút');
    expect(w!.ko, words.firstWhere((x) => x['word'] == 'rút')['ko']);
    expect(w.url, 'https://x/a.webp');
    expect((await ArtService.instance.word('chỉ-có-그림'))!.ko, '그림만');
  });

  test('회화 낱말 칩은 모두 그 문장에 순서대로 있다', () {
    final word = RegExp(r"[\p{L}\p{M}\p{N}]+(?:[-'][\p{L}\p{M}\p{N}]+)*", unicode: true);
    List<String> w(String s) => [for (final m in word.allMatches(s.toLowerCase())) m[0]!];
    final bad = <String>[];
    var n = 0;
    void dig(dynamic o, String f) {
      if (o is List) {
        for (final v in o) dig(v, f);
      } else if (o is Map) {
        for (final (lk, tk) in [('lemmas', 'tl'), ('lemmas_f', 'tl_f')]) {
          if (o[lk] is! List) continue;
          final t = w((o[tk] ?? o['tl']) as String);
          var from = 0;
          for (final l in o[lk] as List) {
            n++;
            final k = w(l[0] as String);
            var at = -1;
            for (var i = from; k.isNotEmpty && i + k.length <= t.length; i++) {
              if ([for (var j = 0; j < k.length; j++) t[i + j] == k[j]].every((x) => x)) {
                at = i;
                break;
              }
            }
            if (at < 0) {
              bad.add('$f ${o['num']} ${l[0]}');
            } else {
              from = at + k.length;
            }
          }
        }
        for (final v in o.values) dig(v, f);
      }
    }

    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'))) {
      dig(jsonDecode(f.readAsStringSync()), f.path);
    }
    expect(n, greaterThan(20000));
    expect(bad, isEmpty);
  });

  test('칩의 짧은 뜻은 괄호 안에서 잘리지 않는다', () {
    expect(shortGloss('만(10,000)'), '만(10,000)');
    expect(shortGloss('nail (finger, toe) · foundation'), 'nail (finger, toe)');
    expect(shortGloss('(그림·편지 단위) · 압박'), '(그림·편지 단위)');
    expect(shortGloss('食べ物、料理'), '食べ物');
    expect(shortGloss(' 물 '), '물');
  });

  test('「이 편의 핵심 표현」은 모두 그 편의 대사에 있다(남자·여자 판)', () {
    final word = RegExp(r"[\p{L}\p{M}\p{N}]+(?:[-'][\p{L}\p{M}\p{N}]+)*", unicode: true);
    String w(String s) => ' ${[for (final m in word.allMatches(s.replaceAll(RegExp(r'\{[^}]*\}'), ' ').toLowerCase())) m[0]!].join(' ')} ';
    final bad = <String>[];
    var n = 0;
    for (final f in Directory('assets/data/dialogues').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.json'))) {
      final j = jsonDecode(f.readAsStringSync()) as Map<String, dynamic>;
      for (final d in (j['turns'] != null ? [j] : (j['dialogues'] as List? ?? const [])).cast<Map<String, dynamic>>()) {
        final turns = ((d['turns'] ?? d['lines']) as List).cast<Map<String, dynamic>>();
        final m = [for (final t in turns) w((t['tl'] ?? t['vi']) as String)];
        final fe = [for (final t in turns) w((t['tl_f'] ?? t['tl'] ?? t['vi']) as String)];
        for (final e in ((d['expressions'] ?? d['targets'] ?? const []) as List).cast<String>()) {
          n++;
          // 「A … B」 꼴은 앞뒤를 차례로 찾는다
          final parts = [for (final p in e.split(RegExp(r'\.{2,}|…|~|\+'))) if (w(p).trim().isNotEmpty) w(p)];
          bool has(String t) {
            var at = 0;
            for (final p in parts) {
              at = t.indexOf(p, at);
              if (at < 0) return false;
              at += p.length - 1;
            }
            return true;
          }

          if (!m.any(has) || !fe.any(has)) bad.add('${d['id']} $e');
        }
      }
    }
    expect(n, greaterThan(2000));
    expect(bad, isEmpty);
  });
}
