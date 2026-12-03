#!/usr/bin/env python3
"""새 형식 회화(data/review/write/shadow/L2·L3/*.json) → 앱 편 파일(남부). 2026-12-03.
  python3 tools/shadow_to_app_vi.py            # → assets/data/dialogues/south/R1/<분야>/r1_<단계>_<id>.json + index.json
본문은 원고의 밑글 그대로(tl·tl_f). 독음은 지금 회화의 독음 사전에서 붙이고, 없는 낱말은 READ 에 적는다.
뒤에 add_lemmas_vi.py · add_emoji_vi.py 를 돌릴 것. 북부판은 만들지 않는다."""
import glob, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import finalize_vi as F
from l1chat_build_vi import emo
R = F.R; W = R / 'data/review/write/shadow'
READ = dict(kv.split('=') for kv in (W / 'read_extra.txt').read_text(encoding='utf-8').split()) if (W / 'read_extra.txt').exists() else {}
PART = {'greet': ('life', '인사·만남', '👋'), 'love': ('love', '연애', '💕'), 'friend': ('friends', '친구', '🧑‍🤝‍🧑'), 'hobby': ('culture', '취미', '🎧'), 'work': ('work', '직장', '💼'), 'shop': ('life', '쇼핑·맛집', '🛍️')}
SCHOOL = {'work_01', 'work_02', 'work_03', 'work_08'}
MALE_B = {'greet_05', 'greet_06'}
POLITE = re.compile(r'\b(Dạ|dạ)\b')


ONSETS = ['ngh', 'ng', 'nh', 'ch', 'tr', 'th', 'ph', 'kh', 'gh', 'gi', 'qu', 'b', 'c', 'd', 'đ', 'g', 'h', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'v', 'x', '']
TONE = dict(zip('àáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ', 'aaaaaăăăăăâââââeeeeeêêêêêiiiiioooooôôôôôơơơơơuuuuuưưưưưyyyyy'))


GL = {'gi': 'y', 'd': 'y', 'qu': 'w'}


def split(w):
    w = ''.join(TONE.get(c, c) for c in w.lower())
    for o in ONSETS:
        if w.startswith(o) and len(w) > len(o): return o, w[len(o):]
    return '', w


def learn(D):
    """기존 낱말-독음 짝에서 첫소리 → 초성, 나머지(성조 뺌) → 중성·종성을 배운다(한 글자 독음만)."""
    import collections
    on = collections.defaultdict(collections.Counter); ri = collections.defaultdict(collections.Counter)
    for w, r in D.items():
        if not re.fullmatch(r'[a-zà-ỹđ]+', w) or not r or not all(0xAC00 <= ord(x) <= 0xD7A3 for x in r): continue
        o, m = split(w)
        if o in ('ng', 'ngh'):
            if r[0] != '응' or len(r) < 2: continue
            r = r[1:]
        c = ord(r[0]) - 0xAC00; on[o][c // 588] += 1; ri[(GL.get(o, ''), m)][(c // 28 % 21, c % 28, r[1:])] += 1
    return {k: v.most_common(1)[0][0] for k, v in on.items()}, {k: v.most_common(1)[0][0] for k, v in ri.items()}


def guess(w, on, ri):
    o, m = split(w); k = (GL.get(o, ''), m)
    if o not in on or k not in ri: return None
    v, t, rest = ri[k]; return ('응' if o in ('ng', 'ngh') else '') + chr(0xAC00 + (on[o] * 21 + v) * 28 + t) + rest


def name_back(s, f):
    s = s.replace('«', '“').replace('»', '”')
    return s.replace('Stella' if f else 'Alex', '{name}').replace('스텔라' if f else '알렉스', '{name}')


def main():
    D = F.build_dict(); on, ri = learn(D); words = set(); out = []
    for p in sorted(glob.glob(str(W / 'L[23]/*.json'))):
        for t in json.load(open(p, encoding='utf-8'))['turns']:
            words |= {F.core(x) for k in ('tl', 'tl_f') for x in name_back(t.get(k, ''), k == 'tl_f').split()}
    made = {w: g for w in sorted(words) if w and w not in D and re.fullmatch(r'[a-zà-ỹđ]+', w) and (g := guess(w, on, ri))}
    (W / 'read_auto.json').write_text(json.dumps(made, ensure_ascii=False, indent=0), encoding='utf-8')
    D.update(made); D.update(READ); D[''] = ''; miss = set()
    for p in sorted(glob.glob(str(W / 'L[23]/*.json'))):
        e = json.load(open(p, encoding='utf-8')); key = e['id'].split('_')[0]; dom, label, emj = PART[key]
        if e['id'] in SCHOOL: dom, label, emj = 'study', '학교', '📚'
        eid = f"r1_{e['level'].lower()}_{e['id']}"; n = len(e['turns']); swap = False; turns = []
        for t in e['turns']:
            tl = name_back(t['tl'], False); ko = name_back(t['ko'], False)
            x = {'num': t['num'], 'speaker': t['speaker'], 'tl': tl, 'rd': F.reading(tl, D, miss), 'ko': ko, 'note': '', 'tags': [], 'twist': t['num'] == n, 'lemmas': [], 'emotion': emo(tl)}
            if 'tl_f' in t:
                tf = name_back(t['tl_f'], True); kf = name_back(t['ko_f'], True)
                if tf != tl:
                    x['tl_f'] = tf; x['rd_f'] = F.reading(tf, D, miss)
                    if any(a.lower() == 'em' and b.lower() == 'anh' for a, b in zip(re.findall(r'\w+', tl), re.findall(r'\w+', tf))): swap = True
                if kf != ko: x['ko_f'] = kf
            turns.append(x)
        d = {'id': eid, 'region': 'R1', 'variant': 'south', 'place': label, 'purpose': [dom], 'domain': [dom], 'title': e['title'], 'emoji': emj,
             'scene': f"{e['title']}. 함께 나오는 사람은 {e['b']}.", 'speakers': {'A': '{name}', 'B': e['b']},
             'register': 'polite' if any(POLITE.search(t['tl']) for t in turns) else 'casual', 'twist': n, 'twist_type': 'reveal', 'flags': [], 'expressions': e['expressions'],
             'b_gender': 'male' if e['id'] in MALE_B else 'female', 'turns': turns, 'f_written': True, 'cliff': e['level'], 'written_by': 'c'}
        if swap:
            d['speakers_f'] = {'A': '{name}', 'B': e['b'] + '(남자)'}; d['b_gender_f'] = 'male'
        out.append((R / f'assets/data/dialogues/south/R1/{dom}/{eid}.json', d, dom))
    if miss:
        raise SystemExit(f'독음 없음({len(miss)}개 — data/review/write/shadow/read_extra.txt 에 낱말=독음 으로 추가): ' + ' '.join(sorted(miss)))
    ip = R / 'assets/data/dialogues/south/index.json'; idx = json.load(open(ip, encoding='utf-8'))
    for p, d, dom in out:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        rel = f"R1/{dom}/{d['id']}.json"
        if rel not in idx['episodes']: idx['episodes'].append(rel)
    raw = ip.read_text(encoding='utf-8'); ind = 1 if raw.startswith('{\n "') else 2 if raw.startswith('{\n  "') else None
    ip.write_text(json.dumps(idx, ensure_ascii=False, indent=ind) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    print(len(out), '편', sum(1 for _, d, _ in out if 'speakers_f' in d), '편은 여자판 상대가 남자')


if __name__ == '__main__':
    main()
