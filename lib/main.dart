import 'package:flutter/material.dart';

import 'embed.dart';
import 'screens/boot_screen.dart';

/// 단독 앱 — 초기화·화면은 embed.dart(통합 앱 Talkverse 와 같은 두 함수).
void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const BootScreen()); // 저장된 설정을 읽는 동안에도 빈 로고에 멈춰 보이지 않게(12-25)
  await embedInit();
  runApp(embedApp());
}
