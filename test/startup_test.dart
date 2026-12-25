import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:vietnamese_universe/core/embed_env.dart';
import 'package:vietnamese_universe/core/ui_lang.dart';
import 'package:vietnamese_universe/embed.dart';
import 'package:vietnamese_universe/screens/boot_screen.dart';
import 'package:vietnamese_universe/screens/splash_screen.dart';
import 'package:vietnamese_universe/screens/ui_lang_select_screen.dart';
import 'package:vietnamese_universe/services/script_sync.dart';

/// 켤 때 서버가 느려도 첫 화면은 바로 그려지고, 기다리는 한도를 넘기면 앱이 열린다(12-25) — 단독 앱·통합 앱 둘 다.
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late Directory dir;
  setUp(() {
    dir = Directory.systemTemp.createTempSync('startup');
    TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger
        .setMockMethodCallHandler(const MethodChannel('plugins.flutter.io/path_provider'), (_) async => dir.path);
    SharedPreferences.setMockInitialValues({});
    resetEmbedForTest();
  });
  tearDown(() {
    Embed.embedded = false;
    if (dir.existsSync()) dir.deleteSync(recursive: true);
  });

  testWidgets('첫 화면은 아무 준비 없이 그려진다', (t) async {
    await t.pumpWidget(const BootScreen());
    expect(find.text('Tiếng Việt'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsOneWidget);
    expect(t.takeException(), isNull);
  });

  for (final embedded in [false, true]) {
    testWidgets('서버가 대답하지 않아도 준비가 끝나고 첫 화면이 나오며, 한도 뒤에는 앱이 열린다 — ${embedded ? '통합' : '단독'} 앱', (t) async {
      ScriptSync.instance = ScriptSync.forTest(dir: dir, fetch: (_) => Completer<String?>().future, baseline: {'rev': 1, 'files': {}}); // 영영 대답 없음
      await t.runAsync(() async {
        final sw = Stopwatch()..start();
        await embedInit(embedded: embedded).timeout(const Duration(seconds: 2)); // 서버를 기다리면 여기서 걸린다
        await t.pumpWidget(embedApp());
        expect(find.byType(BootScreen), findsOneWidget);
        expect(sw.elapsed, lessThan(ScriptSync.startupWait));
        await Future<void>.delayed(ScriptSync.startupWait + const Duration(milliseconds: 500));
      });
      await t.pump();
      expect(find.byType(BootScreen), findsNothing);
      expect(find.byType(embedded ? SplashScreen : UiLangSelectScreen), findsOneWidget);
      await t.pumpWidget(const SizedBox());
      await t.pump(const Duration(seconds: 3)); // 스플래시 타이머
    });
  }

  test('기기 상태를 읽는 중에 서버 확인을 시작해도 건너뛰지 않는다', () async {
    var asked = 0;
    final s = ScriptSync.forTest(dir: dir, baseline: {'rev': 1, 'files': {}}, fetch: (_) async {
      asked++;
      return json.encode({'rev': 1, 'files': {}});
    });
    File('${dir.path}/state.json').writeAsStringSync(json.encode({'rev': 5, 'files': {}, 'removed': []}));
    final first = s.init(); // 아직 읽는 중
    await s.init();
    expect(s.rev, 5); // 두 번째 호출도 다 읽힌 뒤에 돌아온다
    await first;
    await s.refresh();
    expect(asked, 1);
  });

  test('앱 안 그림은 모두 통합 앱 경로를 쓴다', () {
    for (final f in Directory('lib').listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.dart'))) {
      final s = f.readAsStringSync();
      for (final m in RegExp(r'Image\.asset\(|AssetImage\(').allMatches(s)) {
        final call = s.substring(m.start, (m.start + 420).clamp(0, s.length));
        expect(call.contains('package: assetPackage') || call.contains('assetPath('), isTrue, reason: '${f.path}: $call');
      }
    }
  });

  test('늦게 온 새 원고 — 떠 있는 목록에 알리고 번역도 다시 읽는다', () async {
    const text = '{"s":{"늦게 온 말":"late words"}}';
    final sha = sha1.convert(utf8.encode(text)).toString().substring(0, 12);
    final gate = Completer<void>();
    ScriptSync.instance = ScriptSync.forTest(
      dir: dir,
      baseline: {'rev': 1, 'files': {}},
      fetch: (url) async {
        await gate.future;
        return url.endsWith('/index.json') ? json.encode({'rev': 2, 'files': {'i18n/en.json': sha}}) : text;
      },
    );
    final before = ScriptSync.applied.value;
    await embedInit();
    expect(UiLang.code, 'en');
    expect(UiLang.tr('늦게 온 말'), '늦게 온 말');
    await Future<void>.delayed(ScriptSync.startupWait + const Duration(milliseconds: 300)); // 앱이 이미 열린 뒤
    final told = Completer<void>();
    void on() => told.complete();
    ScriptSync.applied.addListener(on);
    addTearDown(() => ScriptSync.applied.removeListener(on));
    gate.complete();
    await told.future.timeout(const Duration(seconds: 5));
    expect(ScriptSync.applied.value, before + 1);
    expect(UiLang.tr('늦게 온 말'), 'late words');
  });
}
