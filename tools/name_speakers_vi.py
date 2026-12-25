#!/usr/bin/env python3
"""역할로만 적힌 조연에게 베트남 사람의 흔한 이름을 지어 이름표(speakers·speakers_f)에 넣는다(사용자 지시 2026-12-25).
  python3 tools/name_speakers_vi.py [--dry]
대사·호칭·장면은 그대로 둔다. 같은 이름표는 같은 사람으로 보아 같은 이름, 여러 편에 두루 쓰이는 이름표는 POOL 에서 편마다 돌려 쓴다.
대사에 이미 이름이 나오는 편은 BY_EP 에 그 이름을 적는다. 남부·북부 파일을 함께 고친다. 두 번 돌려도 바뀌지 않는다."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = R / 'assets/data/dialogues'
# 한글 이름 = 베트남 글자(번역할 때 이 철자를 쓴다)
SPELL = {'응아': 'Nga', '흐엉': 'Hương', '투': 'Thu', '찌': 'Chi', '짱': 'Trang', '항': 'Hằng', '하': 'Hà', '프엉': 'Phương', '응옥': 'Ngọc', '꾸인': 'Quỳnh',
         '옌': 'Yến', '뀌엔': 'Quyên', '뚜옛': 'Tuyết', '호아': 'Hoa', '란': 'Lan', '린': 'Linh', '비': 'Vy', '타오': 'Thảo', '화': 'Hòa', '응언': 'Ngân',
         '카인': 'Khánh', '리엔': 'Liên', '히엔': 'Hiền', '홍': 'Hồng', '번': 'Vân', '빅': 'Bích', '쭉': 'Trúc', '지엠': 'Diễm', '박': 'Bạch', '마이': 'Mai',
         '하이': 'Hải', '득': 'Đức', '꽝': 'Quang', '호앙': 'Hoàng', '롱': 'Long', '후이': 'Huy', '바오': 'Bảo', '끄엉': 'Cường', '선': 'Sơn', '코아': 'Khoa',
         '푹': 'Phúc', '닷': 'Đạt', '타인': 'Thành', '흥': 'Hùng', '중': 'Dũng', '빈': 'Bình', '떤': 'Tân', '록': 'Lộc', '민': 'Minh', '뚜언': 'Tuấn'}
BY_EP = {  # 대사에 이름이 나오거나 화자가 여럿인 편
    'tv_01': {'C': '꽝', 'D': '하이'}, 'tv_06': {'C': '흐엉'}, 'r1_rand_s5': {'B': '란'}, 'r1_l2_greet_02': {'B': '카인'}, 'r1_l3_greet_02': {'B': '카인'},
    'r1_l2_greet_03': {'B': '비'}, 'r1_l3_greet_03': {'B': '비'}, 'r1_l2_work_06': {'B': '민'}, 'r1_l3_work_06': {'B': '항'}}
FIX = {'tv_05': {'B': 'anh(중개인 득)'}}  # 「중개인 남」의 남은 「남자」 뜻이라 이름으로 바꾼다
DONE = {'tv_01': 'B', 'tv_02': 'B', 'tv_03': 'B', 'tv_06': 'BD', 'tv_07': 'B', 'tv_10': 'B'}  # 이름이 이미 있는 화자
ONE = {
    'cô(반미 파는 아주머니)': '응아', 'chị(쌀국수 가게 주인)': '투', 'em(아침 가게 점원)': '찌',
    'em(카페 점원)': '바오', 'cô(시장 과일가게 아주머니)': '리엔', 'chú(그랩 기사)': '흥', 'bạn(학교 친구)': '꾸인', 'bà(집주인 할머니)': '뚜옛',
    'em(공항 유심 가게 직원)': '닷', 'em(퍼 가게 점원)': '푹', 'chị(회사 직원)': '짱', 'cán bộ(입국 심사관)': '선', 'em(호텔 직원)': '코아', 'chị(약국 약사)': '히엔',
    'chú(버스 안내원)': '중', 'chị(회사 선배)': '프엉', 'chú(오토바이 대여점 아저씨)': '떤', 'bé(골목 아이)': '응언', 'bà(절의 할머니)': '박', 'bà(현지 친구)': '지엠',
    'ông(베트남 친구)': '후이', 'bà(베트남 친구)': '옌', 'bà(학교 친구)': '꾸인', 'cô(친구 어머니)': '히엔', 'chú(친구 아버지)': '록', 'chú(결혼식 하객 아저씨)': '흥',
    'bà(커피 노점 할머니)': '빅', 'em(빵집 직원)': '쭉', 'cô(길거리 음식 아주머니)': '홍', 'cô(줄 선 아주머니)': '번', 'em(미용사)': '지엠', 'em(옆집 여자)': '응옥',
    'chị(의원 간호사)': '투', 'chị(요리 강사)': '흐엉', 'chú(식당 주인)': '록', 'em(헬스장 트레이너)': '옌', 'cô(세탁소 아주머니)': '리엔', 'cô(복권 파는 아주머니)': '뀌엔',
    'em(약사)': '찌', 'em(폰 가게 직원)': '쭉', 'chị(마사지사)': '항', 'em(편의점 직원)': '응언', 'cô(양장점 아주머니)': '빅', 'em(서점 직원)': '찌', 'em(영화관 직원)': '짱',
    'em(꽃집 직원)': '호아', 'em(오토바이 기사)': '옌', 'em(도서관의 여학생)': '꾸인', 'cô(꽃 파는 아주머니)': '번', 'em(양복점 딸)': '쭉', 'em(베트남어 선생님)': '프엉',
    'cô(베트남어 선생님)': '히엔', 'cô(공항 아주머니)': '홍', 'em(공항 직원)': '코아', 'cô(쪽배 사공 아주머니)': '리엔', 'chị(버스 안내원)': '투', 'bà(버스 승객 할머니)': '박',
    'em(숙소 주인)': '응언', 'chú(배달 기사)': '중', 'chú(코코넛 장수 아저씨)': '떤', 'chị(옷가게 점원)': '지엠', 'chị(생선 장수)': '홍', 'bà(길 가던 할머니)': '빅',
    'chị(오토바이 택시 기사)': '항', 'chú(교통경찰)': '타인', 'bà(손금 보는 할머니)': '박', 'chú(주차 관리 아저씨)': '록', 'cô(우체국 직원)': '번', 'chú(우비 파는 아저씨)': '흥',
    'chú(택시 기사)': '중', 'chú(기차 옆자리 아저씨)': '타인', 'chị(출입국 사무소 직원)': '뀌엔', 'chị(면접관)': '흐엉', 'chị(회사 사장)': '투', 'em(회사 동료)': '응옥',
    '친한 친구': '짱', '집으로 초대한 친구': '하', '같이 준비하는 친구': '프엉', '물건을 빌려준 친구': '옌', '고민이 있는 친구': '쭉', '함께 장을 보는 친구': '항',
    '여행을 같이 다녀온 친구': '꾸인', '약속한 친구': '찌', '말을 가르쳐 주는 친구': '응옥', '약속을 잊은 친구': '지엠', '옆방에 사는 이웃': '투',
    '옆자리에 앉은 현지 여행자': '응언', '길을 알려 주는 동네 사람': '떤', '매일 공원에서 운동하는 아저씨': '타인', '반미 가게 주인 아주머니': '홍',
    '요리 수업에서 짝이 된 사람': '흐엉', '같은 호스텔에 묵는 사람': '쭉', '영어를 배우는 대학생': '찌', '음악을 좋아하는 친구': '항', '드라마를 많이 보는 친구': '옌',
    '달리기 모임에서 만난 사람': '짱', '요리를 잘하는 친구': '하', '사진이 취미인 친구': '꾸인', '단골 카페 바리스타': '응옥', '기타를 배우기 시작한 친구': '프엉',
    '축구를 좋아하는 친구': '응언', '식물 가게 주인': '리엔', '여행을 좋아하는 친구': '지엠',
    '시장 옷 가게 주인': '뀌엔', '옷 가게 점원': '찌', '기념품 가게 주인': '번', '길거리 음식 파는 아주머니': '리엔', '줄을 같이 선 사람': '항', '카페 점원': '투',
    '같이 사는 친구': '쭉', '편의점 점원': '옌', '과일 가게 주인': '히엔', '같이 밥 먹은 친구': '꾸인', '같은 반 학생': '하', '같이 공부하는 친구': '응옥', '같은 조 친구': '프엉',
    '같은 팀 동료': '짱', '회사 동료': '뀌엔', '같이 일하는 선배': '흐엉', '같은 반 친구': '응언', '옆자리 동료': '찌', '같이 퇴근하는 동료': '지엠'}
PF, PM = ['하', '짱', '응옥', '프엉', '옌'], ['후이', '호앙', '롱', '바오', '끄엉']
POOL = {'em(여자 주인공)', 'anh(남자 주인공)', '채팅 상대', '문자하는 친구', '언어교류앱에서 처음 만난 사람', 'SNS 에서 댓글·디엠을 주고받는 사람', 'em(베트남 여자)',
        '요즘 자주 만나는 사람', '처음 데이트하기로 한 사람', '기다리고 있던 데이트 상대', '선물 가게에서 만난 점원', '사진을 찍어 달라고 부탁한 사람',
        '오토바이를 태워 주는 사람', '좋아하는 사람', '사귄 지 얼마 안 된 사람', '정이 든 사람'}


def put(lab, name):
    return lab[:-1] + ' ' + name + ')' if lab.endswith(')') else lab + ' ' + name


def named(lab):
    return lab.rstrip(')').split(' ')[-1] in SPELL and ' ' in lab


def main():
    dry = '--dry' in sys.argv; eps = json.load(open(D / 'south/index.json', encoding='utf-8'))['episodes']
    turn, seen, left, labels, files = {}, {}, [], {}, set()
    for f in eps:
        ep = Path(f).stem; pair = {}
        for side in ('south', 'north'):
            p = D / side / f; raw = p.read_text(encoding='utf-8'); d = json.loads(raw)
            if 'speakers' not in d: continue
            new = raw
            for box in ('speakers', 'speakers_f'):
                for sp, lab in d.get(box, {}).items():
                    if '{name}' in lab or sp in DONE.get(ep, ''): continue
                    male = (d.get('b_gender_f') or d['b_gender']) == 'male' if box == 'speakers_f' else d['b_gender'] == 'male'
                    if named(lab) and lab != 'anh(중개인 남)': labels[lab] = 1; continue
                    base = re.sub(r'\(남자\)$', '', lab)
                    if base == 'em(베트남 여자)' and male: base = 'anh(베트남 남자)'
                    if ep in FIX: out = FIX[ep][sp]
                    elif sp in BY_EP.get(ep, {}): out = put({'anh(손님 1)': 'anh(손님)', 'anh(손님 2)': 'anh(손님)'}.get(lab, lab), BY_EP[ep][sp])
                    elif base in ONE: out = put(base, ONE[base])
                    elif base in POOL or base == 'anh(베트남 남자)':
                        k = (box, sp)
                        if k not in pair:
                            key = '앱 공통' if base in ('채팅 상대', '문자하는 친구') else base
                            pair[k] = turn.get((box, key), 0); turn[(box, key)] = pair[k] + 1
                        out = put(base, (PM if male else PF)[pair[k] % 5])
                    else: left.append((ep, side, lab)); continue
                    a = f'"{sp}": ' + json.dumps(lab, ensure_ascii=False); b = f'"{sp}": ' + json.dumps(out, ensure_ascii=False)
                    i = new.index('"%s"' % box); j = new.index(a, i); new = new[:j] + b + new[j + len(a):]
                    labels[out] = 1
            if new != raw:
                x, y = json.loads(raw), json.loads(new)
                for z in (x, y): z.pop('speakers'); z.pop('speakers_f', None)
                assert x == y, p  # 이름표 말고는 아무것도 안 바뀜
                files.add(ep)
                if not dry: p.write_text(new, encoding='utf-8')
    print('고친 편', len(files), '· 이름표', len(labels), '· 못 고친 것', left)
    return labels


if __name__ == '__main__':
    main()
