// L0 상황 지도 확인 컷(uk L0_MAP_GUIDE 12-13) — 핀 44pt 이상·이름표 겹침을 좁은 화면·듀오에서 본다.
//   python3 tools/pane_shots.py <기기 UDID> <폴더> integration_test/l0_map_test.dart [--dart-define=AUDIT_LANG=en]
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:vietnamese_universe/core/app_prefs.dart';
import 'package:vietnamese_universe/core/display_feature_inset.dart';
import 'package:vietnamese_universe/core/theme.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/screens/l0_course_screen.dart';

const _lang = String.fromEnvironment('AUDIT_LANG', defaultValue: 'ko');

void main() {
  final binding = IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  binding.framePolicy = LiveTestWidgetsFlutterBindingFramePolicy.fullyLive;

  Future<void> wait(WidgetTester t, int ms) async {
    final end = DateTime.now().add(Duration(milliseconds: ms));
    while (DateTime.now().isBefore(end)) {
      await t.pump(const Duration(milliseconds: 100));
      await Future<void>.delayed(const Duration(milliseconds: 100));
    }
  }

  testWidgets('l0 map', timeout: const Timeout(Duration(minutes: 5)), (t) async {
    await AppPrefs.load();
    await AppPrefs.setDialect(Dialect.south);
    await UiLang.init();
    await UiLang.set(_lang);
    await wait(t, _lang == 'ko' ? 2000 : 8000);
    await t.pumpWidget(MaterialApp(
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light(),
      builder: (c, child) => DisplayFeatureInset(child: child!),
      home: const L0CourseScreen(),
    ));
    await wait(t, 5000);
    // 처음 여는 사람에게 뜨는 호칭 고르기 창 닫기
    final later = find.text('나중에');
    if (later.evaluate().isNotEmpty) {
      await t.tap(later.first);
      await wait(t, 1500);
    }
    final map = find.byKey(const ValueKey('l0-map'));
    if (map.evaluate().isNotEmpty) {
      await t.ensureVisible(map);
      await wait(t, 1500);
    }
    // ignore: avoid_print
    print('SHOT:l0_map');
    await wait(t, 3000);
  });
}
