import 'package:flutter/material.dart' hide Text;
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/screens/opi_practice_screen.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  final korea = RegExp('Hàn Quốc|Busan|Jeju|kim chi');
  setUp(() => SharedPreferences.setMockInitialValues({}));
  tearDown(() {
    UiLang.code = 'ko';
    OpiPractice.clear();
  });

  test('한국어 화면은 원래 17개 주제 그대로', () async {
    UiLang.code = 'ko';
    final t = await OpiPractice.load();
    expect(t.length, 17);
    expect(t.last['id'], 'korea');
    expect(t.any((x) => x['replace'] != null), isFalse);
  });

  test('다른 화면 언어 — 한국 기준 주제 8개가 바뀌고 틀·보기에 한국이 남지 않는다', () async {
    UiLang.code = 'de';
    final t = await OpiPractice.load();
    expect(t.length, 17);
    expect(t.where((x) => x['replace'] != null).length, 8);
    expect(t.last['id'], 'mycountry');
    for (final x in t) {
      expect(korea.hasMatch('$x'), isFalse, reason: '${x['id']}');
    }
    expect(OpiPractice.countriesFor('de', null).first['ko'], '독일');
    expect(OpiPractice.countriesFor('de', '페루').first['ko'], '페루');
    final slots = {for (final s in t.first['slots'] as List) s['id'] as String: s};
    expect(OpiPractice.fillVi('Tôi đến từ {country}, hiện nay tôi đang sống ở {city}.', slots, {'country': '오스트리아', 'city': 'Vienna'}), 'Tôi đến từ Áo, hiện nay tôi đang sống ở Viên.');
    expect(OpiPractice.fillVi('{when} tôi đã đi.', {'when': {'options': [{'ko': '작년에', 'vi': 'năm ngoái'}]}}, {'when': '작년에'}), 'Năm ngoái tôi đã đi.');
    expect(OpiPractice.fillVi('Tôi đến từ {country}.', slots, {'country': 'Malta'}), 'Tôi đến từ Malta.');
  });

  testWidgets('나라 → 그 나라 도시 → 답안, 나라를 바꾸면 도시 보기도 바뀐다', (tester) async {
    UiLang.code = 'de';
    late Map<String, dynamic> home;
    await tester.runAsync(() async => home = (await OpiPractice.load()).firstWhere((t) => t['id'] == 'hometown'));
    tester.view.physicalSize = const Size(1200, 9000);
    addTearDown(tester.view.reset);
    await tester.pumpWidget(MaterialApp(home: OpiPracticeScreen(topic: home)));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const ValueKey('opi-level-upgraded')));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const ValueKey('opi-opt-country-독일')));
    await tester.pumpAndSettle();
    expect(find.byKey(const ValueKey('opi-opt-town-Berlin')), findsOneWidget);
    expect(find.byKey(const ValueKey('opi-opt-town-Paris')), findsNothing);
    await tester.enterText(find.byKey(const ValueKey('opi-text')), 'Bonn');
    await tester.tap(find.byKey(const ValueKey('opi-text-ok')));
    await tester.pumpAndSettle();
    await tester.tap(find.byKey(const ValueKey('opi-opt-kind-작은 도시')));
    await tester.pumpAndSettle();
    for (var i = 0; i < 3; i++) {
      await tester.tap(find.byWidgetPredicate((w) => w is ListTile && '${w.key}'.contains('opi-opt-')).first);
      await tester.pumpAndSettle();
    }
    expect(find.text('Tôi sinh ra và lớn lên ở Bonn, một thành phố nhỏ của Đức.'), findsOneWidget);
  });
}
