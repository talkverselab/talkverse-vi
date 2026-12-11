// 스토어 스크린숏(uk 12-11 심사 제출) — ① 홈 ② 그림 있는 회화 대사 ③ 성조 연습 ④ 단어 카드(그림) ⑤ 이용권 시트.
// 실행: python3 tools/pane_shots.py <UDID> <출력폴더> integration_test/store_shots_test.dart --dart-define=AUDIT_LANG=en
import 'package:flutter/material.dart' hide Text;
import 'package:flutter_test/flutter_test.dart';
import 'package:in_app_purchase/in_app_purchase.dart';
import 'package:integration_test/integration_test.dart';
import 'package:vietnamese_universe/account/purchase.dart';
import 'package:vietnamese_universe/embed.dart' show plans;
import 'package:vietnamese_universe/core/app_prefs.dart';
import 'package:vietnamese_universe/core/theme.dart';
import 'package:vietnamese_universe/core/tr_text.dart';
import 'package:vietnamese_universe/data/repositories/dialogue_repository.dart';
import 'package:vietnamese_universe/screens/alphabet_screen.dart';
import 'package:vietnamese_universe/screens/appendix_screen.dart';
import 'package:vietnamese_universe/screens/home_shell_screen.dart';
import 'package:vietnamese_universe/screens/paywall_screen.dart';
import 'package:vietnamese_universe/screens/tone_drill_screen.dart';
import 'package:vietnamese_universe/widgets/episode_play_pane.dart';

const _lang = String.fromEnvironment('AUDIT_LANG', defaultValue: 'ko');
const _open = String.fromEnvironment('STORE_OPEN'); // 아이패드 홈: 오른쪽 칸에 이 단계(L1·L3)의 편 목록을 열어 둔 채로(uk 12-11)
const _ep = String.fromEnvironment('STORE_EP', defaultValue: 'r1_cafe_s1');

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

  Future<void> shot(WidgetTester t, String name) async {
    await wait(t, 2500);
    // ignore: avoid_print
    print('SHOT:$name');
    await wait(t, 2500);
  }

  final navKey = GlobalKey<NavigatorState>();
  Future<void> push(WidgetTester t, Widget w, {int ms = 4000}) async {
    navKey.currentState!.push(MaterialPageRoute<void>(builder: (_) => w));
    await wait(t, ms);
  }

  Future<void> back(WidgetTester t) async {
    while (navKey.currentState!.canPop()) {
      navKey.currentState!.pop();
      await wait(t, 500);
    }
  }

  testWidgets('store shots', timeout: const Timeout(Duration(minutes: 10)), (t) async {
    AlphabetScreen.muted = true;
    await AppPrefs.load();
    await AppPrefs.setDialect(Dialect.south);
    await UiLang.init();
    await UiLang.set(_lang);
    await wait(t, _lang == 'ko' ? 2000 : 8000);
    await t.pumpWidget(MaterialApp(debugShowCheckedModeBanner: false, navigatorKey: navKey, theme: AppTheme.light(), home: const HomeShellScreen()));
    await wait(t, 3000);
    if (_open.isNotEmpty) {
      await t.tap(find.byKey(ValueKey('home-$_open')));
      await wait(t, 3000);
    }
    await shot(t, '1_home');

    final eps = await DialogueRepository.fresh.load();
    final d = eps.firstWhere((e) => e.ref == _ep, orElse: () => eps.first);
    await push(
        t,
        Scaffold(
          backgroundColor: AppTheme.washed,
          appBar: AppBar(
            backgroundColor: AppTheme.washed,
            foregroundColor: AppTheme.ink,
            elevation: 0,
            title: Text(d.title, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
          ),
          body: EpisodePlayPane(dialogue: d),
        ),
        ms: 7000);
    await shot(t, '2_dialogue');
    await back(t);

    await push(t, const ToneDrillHubScreen());
    await shot(t, '3_tone');
    await back(t);

    final en = _lang != 'ko';
    await push(
        t,
        WordUnitScreen(title: en ? 'Everyday words' : '생활 낱말', words: [
          ('cà phê', '까 페', en ? 'coffee' : '커피'),
          ('phở', '퍼', en ? 'pho noodle soup' : '쌀국수'),
          ('bánh mì', '반 미', en ? 'banh mi sandwich' : '반미'),
          ('xe máy', '쎄 마이', en ? 'motorbike' : '오토바이'),
          ('áo dài', '아오 야이', en ? 'ao dai dress' : '아오자이'),
          ('chợ', '쩌', en ? 'market' : '시장'),
          ('biển', '비엔', en ? 'sea' : '바다'),
          ('cơm', '껌', en ? 'rice' : '밥'),
        ]),
        ms: 6000);
    await shot(t, '4_words');
    await back(t);

    // 시뮬레이터는 스토어 상품을 못 받는다 — 앱 가격표(embed.dart plans = PRICING.md 할인가)로 상품 정보를 채워 가격이 보이게
    String won(int v) => '₩${v.toString().replaceAllMapped(RegExp(r'(\d)(?=(\d{3})+$)'), (m) => '${m[1]},')}';
    Purchase.plans = plans;
    Purchase.products.value = {
      for (final p in plans)
        p.id: ProductDetails(id: p.id, title: p.id, description: '', price: won(p.krw), rawPrice: p.krw.toDouble(), currencyCode: 'KRW', currencySymbol: '₩'),
    };
    PaywallScreen.show(navKey.currentContext!);
    await wait(t, 4000);
    await shot(t, '5_paywall');
    await back(t);
  });
}
