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
            for k in ('para_raw', 'para'):
                if k in old and [t['tl'] for t in old.get('turns', [])] == [t['tl'] for t in turns]: e[k] = old[k]
            out.write_text(json.dumps(e, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); n += 1
    print(n, '편')


def para(ids):
    files = sorted(glob.glob(str(W / 'L*/*.json')))
    for p in files:
        e = json.loads(open(p, encoding='utf-8').read())
        if (ids and e['id'] not in ids) or e.get('para_raw'): continue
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
                e['para_raw'] = {str(x['n']): x['v'][:2] for x in a}
                open(p, 'w', encoding='utf-8').write(json.dumps(e, ensure_ascii=False, indent=1) + '\n')
                print(time.strftime('%H:%M'), e['id'], len(a), '줄', int(time.time() - t0), '초', flush=True); break
            except Exception as x:
                print(time.strftime('%H:%M'), e['id'], '실패', str(x)[:80], flush=True); time.sleep(300)


if __name__ == '__main__':
    a = sys.argv[1:]
    build() if a[0] == 'build' else para(a[1:])
