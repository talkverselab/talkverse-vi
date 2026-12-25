import 'package:flutter/material.dart';

import '../core/theme.dart';

/// 켜자마자 바로 보이는 첫 화면 — 언어 이름 + 도는 표시(2026-12-25). 서버 원고·그림 목록을 기다리는 동안 로고에 멈춰 보이지 않게 한다.
/// 아무 준비 없이(화면 언어·MaterialApp 없이) 그려져야 하므로 글자는 베트남어 이름만.
class BootScreen extends StatelessWidget {
  const BootScreen({super.key});

  @override
  Widget build(BuildContext context) => const Directionality(
        textDirection: TextDirection.ltr,
        child: ColoredBox(
          color: AppTheme.washed,
          child: Center(
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              Text('Tiếng Việt',
                  style: TextStyle(fontSize: 34, fontWeight: FontWeight.w800, color: AppTheme.ink, letterSpacing: -0.8, decoration: TextDecoration.none)),
              SizedBox(height: 24),
              SizedBox(width: 28, height: 28, child: CircularProgressIndicator(strokeWidth: 3, color: AppTheme.muted)),
            ]),
          ),
        ),
      );
}
