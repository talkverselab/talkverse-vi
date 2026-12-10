// 영어 화면 네 곳 확인(uk 12-10 READY/EN_SCREEN_CHECK.md) — 화면 언어를 en 으로 두고 언어감각·커리큘럼·글자/성조를 찍는다.
// 어근·접사 화면은 베트남어 앱에 없다.
// 실행: python3 tools/pane_shots.py <아이폰 UDID> <출력폴더> integration_test/en_check_test.dart
// 컷마다 화면에 남은 한글을 `HANGUL:<컷>:<글>` 로 찍는다(로그에서 grep).
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:vietnamese_universe/core/app_prefs.dart';
import 'package:vietnamese_universe/core/theme.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/screens/alphabet_screen.dart';
import 'package:vietnamese_universe/screens/curriculum_screen.dart';
import 'package:vietnamese_universe/screens/sense_course_screen.dart';
import 'package:vietnamese_universe/screens/tone_drill_screen.dart';

void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  binding.framePolicy = LiveTestWidgetsFlutterBindingFramePolicy.fullyLive;
  final hangul = RegExp(r'[가-힣]');

  Future<void> wait(WidgetTester t, int ms) async {
    final end = DateTime.now().add(Duration(milliseconds: ms));
    while (DateTime.now().isBefore(end)) {
      await t.pump(const Duration(milliseconds: 100));
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
  }

  void scan(WidgetTester t, String name) {
    final seen = <String>{};
    for (final e in find.byType(RichText).evaluate()) {
      final s = (e.widget as RichText).text.toPlainText();
      if (hangul.hasMatch(s) && seen.add(s)) {
        // ignore: avoid_print
        print('HANGUL:$name:${s.replaceAll('\n', ' ')}');
      }
    }
  }

  Future<void> shot(WidgetTester t, String name) async {
    await wait(t, 1800);
    scan(t, name);
    // ignore: avoid_print
    print('SHOT:$name');
    await wait(t, 2500);
  }

  Future<void> step(String name, Future<void> Function() f) async {
    try {
      await f();
    } catch (e) {
      // ignore: avoid_print
      print('SKIP:$name $e');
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
    await t.drag(find.byType(Scrollable).first, const Offset(0, -650));
    await wait(t, 800);
  }

  testWidgets('en check', timeout: const Timeout(Duration(minutes: 12)), (t) async {
    AlphabetScreen.muted = true;
    await AppPrefs.load();
    await AppPrefs.setDialect(Dialect.south);
    await UiLang.init();
    await UiLang.set('en');
    await wait(t, 10000); // 서버 뜻풀이 묶음(en) 받기
    await t.pumpWidget(MaterialApp(navigatorKey: navKey, theme: AppTheme.light(), home: const Scaffold(body: SizedBox())));
    await wait(t, 1000);

    await step('sense', () async {
      await push(t, const SenseCourseScreen(), ms: 4000);
      await shot(t, '01_sense_list');
      await down(t);
      await shot(t, '02_sense_list_lower');
      await back(t);
      await push(t, const SenseLessonScreen(index: 0), ms: 5000);
      await shot(t, '03_sense_lesson');
      await down(t);
      await shot(t, '04_sense_lesson_lower');
      await back(t);
      await push(t, const SenseLessonScreen(index: 5), ms: 5000);
      await down(t);
      await shot(t, '05_sense_lesson6_lower');
      await back(t);
    });
    await step('curriculum', () async {
      await push(t, const CurriculumScreen(), ms: 4000);
      await shot(t, '06_curriculum');
      await back(t);
    });
    await step('alphabet', () async {
      await push(t, const AlphabetScreen(), ms: 3000);
      await shot(t, '07_alphabet_letters');
      await t.tap(find.byKey(const ValueKey('alpha-step-3')));
      await wait(t, 1200);
      await shot(t, '08_alphabet_tones');
      await back(t);
    });
    await step('tone', () async {
      await push(t, const ToneDrillHubScreen(), ms: 3000);
      await shot(t, '09_tone_drill');
      await back(t);
    });
  });
}
