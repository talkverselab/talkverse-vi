import 'package:flutter_test/flutter_test.dart';
import 'package:vietnamese_universe/data/models/dialogue.dart';

void main() {
  Dialogue d(Map<String, dynamic> sp) => Dialogue.fromEpisode({'id': 'x', 'title': 't', 'speakers': sp, 'turns': []}, 1);
  test('상대 이름표 — 호칭은 떼고 역할·이름만, 학습자는 빈 문자열', () {
    final a = d({'A': '{name}', 'B': 'em(카페 점원 린)', 'C': '채팅 상대 하'});
    expect(a.speakerLabel('A'), '');
    expect(a.speakerLabel('B'), '카페 점원 린');
    expect(a.speakerLabel('C'), '채팅 상대 하');
    expect(a.speakerLabel('D'), '');
    expect(d({'B': 'anh → bạn(모임에서 처음 만난 민)'}).speakerLabel('B'), '모임에서 처음 만난 민');
  });
}
