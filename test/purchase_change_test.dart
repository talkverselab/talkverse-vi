import 'package:flutter_test/flutter_test.dart';
import 'package:vietnamese_universe/account/purchase.dart';
import 'package:vietnamese_universe/embed.dart' show plans;

void main() {
  setUp(() {
    Purchase.lang = 'vi';
    Purchase.plans = plans;
  });
  test('월 구독을 가지고 연 구독을 사면 월 구독을 넘긴다', () {
    expect(Purchase.subToReplace('lang_vi_1y', ['lang_vi_1m']), 'lang_vi_1m');
    expect(Purchase.subToReplace('lang_vi_exam_1m', ['lang_vi_3m']), 'lang_vi_3m');
    expect(Purchase.subToReplace('all_1y', ['lang_vi_1m']), 'lang_vi_1m');
  });
  test('넘기지 않는 경우: 가진 것 없음 · 같은 구독 · 평생을 살 때 · 평생이나 다른 언어 것만 가졌을 때', () {
    expect(Purchase.subToReplace('lang_vi_1y', []), isNull);
    expect(Purchase.subToReplace('lang_vi_1y', ['lang_vi_1y']), isNull);
    expect(Purchase.subToReplace('lang_vi_life', ['lang_vi_1m']), isNull);
    expect(Purchase.subToReplace('lang_vi_1y', ['lang_vi_life', 'lang_ja_1m', 'all_1y']), isNull);
  });
  test('안드로이드 갱신: 첫 구매 시각으로는 끝났어도 스토어가 돌려주면 지금부터 3일은 연다', () {
    final now = DateTime(2026, 12, 25);
    final ended = DateTime(2026, 11, 4).millisecondsSinceEpoch, later = DateTime(2027, 6, 1).millisecondsSinceEpoch;
    expect(Purchase.liveExpiry(ended, now), DateTime(2026, 12, 28).millisecondsSinceEpoch);
    expect(Purchase.liveExpiry(later, now), later);
  });
}
