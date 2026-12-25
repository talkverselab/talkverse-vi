import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/screens/sync_screen.dart';
import 'package:vietnamese_universe/services/content_sync.dart';

/// 그림 내려받기는 묻기 전에 시작하지 않고, 「나중에」·「멈추기」는 정말 멈춘다(12-25).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late Directory dir;
  late List<String> got;
  late Future<bool> Function(String) onFile;

  ContentSync make({int words = 40}) => ContentSync.forTest(
        dir: dir,
        fetch: (url) async => url == ContentSync.wordsManifestUrl
            ? json.encode({'items': [for (var i = 0; i < words; i++) {'key_512': 'vi/512/$i.webp?v=1'}]})
            : json.encode({'items': []}),
        fetchFile: (k) {
          got.add(k);
          return onFile(k);
        },
      );

  setUp(() {
    dir = Directory.systemTemp.createTempSync('sync');
    SharedPreferences.setMockInitialValues({});
    got = [];
    onFile = (_) async => true;
    SyncScreen.done = false;
    ContentSync.instance = make();
  });
  tearDown(() => dir.deleteSync(recursive: true));

  Future<void> open(WidgetTester t, {bool settings = false}) async {
    await t.runAsync(() => ContentSync.instance.init());
    await t.pumpWidget(MaterialApp(home: settings ? const SyncScreen() : const SyncScreen(next: Text('HOME'))));
    for (var i = 0; i < 10; i++) { // 설정에서 열면 목록을 다시 확인한다(파일 읽기 여러 번)
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 20)));
      await t.pump();
    }
  }

  /// 화면에 [f] 가 나올 때까지(최대 20초) — 정한 시간만 기다리면 기계가 바쁠 때 실패한다.
  Future<void> until(WidgetTester t, Finder f) async {
    for (var i = 0; i < 1000 && f.evaluate().isEmpty; i++) {
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 20)));
      await t.pump(const Duration(milliseconds: 20));
    }
  }

  Future<void> tap(WidgetTester t, String s, {String? then}) async {
    await until(t, find.text(s));
    await t.runAsync(() async {
      await t.tap(find.text(s));
      await Future<void>.delayed(const Duration(milliseconds: 200));
    });
    await t.pump();
    if (then != null) await until(t, find.text(then));
    await t.pump(const Duration(seconds: 1));
  }

  testWidgets('묻기만 하고 받지 않는다 → 나중에 = 앱이 열리고, 다음에 켤 때 묻지 않는다', (t) async {
    await open(t);
    await until(t, find.text('파일 40개 · 약 1MB'));
    expect(find.text('파일 40개 · 약 1MB'), findsOneWidget);
    expect(got, isEmpty);
    await tap(t, '나중에', then: 'HOME');
    expect(find.text('HOME'), findsOneWidget);
    expect(got, isEmpty);
    ContentSync.instance = make();
    expect(await t.runAsync(() => ContentSync.instance.init()), isFalse);
    expect(got, isEmpty);
  });

  testWidgets('지금 받기 → 다 받으면 앱이 열리고 다시 묻지 않는다', (t) async {
    await open(t);
    await tap(t, '지금 받기', then: 'HOME');
    expect(got.length, 40);
    expect(find.text('HOME'), findsOneWidget);
    ContentSync.instance = make();
    expect(await t.runAsync(() => ContentSync.instance.init()), isFalse);
  });

  testWidgets('받다가 멈추면 더 받지 않고, 설정에서 남은 것만 이어 받는다', (t) async {
    final gate = Completer<bool>();
    onFile = (k) => got.length <= 10 ? Future.value(true) : gate.future;
    await open(t);
    await tap(t, '지금 받기', then: '그림과 음성을 내려받는 중');
    expect(find.text('그림과 음성을 내려받는 중'), findsOneWidget);
    await tap(t, '멈추고 앱 열기', then: 'HOME');
    expect(find.text('HOME'), findsOneWidget);
    final n = got.length;
    await t.runAsync(() async {
      gate.complete(false);
      await Future<void>.delayed(const Duration(milliseconds: 100));
    });
    expect(got.length, n);
    expect(ContentSync.instance.progress.value.running, isFalse);

    got.clear();
    onFile = (_) async => true;
    await t.pumpWidget(const SizedBox());
    await open(t, settings: true);
    await until(t, find.text('파일 30개 · 약 1MB'));
    expect(find.text('파일 30개 · 약 1MB'), findsOneWidget);
    expect(got, isEmpty);
    await tap(t, '지금 받기', then: '그림과 음성을 모두 받았어요');
    expect(got.length, 30);
    expect(find.text('그림과 음성을 모두 받았어요'), findsOneWidget);
  });

  testWidgets('인터넷이 끊기면 그만두고 다시 받기를 보인다', (t) async {
    onFile = (_) async => false;
    await open(t);
    await tap(t, '지금 받기', then: '다시 받기');
    expect(find.text('다시 받기'), findsOneWidget);
    expect(got.length, lessThan(40));
  });

  testWidgets('받기→멈춤→받기→멈춤을 빨리 누르면 멈춘 채로 있고, 마지막이 받기면 받는다', (t) async {
    await t.runAsync(() async {
      final gates = <Completer<bool>>[];
      onFile = (_) {
        gates.add(Completer<bool>());
        return gates.last.future;
      };
      final c = ContentSync.instance;
      await c.init();
      Future<void> settle() => Future<void>.delayed(const Duration(milliseconds: 50));
      final a = c.download();
      await settle();
      final l1 = c.later();
      final b = c.download();
      final l2 = c.later();
      final n = got.length;
      for (final g in gates) {
        g.complete(false);
      }
      await Future.wait([a, b, l1, l2]);
      await settle();
      expect(got.length, n);
      expect(c.progress.value.running, isFalse);
      ContentSync.instance = make();
      expect(await ContentSync.instance.init(), isFalse); // 「나중에」가 남아 있다

      gates.clear();
      final d = ContentSync.instance;
      final e = d.download();
      await settle();
      final l3 = d.later();
      final f = d.download();
      onFile = (_) async => true;
      for (final g in gates) {
        g.complete(false);
      }
      await Future.wait([e, l3, f]);
      expect(d.progress.value.phase, 'done');
      expect((await SharedPreferences.getInstance()).getBool('vi_art_later_v1'), isNull);
    });
  });

  testWidgets('설정에서 멈추고 바로 다시 받아도 「못 받은 것이 있어요」가 뜨지 않는다', (t) async {
    var gate = Completer<bool>();
    onFile = (_) => gate.future;
    await open(t, settings: true);
    await tap(t, '지금 받기');
    final old = gate;
    await t.tap(find.text('멈추기'));
    await t.pump();
    expect(find.text('아직 못 받은 것이 있어요'), findsNothing);
    final again = ContentSync.instance.download(); // 화면이 바뀌기 전에 다시
    gate = Completer<bool>();
    old.complete(false);
    for (var i = 0; i < 10; i++) {
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 20)));
      await t.pump();
      expect(find.text('아직 못 받은 것이 있어요'), findsNothing);
      expect(find.text('그림과 음성을 내려받는 중'), findsOneWidget);
    }
    gate.complete(true);
    var done = false;
    unawaited(again.whenComplete(() => done = true));
    for (var i = 0; i < 500 && !done; i++) { // 기계가 바쁘면 0.2초로 모자라 `await again` 이 영영 멈췄다
      await t.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 20)));
      await t.pump();
    }
    expect(done, isTrue);
    await t.pump();
    expect(find.text('그림과 음성을 모두 받았어요'), findsOneWidget);
  });

  test('다 받은 뒤 성별·방언을 바꿔도 켤 때 다시 묻지 않고, 설정에는 남은 것이 보인다', () async {
    ContentSync mk() => ContentSync.forTest(
          dir: dir,
          fetch: (url) async => json.encode({
            'items': [
              if (ContentSync.audioManifestUrls.values.contains(url))
                for (final v in ['m', 'f']) {'episode': 'e', 'turn': 1, 'voice': v, 'key': 'audio/${url.hashCode}/$v.mp4?v=1'},
            ],
          }),
          fetchFile: (_) async => true,
        );
    final a = mk();
    expect(await a.init(), isTrue);
    await a.download();
    for (final (r, f) in [('south', true), ('north', false)]) {
      final b = mk();
      expect(await b.init(region: r, female: f), isFalse, reason: '$r $f');
      expect(b.estimate.$1, 1);
      expect(b.progress.value.phase, 'download');
    }
  });

  testWidgets('묻는 화면·설정 화면이 모든 화면 언어로 나오고 작은 폰에서도 넘치지 않는다', (t) async {
    t.view.physicalSize = const Size(320, 568);
    t.view.devicePixelRatio = 1;
    addTearDown(t.view.reset);
    addTearDown(() => UiLang.set('ko'));
    final hangul = RegExp('[가-힣]');
    for (final (code, _, _) in UiLang.langs.skip(1)) {
      await t.runAsync(() => UiLang.set(code));
      expect(UiLang.code, code);
      for (final settings in [false, true]) {
        await open(t, settings: settings);
        for (final w in t.allWidgets.whereType<RichText>()) {
          expect(w.text.toPlainText().contains(hangul), isFalse, reason: '$code: ${w.text.toPlainText()}');
        }
        expect(t.takeException(), isNull, reason: code);
        await t.pumpWidget(const SizedBox());
      }
      for (final k in ['받는 중 3 / 9', '파일 9,000개 · 약 240MB', '멈추고 앱 열기', '아직 못 받은 것이 있어요', '그림과 음성을 모두 받았어요', '탭해서 남은 것 받기']) {
        expect(UiLang.tr(k).contains(hangul), isFalse, reason: '$code $k');
      }
      expect(UiLang.tr('파일 90개 · 약 7MB'), allOf(contains('90'), contains('7')));
    }
  });
}
