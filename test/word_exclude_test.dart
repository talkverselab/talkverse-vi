import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

/// 12세 기준으로 뺀 낱말이 단어 퀴즈 자료에 그대로 남지 않게 한다(2026-12-26).
void main() {
  List<Map<String, dynamic>> words(String p) => ((jsonDecode(File(p).readAsStringSync()) as Map<String, dynamic>)['words'] as List).cast<Map<String, dynamic>>();

  test('절벽 낱말에서 12세 기준으로 뺀 말은 퀴즈 낱말에서도 제외 표시', () {
    final adult = {
      for (final w in words('assets/data/cliff/words_vi.json'))
        if ('${w['x'] ?? ''}'.startsWith('12세')) (w['word'] as String).toLowerCase(),
    };
    expect(adult, contains('ngu'));
    final left = [
      for (final w in words('assets/data/freq/freq_vi.json'))
        if (adult.contains((w['word'] as String).toLowerCase()) && w['x'] == null) w['word'],
    ];
    expect(left, isEmpty);
  });

  test('단계별 학습 낱말 수가 실제와 같다', () {
    final all = words('assets/data/cliff/words_vi.json');
    final levels = ((jsonDecode(File('assets/data/cliff/levels_vi.json').readAsStringSync()) as Map<String, dynamic>)['levels'] as List).cast<Map<String, dynamic>>();
    for (final l in levels) {
      final n = all.where((w) => w['x'] == null && (w['rank'] as int) >= (l['from'] as int) && (w['rank'] as int) <= (l['to'] as int)).length;
      expect(l['learn'], n, reason: '${l['key']}');
    }
  });
}
