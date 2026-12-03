#!/usr/bin/env python3
"""절벽구간 커버률 — 구간 낱말(학습 표시) 가운데 회화에 한 번이라도 나온 낱말의 비율(2026-12-03 uk 공지).
  ~/.venvs/vi-seg2/bin/python tools/freq/cliff_coverage_vi.py [--miss L1]   → data/review/cliff_coverage_vi.json
센 회화: 앱 남부 회화(assets/data/dialogues/south) + 새 형식 밑글·젬마 본문(data/review/write/shadow). --miss 는 그 구간에서 아직 안 나온 낱말을 출력."""
import csv, glob, json, os, re, sys
os.chdir(os.path.join(os.path.dirname(__file__), '..', '..'))
from underthesea import word_tokenize
ENDS = [('L0', 120), ('L1', 525), ('L2', 879), ('L3', 1688), ('L4', 2888)]
ALIAS = {'hông': 'không', 'hổng': 'không', 'tui': 'tôi', 'thiệt': 'thật', 'vô': 'vào', 'coi': 'xem', 'bự': 'to', 'mắc': 'đắt', 'kêu': 'gọi', 'xài': 'dùng', 'nhứt': 'nhất', 'gởi': 'gửi', 'lẹ': 'nhanh', 'trễ': 'muộn', 'quẹo': 'rẽ', 'nón': 'mũ', 'dù': 'ô', 'ly': 'cốc', 'chén': 'bát', 'má': 'mẹ', 'kiếm': 'tìm', 'bịnh': 'bệnh', 'ngàn': 'nghìn', 'mắc cỡ': 'xấu hổ', 'giỡn': 'đùa'}
rows = [r for r in csv.DictReader(open('data/review/cliff_words_all.csv', encoding='utf-8-sig')) if r['status'] == '학습' and int(r['rank']) <= 2888]
words = {r['word']: int(r['rank']) for r in rows}


def toks(t):
    o = set()
    for sent in re.split(r'[.!?…;:,"“”()\[\]—–]+', t):
        if not sent.strip(): continue
        for w in word_tokenize(sent.strip()):
            w = w.strip(" -'").lower(); o.add(w); o.add(ALIAS.get(w, w)); o.update(w.split())   # 여러 음절 낱말의 조각도 한 음절 낱말로 셈
    return o


def seen(files, keys=('tl', 'tl_f')):
    s = set()
    for fn in files:
        d = json.load(open(fn, encoding='utf-8'))
        for t in d.get('turns', []):
            for k in keys:
                if t.get(k): s |= toks(t[k])
    return s


app = seen(glob.glob('assets/data/dialogues/south/*/*/*.json')); new = seen(glob.glob('data/review/write/shadow/L*/*.json'))
out = {'episodes': {'app': len(glob.glob('assets/data/dialogues/south/*/*/*.json')), 'new': len(glob.glob('data/review/write/shadow/L*/*.json'))}, 'levels': []}
lo = 0
for n, e in ENDS:
    ws = [w for w, r in words.items() if lo < r <= e]; lo = e
    a = sum(w in app for w in ws); b = sum(w in app or w in new for w in ws)
    out['levels'].append({'level': n, 'words': len(ws), 'app': a, 'app_new': b, 'pct_app': round(a / len(ws) * 100, 1), 'pct_all': round(b / len(ws) * 100, 1)})
    print(f"{n} 낱말 {len(ws)} · 앱 회화 {a}({a / len(ws) * 100:.1f}%) · 새 회화까지 {b}({b / len(ws) * 100:.1f}%)")
    if '--miss' in sys.argv and sys.argv[sys.argv.index('--miss') + 1] == n:
        print(' 안 나온 낱말:', ' · '.join(w for w in ws if w not in app and w not in new))
json.dump(out, open('data/review/cliff_coverage_vi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
