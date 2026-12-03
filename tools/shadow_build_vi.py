#!/usr/bin/env python3
"""새 프롬프트 형식 회화 원고(data/review/write/shadow/src_*.py) → 편별 JSON(남자판·여자판 두 벌) + GB10 젬마 바꿔 말하기.
  python3 tools/shadow_build_vi.py build            src → data/review/write/shadow/<단계>/<id>.json
  python3 tools/shadow_build_vi.py para [id …]      젬마에 한 편씩 보내 줄마다 바꿔 말한 문장 2개를 받아 para_raw 에 넣음(받은 편은 건너뜀)
일단 저장만 — 앱 자료·서버·리뷰 페이지·음성에는 넣지 않는다(2026-12-03 uk 공지)."""
import glob, importlib.util, json, re, sys, time, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parent.parent; W = R / 'data/review/write/shadow'
PLAN = {s['id']: (p['title'], s) for p in json.loads((R / 'data/review/write/dialogue_plan_vi.json').read_text(encoding='utf-8'))['parts'] for s in p['situations']}
GEMMA = 'http://100.84.94.23:11434/api/chat'


def fill(s, f):
    a = 'chị' if f else 'anh'
    x, y = ('em', 'anh') if f else ('anh', 'em')   # {a} = 학습자, {b} = 상대(연애 편)
    s = s.replace('{A}', x.capitalize()).replace('{a}', x).replace('{B}', y.capitalize()).replace('{b}', y)
    return s.replace('{Anh}', a.capitalize()).replace('{anh}', a).replace('{name}', 'Stella' if f else 'Alex')


def build():
    n = 0
    for src in sorted(glob.glob(str(W / 'src_*.py'))):
        lv = re.search(r'_(L\d)\.py$', src)[1]
        sp = importlib.util.spec_from_file_location('m', src); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        for eid, txt in m.T.items():
            part, s = PLAN[eid]; out = W / lv / f'{eid}.json'; out.parent.mkdir(exist_ok=True)
            old = json.loads(out.read_text(encoding='utf-8')) if out.exists() else {}
            turns = []
            for i, l in enumerate(txt.strip().split('\n'), 1):
                who, vi, ko = l.split('|')
                t = {'num': i, 'speaker': who, 'tl': fill(vi, False), 'ko': fill(ko, False).replace('Alex', '알렉스')}
                if fill(vi, True) != t['tl']:
                    t['tl_f'] = fill(vi, True); t['ko_f'] = fill(ko, True).replace('Stella', '스텔라')
                turns.append(t)
            low = ' '.join(t['tl'] for t in turns).lower()
            assert '{' not in low, eid
            miss = [x for x in m.EP[eid] if x.lower() not in low]
            if miss: print(f'{eid}: 대사에 없는 표현은 뺌 {miss}')
            e = {'id': eid, 'level': lv, 'part': part, 'title': s['title'], 'b': s['b'], 'writer': 'claude', 'expressions': [x for x in m.EP[eid] if x not in miss], 'turns': turns}
            for k in ('para_raw',):
                if k in old and [t['tl'] for t in old.get('turns', [])] == [t['tl'] for t in turns]: e[k] = old[k]
            out.write_text(json.dumps(e, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); n += 1
    print(n, '편')


def para_one(p):
    e = json.loads(open(p, encoding='utf-8').read())
    lines = '\n'.join(f"{t['num']}. {t['speaker']}: {t['tl']}" for t in e['turns'])
    msg = ("Đây là một đoạn hội thoại tiếng Việt giọng miền Nam (Sài Gòn) cho người học. Tình huống: " + e['title'] + " (tiếng Hàn).\n"
           "Với MỖI câu, hãy viết 2 cách nói khác: cùng nghĩa, cùng giọng thân mật miền Nam, cùng cách xưng hô, độ dài và độ khó tương đương. Chỉ dùng tiếng Việt.\n"
           'Chỉ trả về JSON, không giải thích: [{"n":1,"v":["…","…"]}, …]\n\n' + lines)
    body = json.dumps({'model': 'gemma4:31b-it-qat', 'stream': False, 'think': False, 'options': {'temperature': 0.7, 'num_ctx': 4096}, 'messages': [{'role': 'user', 'content': msg}]}).encode()
    for attempt in range(3):
        try:
            t0 = time.time()
            r = json.loads(urllib.request.urlopen(urllib.request.Request(GEMMA, body, {'Content-Type': 'application/json'}), timeout=1800).read())
            c = r['message']['content']; a = json.loads(c[c.index('['):c.rindex(']') + 1])
            e = json.loads(open(p, encoding='utf-8').read())          # 그사이 검토가 파일을 고쳤을 수 있다
            e['para_raw'] = {str(x['n']): x['v'][:2] for x in a}
            open(p, 'w', encoding='utf-8').write(json.dumps(e, ensure_ascii=False, indent=1) + '\n')
            print(time.strftime('%H:%M'), e['id'], len(a), '줄', int(time.time() - t0), '초', flush=True); return
        except Exception as x:
            print(time.strftime('%H:%M'), e['id'], '실패', str(x)[:80], flush=True); time.sleep(300)


def para(ids):
    """한 편짜리 요청을 세 개까지 동시에(2026-12-03 uk: 세 편씩, GB10 동시 4개를 넘기지 않음)."""
    from concurrent.futures import ThreadPoolExecutor
    todo = [p for p in sorted(glob.glob(str(W / 'L*/*.json'))) if (not ids or Path(p).stem in ids) and not json.loads(open(p, encoding='utf-8').read()).get('para_raw')]
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(para_one, todo))


# ── 검토(2026-12-03 uk 정정: 저장하는 본문 = 젬마 문장, 통과한 변형이 없는 줄만 밑글을 두고 표시) ──
NORTH = re.compile(r'\b(nhé|nhỉ|thế|đấy|cơ|ạ|vâng|đắt|tớ|cậu|bố|mẹ ơi|đùa|ngượng|chi|răng|mô|ok|okay|oke)\b', re.I)   # 북부·중부 말, 영어
PRON = ['anh', 'chị', 'em', 'con', 'cô', 'chú', 'tui', 'bạn', 'mình', 'má', 'tôi']
DROP = json.loads((W / 'para_drop.json').read_text(encoding='utf-8')) if (W / 'para_drop.json').exists() else {}   # 내가 읽고 버린 변형 {편: {줄: [변형 번호(0·1) 또는 고친 문장]}}


def qnorm(v):
    """젬마가 작은따옴표로 바꾼 인용을 밑글과 같은 큰따옴표로."""
    return re.sub(r"(?<![\w])'([^']+)'(?![\w])", r'"\1"', v.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'"))


def bad(v, base, expr=(), eppron=frozenset()):
    lv, lb = v.lower(), base.lower()
    if re.search(r'[^\s\w.,!?…"“”\'’:;()\-–—]', v) or re.search(r'[　-鿿가-힣]', v): return '다른 글자'
    if NORTH.search(lv) and not NORTH.search(lb): return '북부 말'
    pv = {p for p in PRON if re.search(rf'\b{p}\b', lv)}; pb = {p for p in PRON if re.search(rf'\b{p}\b', lb)}
    if pv - pb - eppron: return f'호칭 다름 {sorted(pv - pb - eppron)}'   # 그 편에 나오는 호칭이면 덧붙여도 됨
    if ('"' in base) != ('"' in v.replace('“', '"')): return '인용 빠짐'
    if not (0.5 <= len(v.split()) / max(1, len(base.split())) <= 1.8): return '길이'
    if v.strip() == base.strip(): return '밑글과 같음'
    if any(x.lower() in lb and x.lower() not in lv for x in expr): return '익힐 표현 빠짐'
    return ''


def to_f(e, v, t):
    if 'tl_f' not in t: return None
    love = e['id'].startswith('love_') and e['id'] != 'love_04'
    def sw(m):
        w = m[0]; lw = w.lower()
        r = ({'anh': 'em', 'em': 'anh'} if love else {'anh': 'chị'}).get(lw, lw)
        return r.capitalize() if w[0].isupper() else r
    return re.sub(r'\b(anh|em)\b' if love else r'\banh\b', sw, v, flags=re.I).replace('Alex', 'Stella')


def review():
    tot = ok = drop = keep = 0; rep = []
    for p in sorted(glob.glob(str(W / 'L*/*.json'))):
        e = json.loads(open(p, encoding='utf-8').read())
        if not e.get('para_raw'): continue
        tot += 1; e['para'] = []; rep.append(f"## {e['id']} {e['title']}")
        allb = ' '.join(t['tl'] for t in e['turns']).lower(); epp = frozenset(p for p in PRON if re.search(rf'\b{p}\b', allb))
        for t in e['turns']:
            n = str(t['num']); pick = None; mine = DROP.get(e['id'], {}).get(n, [])
            fix = next((x[1:] for x in mine if x.startswith('=')), None)   # '-조각' = 그 조각이 든 변형을 버림, '=문장' = 고쳐서 씀
            for i, v in enumerate(qnorm(x) for x in e['para_raw'].get(n, [])):
                why = '읽고 버림' if any(isinstance(x, str) and x.startswith('-') and x[1:] in v for x in mine) else bad(v, t['tl'], e['expressions'], epp)
                if why: drop += 1; rep.append(f"  {n} ✗ {v}  ← {why}")
                elif pick is None: pick = v; ok += 1
                else: ok += 1
            if fix: pick = fix
            row = {'num': t['num'], 'speaker': t['speaker'], 'tl': pick or t['tl'], 'ko': t['ko'], 'from': 'gemma+claude' if fix else 'gemma' if pick else 'base'}   # 젬마 그대로 / 젬마를 Claude 가 고침 / 밑글
            f = to_f(e, row['tl'], t)
            if f: row['tl_f'] = f; row['ko_f'] = t['ko_f']
            if not pick: keep += 1
            e['para'].append(row); rep.append(f"  {n} {row['speaker']} [{row['from']}] {row['tl']}   ({t['tl']})")
        open(p, 'w', encoding='utf-8').write(json.dumps(e, ensure_ascii=False, indent=1) + '\n')
    (W / 'review_report.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print(f'{tot}편 · 변형 통과 {ok} / 버림 {drop} · 밑글 그대로 둔 줄 {keep}')


if __name__ == '__main__':
    a = sys.argv[1:]
    build() if a[0] == 'build' else review() if a[0] == 'review' else para(a[1:])
