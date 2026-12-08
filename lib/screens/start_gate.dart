import 'package:flutter/material.dart' hide Text;
import '../core/tr_text.dart';

import '../core/app_prefs.dart';
import 'dialect_select_screen.dart';
import 'home_shell_screen.dart';
import 'ui_lang_select_screen.dart';

/// 단독 앱 첫 화면 고르기 — 전 언어 공통 흐름(12-08 사용자 확정):
/// (처음) 내려받기 → 화면 언어(기본 = 기기 언어) → 방언 → 홈. 두 번째부터는 바로 홈.
/// 로그인은 프로필에서만(선택). 통합 앱 안에서는 이 화면을 쓰지 않는다.
class StartGate extends StatelessWidget {
  const StartGate({super.key});

  static Widget afterLang() =>
      AppPrefs.dialectChosen ? const HomeShellScreen() : const DialectSelectScreen();

  @override
  Widget build(BuildContext context) {
    if (UiLang.chosen) return afterLang();
    // 고르면 UiLang.set 이 앱을 새 언어로 다시 그리고, 그때 이 문이 다음 화면을 고른다.
    // onDone 은 다시 그리기가 없을 때(같은 언어)를 위한 안전줄.
    return Builder(
      builder: (c) => UiLangSelectScreen(
        onDone: () => Navigator.of(c).pushReplacement(MaterialPageRoute<void>(builder: (_) => afterLang())),
      ),
    );
  }
}
