#!/usr/bin/env python3
"""문화 점검(2026-12-25, 목록 = 문화 점검표)에서 사용자가 「지금 고치기」로 정한 줄을 편 파일에 넣는다.
  ~/.venvs/vi/bin/python tools/culture_fix_vi.py [--dry]
FIX[편][번호] = {s, sf, n, nf, ko, kof} — s·n = 남부·북부, f = 여자 학습자판. 적지 않은 칸은 그대로 둔다. 번호·감정·반전 표시는 바꾸지 않는다.
독음·낱말 칩·이모지는 tv_new_to_app_vi 와 같은 방법. 고친 줄은 녹음과 글이 달라져 앱이 기기 목소리로 읽는다(DialogueLine.audio) → 재녹음 목록에 적는다."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
import finalize_vi as F  # noqa: E402
from add_lemmas_vi import lemmas_of  # noqa: E402
from tv_new_to_app_vi import READ, emoji_tools  # noqa: E402

FIX = {
 'r1_chat_s1': {
  4: dict(s='Em xóa rồi nè. Mà hình dễ thương ghê.', sf='Anh xóa rồi nè. Mà hình dễ thương ghê.', n='Em xóa rồi này. Mà ảnh dễ thương ghê.', nf='Anh xóa rồi này. Mà ảnh dễ thương ghê.', ko='지웠어요. 근데 사진이 귀여웠어요.', kof='지웠어. 근데 사진이 귀엽더라.'),
  5: dict(s='Dễ thương gì trời? Tóc anh rối bù luôn mà!', sf='Dễ thương gì anh? Tóc em rối bù luôn mà!', n='Dễ thương gì chứ? Tóc anh rối bù mà!', nf='Dễ thương gì chứ anh? Tóc em rối bù mà!', ko='귀엽긴요? 머리가 산발이었는데!', kof='귀엽긴요? 머리가 산발이었는데요!'),
  6: dict(s='Thiệt mà. Coi xong em cười hoài luôn.', sf='Thiệt mà. Coi xong anh cười hoài luôn.', n='Thật mà. Xem xong em cứ cười mãi.', nf='Thật mà. Xem xong anh cứ cười mãi.', ko='진짜예요. 보고 나서 계속 웃었어요.', kof='진짜야. 보고 나서 계속 웃었어.'),
  7: dict(n='Hả? Em nói thật hay đùa thế?', nf='Hả? Anh nói thật hay đùa thế?')},
 'r1_chat_s7': {
  1: dict(s='Anh ơi, anh dậy chưa vậy? Tám giờ mình hẹn ăn sáng đó nha.', sf='Em ơi, em dậy chưa vậy? Tám giờ mình hẹn ăn sáng đó nha.', n='Anh ơi, anh dậy chưa thế? Tám giờ mình hẹn ăn sáng đấy nhé.', nf='Em ơi, em dậy chưa thế? Tám giờ mình hẹn ăn sáng đấy nhé.', ko='일어났어요? 여덟 시에 같이 아침 먹기로 했잖아요.', kof='일어났어? 여덟 시에 같이 아침 먹기로 했잖아.'),
  7: dict(s='Hổng sao, em chờ được. Anh cứ từ từ nha.', sf='Hổng sao, anh chờ được. Em cứ từ từ nha.', n='Không sao, em chờ được. Anh cứ từ từ nhé.', nf='Không sao, anh chờ được. Em cứ từ từ nhé.', ko='괜찮아요, 기다릴게요. 천천히 해요.', kof='괜찮아, 기다릴게. 천천히 해.'),
  8: dict(n='Thôi anh xuống ngay. Đừng chụp ảnh anh nhé!', nf='Thôi em xuống ngay. Đừng chụp ảnh em nhé!')},
 'r1_visa_s1': {
  4: dict(s='Khác ghê! Như hai người khác nhau luôn.', n='Khác ghê! Như hai người khác nhau luôn.', ko='많이 다르네요! 완전 다른 사람 같아요.'),
  8: dict(s='Giống rồi! Cười y chang luôn!', n='Giống rồi! Cười y hệt luôn!', ko='똑같네요! 웃는 모습이 완전 똑같아요!')},
 'r1_tailor_s1': {
  8: dict(s='Được! Mà tối nay cô khỏi ngủ luôn rồi.', n='Được! Mà tối nay cô khỏi ngủ luôn rồi.', ko='되지! 대신 나는 오늘 밤에 잠은 다 잤네.')},
 'r1_market_s6': {
  4: dict(s='Ủa thiệt hả? Size bên đây khác, chắc em mặc XXL á.', n='Ơ thật à? Size bên này khác, chắc em mặc XXL đấy.', ko='진짜요? 여기는 사이즈가 달라서 아마 XXL을 입으셔야 할 거예요.')},
 'r1_l2_love_02': {
  8: dict(s='Trời nắng lắm, em sợ say nắng.', sf='Trời nắng lắm, anh sợ say nắng.', n='Trời nắng lắm, em sợ say nắng.', nf='Trời nắng lắm, anh sợ say nắng.', ko='햇볕이 너무 세서 더위 먹을까 봐요.')},
 'r1_rain_s2': {
  7: dict(s='Em hoảng quá, nói đại là đồng nghiệp của anh.', sf='Anh hoảng quá, nói đại là đồng nghiệp của em.', n='Em hoảng quá, nói đại là đồng nghiệp của anh.', nf='Anh hoảng quá, nói đại là đồng nghiệp của em.', ko='당황해서 그냥 직장 동료라고 해 버렸어요.', kof='')},
 'r1_grab_s1': {
  7: dict(n='Rồi này. Ơ, app hỏi có muốn gặp lại không này?'),
  6: dict(s='Hông, viết “tài xế vui tính” đi anh, em thích lắm.', sf='Viết “tài xế vui tính” đi em, anh thích vậy.', n='Không, viết “tài xế vui tính” đi anh, em thích lắm.', nf='Viết “tài xế vui tính” đi em, anh thích thế.', ko='아니요, “기사님이 재미있어요”라고 써 주세요. 그게 좋아요.', kof='“기사님이 재미있어요”라고 써 주세요. 그게 좋아요.'),
  8: dict(s='Dạ bấm có đi anh, lần sau em chở anh nữa nha.', sf='Bấm có đi em, lần sau anh chở em nữa nha.', n='Dạ bấm có đi anh, lần sau em lại chở anh nhé.', nf='Bấm có đi em, lần sau anh lại chở em nhé.', ko='그럼 ‘예’를 눌러 주세요. 다음에도 제가 태워 드릴게요.', kof='‘예’를 눌러요. 다음에도 내가 태워 줄게요.')},
 'r1_moto_s7': {
  6: dict(s='Kẹt xe mà! Thôi để chị quay xuống đường, xin lỗi em nha.', n='Tắc đường mà! Thôi để chị quay xuống đường, xin lỗi em nhé.', ko='길이 막혀서 그랬어! 다시 차도로 내려갈게, 미안해.')},
 'r1_moto_s1': {
  3: dict(s='Để chú đổi cái khác cho vừa. Mà app hông hiện điểm đến, đi đâu con?', ko='맞는 걸로 바꿔 줄게. 근데 앱에 목적지가 안 떠, 어디 가?', only='south')},
 'r1_l3_greet_05': {
  8: dict(s='Khỏi mua, trong chùa có sẵn. Con muốn thì thắp một cây nhang, hông thì đứng coi cũng được.', n='Khỏi mua, trong chùa có sẵn. Con muốn thì thắp một nén nhang, không thì đứng xem cũng được.', ko='살 필요 없어, 사원 안에 준비돼 있어. 하고 싶으면 향을 하나 피우고, 아니면 서서 구경만 해도 돼.')},
 # 북부판의 틀린 말
 'r1_balut_s1': {1: dict(n='Con thử trứng vịt lộn không này? Ngon lắm đấy!', nf='Con ăn trứng vịt lộn không này? Ngon lắm luôn đấy!'),
                 2: dict(n='Dạ cô ơi, trứng gì thế cô? Nhìn lạ ghê!', nf='Dạ cô ơi, đây là trứng gì thế? Nhìn lạ thật cô!'),
                 4: dict(n='Dạ con thử một quả nhé cô. Được không cô?', nf='Dạ con thử một quả được không cô?'),
                 6: dict(n='Ơ cô! Sao trong trứng có con vịt con thế? Hết hồn!', nf='Ơ cô! Sao có con vịt con trong trứng thế? Hết hồn!'),
                 3: dict(n='Trứng vịt lộn con ơi! Bổ lắm, ăn cho chắc bụng nhé.', nf='Trứng vịt lộn con ơi! Bổ lắm nhé.'),
                 7: dict(n='Thì trứng vịt lộn đấy con! Nó đang chào con này!', nf='Trứng vịt lộn mà con! Nhìn này, nó đang cười với con!')},
 'r1_taxi_s1': {5: dict(n='Giỏi thật! Rẽ trái hay rẽ phải thế con?')},
 'r1_interview_s1': {4: dict(n='Dạ được. Hôm qua em còn cãi nhau được luôn.')},
 'r1_l2_hobby_05': {4: dict(n='Thế ra chợ là lựa chọn số một.')},
 'r1_l3_love_07': {9: dict(n='Hả? Nồi canh? Sao lại rơi vào đấy được?')},
 # 전화번호 끝자리를 말하지 않기(사용자 2026-12-25 저녁) — 이어지는 숫자는 끝자리가 짐작되므로 뒤섞인 숫자로
 'tv_01': {
  11: dict(s='Không chín một ba, năm hai bốn, tám sáu. Đông người quá, số cuối để anh tự bấm nha.', sf='Không chín một ba, năm hai bốn, tám sáu. Đông người quá, số cuối để chị tự bấm nha.', n='Không chín một ba, năm hai bốn, tám sáu. Đông người quá, số cuối để anh tự bấm nhé.', nf='Không chín một ba, năm hai bốn, tám sáu. Đông người quá, số cuối để chị tự bấm nhé.', ko='공구일삼, 오이사, 팔육. 사람이 많아서 끝자리는 제가 직접 누를게요.'),
  12: dict(s='Dạ rồi. Còn đây là số của em. Không chín tám sáu, hai bảy năm, một bốn. Số cuối thì lát nữa em nói nha.', n='Vâng ạ. Còn đây là số của em. Không chín tám sáu, hai bảy năm, một bốn. Số cuối thì lát nữa em nói nhé.', ko='네, 됐어요. 그리고 이건 제 번호예요. 공구팔육, 이칠오, 일사. 끝자리는 이따가 알려 드릴게요.')},
 # 학습자 이름
 'r1_office_s3': {1: dict(s='Dạ chào chị! Em là {name}, mới vô làm.', ko='안녕하세요! 저 {name}, 신입이에요.')},
 'r1_rand_s5': {3: dict(s='Mình tên {name}. Bạn ở đâu?', n='Mình tên {name}. Bạn ở đâu?', ko='내 이름은 {name}. 너 어디 살아?')},
}
SCENE = {  # 줄이 바뀌어 달라진 장면 설명(남부판·북부판 같은 글인 곳만)
 'r1_chat_s7': {'scene': '채팅. 아침을 같이 먹기로 한 날, 그녀가 벌써 내가 묵는 숙소 앞까지 와 있다', 'scene_f': '채팅. 아침을 같이 먹기로 한 날, 그가 벌써 내가 묵는 숙소 앞까지 와 있다'},
 'r1_rain_s2': {'scene': '비 오는 날 차량 호출. 그녀가 합승을 청하더니 기사에게 내 직장 동료라고 말해 버린다', 'scene_f': '비 오는 날 차량 호출. 그가 합승을 청하더니 기사에게 내 직장 동료라고 말해 버린다'},
}


def ha_fix():
    """북부판에서 되묻는 「Hả?」가 「À?」로 잘못 바뀐 줄 — 남부 줄이 Hả? 로 시작하면 되돌린다."""
    for p in sorted((R / 'assets/data/dialogues/north/R1').rglob('*.json')):
        sp = R / 'assets/data/dialogues/south' / p.relative_to(R / 'assets/data/dialogues/north')
        if not sp.exists(): continue
        S = {t['num']: t for t in json.loads(sp.read_text(encoding='utf-8'))['turns']}
        for t in json.loads(p.read_text(encoding='utf-8'))['turns']:
            o = S.get(t['num'], {})
            if t['tl'].startswith('À?') and o.get('tl', '').startswith('Hả?'):
                f = FIX.setdefault(p.stem, {}).setdefault(t['num'], {})
                f.setdefault('n', 'Hả?' + t['tl'][2:])
                if t.get('tl_f', '').startswith('À?'): f.setdefault('nf', 'Hả?' + t['tl_f'][2:])


def main():
    ha_fix()
    dry = '--dry' in sys.argv
    D, miss = F.build_dict(), set(); D.update(READ); [D.setdefault(k, v) for k, v in {'mãi': '마이', 'rơi': '러이', 'rẽ': '래', 'bù': '부', 'hệt': '헷', 'nén': '낸'}.items()]
    part, pick = emoji_tools(); n = 0; rec = []
    for side, a, b in (('south', 's', 'sf'), ('north', 'n', 'nf')):
        for p in sorted((R / f'assets/data/dialogues/{side}').rglob('*.json')):
            fx = FIX.get(p.stem)
            if not fx: continue
            raw = p.read_text(encoding='utf-8'); d = json.loads(raw)
            ind = next(i for i in (0, 1, 2, None) if json.dumps(d, ensure_ascii=False, indent=i).strip() == raw.strip())
            for t in d['turns']:
                f = fx.get(t['num'])
                if not f or f.get('only', side) != side: continue
                old = json.dumps(t, ensure_ascii=False)
                def rd(s):
                    r = F.reading(s, D, miss)
                    return F.north_read(s, r) if side == 'north' else r
                if a in f: t['tl'] = f[a]; t['rd'] = rd(f[a]); t['lemmas'] = lemmas_of(f[a], t['rd'])
                if b in f and f[b]:
                    t['tl_f'] = f[b]; t['rd_f'] = rd(f[b]); lf = lemmas_of(f[b], t['rd_f'])
                    t.pop('lemmas_f', None)
                    if lf != t['lemmas']: t['lemmas_f'] = lf
                if 'ko' in f: t['ko'] = f['ko']
                if 'kof' in f:
                    t.pop('ko_f', None)
                    if f['kof'] and f['kof'] != t['ko']: t['ko_f'] = f['kof']
                elif 'ko' in f and t.get('ko_f') is not None: t.pop('ko_f')
                if a in f:
                    for k, txt in (('emoji', t['tl']), ('emoji_f', t.get('tl_f') or t['tl'])):
                        if k in t and not part(txt): t.pop(k)
                if json.dumps(t, ensure_ascii=False) != old:
                    n += 1; rec.append(f"{side} {p.stem} {t['num']}")
            if p.stem in SCENE:
                for k, v in SCENE[p.stem].items(): d[k] = v
            if '그랩' in d.get('scene', ''): d['scene'] = d['scene'].replace('그랩 오토바이', '호출 오토바이')
            s = json.dumps(d, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else '')
            if s != raw and not dry and not miss: p.write_text(s, encoding='utf-8')
    if miss: sys.exit('독음 없는 낱말: ' + ' '.join(sorted(miss)))
    print(n, '줄', '(쓰지 않음)' if dry else ''); print(' · '.join(rec))


if __name__ == '__main__':
    main()
