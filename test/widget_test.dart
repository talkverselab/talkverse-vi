import 'package:flutter_test/flutter_test.dart';

import 'package:vietnamese_universe/embed.dart';
import 'package:vietnamese_universe/screens/start_gate.dart';

void main() {
  group('Talkverse 앱', () {
    testWidgets('앱이 첫 실행 문(언어 고르기·홈)으로 부팅된다', (tester) async {
      await tester.pumpWidget(const TalkverseApp());
      await tester.pump(const Duration(milliseconds: 100));
      expect(find.byType(StartGate), findsOneWidget);
    });
  });
}
