import 'services/usage.dart';
import 'core/display_feature_inset.dart';
import 'dart:io';
import 'dart:ui' show PlatformDispatcher;

import 'screens/sense_course_screen.dart' show SenseCourse;
import 'screens/l0_course_screen.dart' show L0Data;
import 'package:flutter/foundation.dart' show ValueListenable;
import 'package:flutter/material.dart' hide Text;
import 'core/tr_text.dart';
import 'package:path_provider/path_provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'account/account.dart';
import 'account/purchase.dart';
import 'core/app_prefs.dart';
import 'core/embed_env.dart';
import 'core/theme.dart';
import 'data/repositories/dialogue_repository.dart';
import 'screens/boot_screen.dart';
import 'screens/dialogue_home_screen.dart' show Domains;
import 'screens/splash_screen.dart';
import 'screens/start_gate.dart';
import 'screens/sync_screen.dart';
import 'widgets/home_map.dart' show MapPlace;
import 'services/content_sync.dart';
import 'services/script_sync.dart';

/// 임베드 약속(~/talkverse/talkverse-app/EMBED_GUIDE.md, 2026-11-09) — 단독 앱 main() 과 통합 앱이 같은 두 함수를 쓴다.
/// 통합 앱: `await embedInit(embedded: true); … embedApp(onSwitchLanguage: …)`. 단독: main.dart.

/// 켤 때 인터넷으로 하는 일의 결과 — null 이면 아직 하는 중(첫 화면), 끝나면 내려받기 화면을 띄울지.
ValueNotifier<bool?> _startup = ValueNotifier(null);
Future<void>? _init;

/// 가격표 = ~/talkverse/PRICING.md(사용자 확정 2026-11-09, 평생 2026-11-28 인상) — 앱 할인가(30%)·앱 정가. 스토어 등록은 사용자.
const plans = [
  Plan('lang_vi_1m', 1, 3900, 5500),
  Plan('lang_vi_3m', 3, 9000, 12900),
  Plan('lang_vi_1y', 12, 19900, 28500),
  Plan('lang_vi_exam_1m', 1, 5900, 8400, exam: true), // 프로+OPI(12-03)
  Plan('lang_vi_exam_3m', 3, 13500, 19300, exam: true),
  Plan('lang_vi_exam_1y', 12, 29900, 42700, exam: true),
  Plan('lang_vi_life', 0, 65000, 92900), // 2026-11-28 인상(전 49,000 · 69,900)
  Plan('all_1y', 12, 79000, 112900, bundle: true),
  Plan('all_life', 0, 329000, 469000, bundle: true),
];

/// 지금까지의 main() 초기화 전부(runApp 제외). 두 번 불러도 한 번만 돈다.
Future<void> embedInit({bool embedded = false}) => _init ??= _doInit(embedded);

Future<void> _doInit(bool embedded) async {
  WidgetsFlutterBinding.ensureInitialized();
  Embed.embedded = embedded;
  if (!embedded) await migrateStorage();
  await AppPrefs.load();
  Account.load(); // 저장된 로그인 표시 + 뒤에서 토큰 갱신(기다리지 않음)
  Purchase.configure(Embed.code, plans);
  Usage.init().ignore(); // 화면 열람 기록(환불 규정의 열람률) — 실패해도 앱에는 영향 없음
  await UiLang.init(); // 화면 언어(설명 언어) — 앱 안·기기에 받아 둔 묶음만 읽는다(인터넷을 기다리지 않음)
  final startup = _startup = ValueNotifier<bool?>(null);
  _startupWork().then((v) => startup.value = v, onError: (_) => startup.value = false); // 기다리지 않는다 — 첫 화면을 먼저 그린다(12-25)
}

/// 그림 목록을 기다리는 한도. 넘기면 앱을 열고(그림은 주소로 바로 보임), 내려받기는 다음에 켤 때 다시 본다.
const artWait = Duration(seconds: 8);

/// 인터넷이 필요한 시작 일 — 첫 화면을 그린 뒤 둘을 함께 한다. 실패하거나 늦어도 앱은 열린다. 돌려주는 값 = 내려받기 화면을 띄울지.
Future<bool> _startupWork() async {
  // 회화 원고 서버 판(2026-11-18 사용자 지시, 일본어앱과 같게) — 켤 때마다 무조건. startupWait 를 넘으면 앱을 열고 뒤에서 마저 받는다
  Future<void> script() async {
    try {
      await ScriptSync.instance.refresh().then((changed) => changed ? _onNewScript() : null).timeout(ScriptSync.startupWait);
    } catch (_) {}
  }

  // 그림(장면 컷·단어 그림)·회화 음성 기기 내려받기: 버전이 다르면 로딩 화면에서 받고 시작(사용자 지시 2026-11-04)
  Future<bool> art() async {
    try {
      final v = PlatformDispatcher.instance.views.first;
      final large = (v.physicalSize / v.devicePixelRatio).shortestSide >= 600; // 태블릿 = 큰 컷(1168)
      return await ContentSync.instance.init(large: large, region: AppPrefs.regionKey, female: AppPrefs.isFemale).timeout(artWait);
    } catch (_) {
      return false;
    }
  }

  final (_, need) = await (script(), art()).wait;
  return need;
}

/// 서버에서 새 원고를 받았다 — 읽어 둔 것을 버리고, 이미 떠 있는 목록이 다시 읽게 알린다(앱을 연 뒤 늦게 와도).
Future<void> _onNewScript() async {
  DialogueRepository.clearAll();
  SenseCourse.clear(); // 언어감각 새 회차
  L0Data.clear();
  Domains.clear();
  MapPlace.clear();
  await UiLang.reload(); // 새 대사의 번역도 이번 실행부터
  ScriptSync.applied.value++;
}

/// 시험용 — 다시 처음부터 켠 것처럼.
@visibleForTesting
void resetEmbedForTest() => _init = null;

/// runApp 에 넘기는 위젯. onSwitchLanguage 가 있으면 프로필 설정 맨 위에 「다른 언어 배우기」.
Widget embedApp({VoidCallback? onSwitchLanguage}) {
  Embed.onSwitchLanguage = onSwitchLanguage;
  return TalkverseApp(startup: _startup);
}

/// 설계 문서 이름(init/app)으로도 부를 수 있게.
Future<void> init() => embedInit(embedded: true);
Widget app({VoidCallback? onSwitchLanguage}) => embedApp(onSwitchLanguage: onSwitchLanguage);

class TalkverseApp extends StatelessWidget {
  final bool syncFirst;

  /// 켤 때 하는 일의 결과(null = 하는 중 → [BootScreen]). 없으면 [syncFirst] 를 그대로 쓴다.
  final ValueListenable<bool?>? startup;
  const TalkverseApp({super.key, this.syncFirst = false, this.startup});

  static Widget _open(bool sync) {
    final next = Embed.embedded ? const SplashScreen() : const StartGate();
    return sync && !SyncScreen.done ? SyncScreen(next: next) : next;
  }

  @override
  Widget build(BuildContext context) {
    // 화면 언어가 바뀌면 앱을 처음(스플래시)부터 다시 그린다 — const 화면까지 새 언어로 나오게
    return ValueListenableBuilder<String>(
      valueListenable: UiLang.notifier,
      builder: (context, lang, _) => MaterialApp(
        key: ValueKey('app-$lang'),
        title: '베트남어 유니버스',
        scaffoldMessengerKey: AppPrefs.messengerKey,
        debugShowCheckedModeBanner: false,
        theme: AppTheme.light(),
        themeMode: ThemeMode.light,
        // 두 화면 기기(듀오) 가림 — 모든 화면 공통 여백(외부 리뷰 12-13)
        // 아랍어·페르시아어 화면은 오른쪽에서 왼쪽으로(12-13) — 대화상자·메뉴도 이 아래라 함께 바뀐다
        builder: (context, child) => Directionality(
          textDirection: UiLang.isRtl(lang) ? TextDirection.rtl : TextDirection.ltr,
          child: DisplayFeatureInset(child: child ?? const SizedBox.shrink()),
        ),
        // 흐름(단독 앱, 12-08 전 언어 통일): (처음) 내려받기 → 화면 언어 → 방언 → 홈. 로그인은 프로필에서만.
        // 통합 앱 안에서는 예전대로 스플래시 → 방언 → 홈.
        home: startup == null
            ? _open(syncFirst)
            : ValueListenableBuilder<bool?>(valueListenable: startup!, builder: (_, sync, _) => sync == null ? const BootScreen() : _open(sync)),
      ),
    );
  }
}

/// 단독 앱만: 옛 저장 이름(접두 없음) → `vi_` 접두로 한 번 옮긴다(SharedPreferences 키·그림 폴더).
/// 학습자 이름·성별(learner_*)·로그인(보안 저장소 tv_*)은 언어 공통이라 그대로.
Future<void> migrateStorage() async {
  final p = await SharedPreferences.getInstance();
  if (p.getBool(pk('storage_migrated_v1')) ?? false) return;
  final keys = ['dialect', 'show_ko_reading_v2', 'last_episode', 'done_episodes', 'memorized_words', 'art_manifest_vi_v1', 'art_manifest_vi_at',
    'art_version_v1', 'art_scene_manifest_v1', 'art_audio_manifest_v1_south', 'art_audio_manifest_v1_north', 'iap_owned2', 'iap_owned', 'iap_pending'];
  for (final k in keys) {
    final v = p.get(k);
    if (v == null || p.containsKey(pk(k))) continue;
    switch (v) {
      case String s: await p.setString(pk(k), s);
      case bool b: await p.setBool(pk(k), b);
      case int i: await p.setInt(pk(k), i);
      case double d: await p.setDouble(pk(k), d);
      case List l: await p.setStringList(pk(k), l.cast<String>());
    }
    await p.remove(k);
  }
  try {
    final sup = (await getApplicationSupportDirectory()).path;
    final art = Directory('$sup/art'), artn = Directory('$sup/${pk('art')}');
    if (await art.exists() && !await artn.exists()) await art.rename(artn.path);
  } catch (e) {
    debugPrint('migrateStorage: $e');
  }
  await p.setBool(pk('storage_migrated_v1'), true);
}
