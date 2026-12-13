// 화면 잘림·넘침 점검(uk 12-11 「버튼 짤리고 이런거 다 수정해줘」) — 주요 화면을 차례로 찍고,
// 넘침(RenderFlex overflowed 등)은 `OVERFLOW:<컷>:<내용>` 줄로 남긴다.
// 실행: python3 tools/pane_shots.py <UDID> <출력폴더> integration_test/layout_audit_test.dart
//   화면 언어·글자 크기: flutter drive 에 --dart-define=AUDIT_LANG=en --dart-define=AUDIT_SCALE=1.3
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:vietnamese_universe/core/display_feature_inset.dart';
import 'package:vietnamese_universe/core/app_prefs.dart';
import 'package:vietnamese_universe/core/embed_env.dart';
import 'package:vietnamese_universe/core/theme.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/screens/alphabet_screen.dart';
import 'package:vietnamese_universe/screens/appendix_screen.dart';
import 'package:vietnamese_universe/screens/dialect_select_screen.dart';
import 'package:vietnamese_universe/screens/home_shell_screen.dart';
import 'package:vietnamese_universe/screens/paywall_screen.dart';
import 'package:vietnamese_universe/screens/tone_drill_screen.dart';
import 'package:vietnamese_universe/screens/ui_lang_select_screen.dart';
import 'package:vietnamese_universe/screens/word_flashcard_screen.dart';
import 'package:vietnamese_universe/screens/word_freq_screen.dart';

const _lang = String.fromEnvironment('AUDIT_LANG', defaultValue: 'ko');
const _scale = String.fromEnvironment('AUDIT_SCALE', defaultValue: '1.0');
const _land = bool.fromEnvironment('AUDIT_LAND'); // 시뮬레이터를 돌릴 수 없어 가로 크기를 화면에 덮어씌운다(찍힌 그림은 위쪽이 잘려 보임)

void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  binding.framePolicy = LiveTestWidgetsFlutterBindingFramePolicy.fullyLive;
  var cur = 'start';
  final seen = <String>{};

  Future<void> wait(WidgetTester t, int ms) async {
    final end = DateTime.now().add(Duration(milliseconds: ms));
    while (DateTime.now().isBefore(end)) {
      await t.pump(const Duration(milliseconds: 100));
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
  }

  Future<void> shot(WidgetTester t, String name) async {
    cur = name;
    await wait(t, 1800);
    // ignore: avoid_print
    print('SHOT:$name');
    await wait(t, 2200);
  }

  Future<void> step(String name, Future<void> Function() f) async {
    try {
      await f();
    } catch (e) {
      // ignore: avoid_print
      print('SKIP:$name ${'$e'.split('\n').first}');
    }
  }

  final navKey = GlobalKey<NavigatorState>();
  Future<void> push(WidgetTester t, Widget w, {int ms = 3000}) async {
    navKey.currentState!.push(MaterialPageRoute<void>(builder: (_) => w));
    await wait(t, ms);
  }

  Future<void> back(WidgetTester t) async {
    while (navKey.currentState!.canPop()) {
      navKey.currentState!.pop();
      await wait(t, 500);
    }
  }

  Future<void> down(WidgetTester t) async {
    final s = find.byType(Scrollable);
    if (s.evaluate().isEmpty) return;
    await t.drag(s.last, const Offset(0, -1200));
    await wait(t, 800);
  }

  testWidgets('layout audit', timeout: const Timeout(Duration(minutes: 15)), (t) async {
    final prev = FlutterError.onError;
    FlutterError.onError = (d) {
      final m = d.exceptionAsString().split('\n').first;
      if (seen.add('$cur|$m')) {
        // ignore: avoid_print
        print('OVERFLOW:$cur:$m ${d.context?.toDescription() ?? ''}');
        final where = d.toString().split('\n').where((l) => l.contains('file:///') || l.contains('creator:')).take(3);
        for (final l in where) {
          // ignore: avoid_print
          print('OVERFLOW_AT:$cur:${l.trim()}');
        }
      }
    };
    AlphabetScreen.muted = true;
    Embed.onSwitchLanguage = () {}; // 통합 앱처럼 맨 위 왼쪽 언어 고르기 단추를 띄운다
    await AppPrefs.load();
    await AppPrefs.setDialect(Dialect.south);
    await UiLang.init();
    await UiLang.set(_lang);
    await wait(t, _lang == 'ko' ? 2000 : 8000);
    final sc = double.parse(_scale);
    if (_land) {
      final p = t.view.physicalSize;
      if (p.height > p.width) t.view.physicalSize = Size(p.height, p.width);
    }
    await t.pumpWidget(MaterialApp(
      navigatorKey: navKey,
      theme: AppTheme.light(),
      // 앱(embed.dart)과 같은 맨 바깥 틀 — 두 화면 기기·좌우 시스템 여백
      builder: (c, child) => DisplayFeatureInset(
        child: MediaQuery(
          data: MediaQuery.of(c).copyWith(textScaler: TextScaler.linear(sc)),
          child: child!,
        ),
      ),
      home: const HomeShellScreen(),
    ));
    await wait(t, 2500);

    await step('home', () async {
      await shot(t, '01_home');
      await down(t);
      await shot(t, '02_home_lower');
    });
    final tabs = [
      (Icons.style_outlined, '03_review'),
      (Icons.explore_outlined, '04_explore'),
      (Icons.emoji_events_outlined, '05_progress'),
      (Icons.person_outline, '06_profile'),
    ];
    for (final tb in tabs) {
      await step(tb.$2, () async {
        await t.tap(find.byIcon(tb.$1).first);
        await wait(t, 1500);
        await shot(t, tb.$2);
        await down(t);
        await shot(t, '${tb.$2}_lower');
      });
    }
    await step('tab_back', () async {
      await t.tap(find.byIcon(Icons.menu_book_outlined).first);
      await wait(t, 800);
    });
    await step('dialect', () async {
      await push(t, const DialectSelectScreen(reselect: true));
      await shot(t, '07_dialect');
      await back(t);
    });
    await step('uilang', () async {
      await push(t, const UiLangSelectScreen());
      await shot(t, '08_uilang');
      await back(t);
    });
    await step('words', () async {
      await push(t, const WordFreqScreen(), ms: 4000);
      await shot(t, '09_words');
      await down(t);
      await shot(t, '10_words_lower');
      await back(t);
    });
    await step('flashcard', () async {
      await push(t, const WordFlashcardScreen(title: 'Thử', cards: [
        WordCard('xin chào', '씬 짜오', '안녕하세요'),
        WordCard('cảm ơn', '깜 언', '고맙습니다'),
        WordCard('không sao đâu', '콩 싸오 더우', '괜찮아요'),
      ]));
      await shot(t, '11_flashcard');
      await back(t);
    });
    await step('tone', () async {
      await push(t, const ToneDrillHubScreen());
      await shot(t, '12_tone');
      await down(t);
      await shot(t, '13_tone_lower');
      await back(t);
    });
    await step('alphabet', () async {
      await push(t, const AlphabetScreen());
      await shot(t, '14_alphabet');
      await back(t);
    });
    await step('appendix', () async {
      await push(t, const AppendixScreen(), ms: 4000);
      await shot(t, '15_appendix');
      await down(t);
      await shot(t, '16_appendix_lower');
      await back(t);
    });
    await step('paywall', () async {
      PaywallScreen.show(navKey.currentContext!);
      await wait(t, 4000);
      await shot(t, '17_paywall');
      await down(t);
      await shot(t, '18_paywall_lower');
      await back(t);
    });
    FlutterError.onError = prev;
  });
}
