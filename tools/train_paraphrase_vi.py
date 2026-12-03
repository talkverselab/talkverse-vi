#!/usr/bin/env python3
"""젬마 바꿔쓰기 학습셋 — 입력(밑글)·출력(변형)·확정 문장을 한 턴 한 줄 JSONL 로(2026-12-03 사용자 「페러프레이징한거 학습셋으로 남겨놓아줘」, 규격 = uk 공지).

  python3 tools/train_paraphrase_vi.py   → data/train/paraphrase/vi.jsonl · PROMPT_vi.md, ~/talkverse/train/paraphrase/ 에도 복사
"""
import glob
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import shadow_build_vi as S

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/train/paraphrase'
SRC = {'gemma': 'g', 'gemma+claude': 'gc', 'base': 'd'}
PROMPT = None  # 지시문 파일은 한 번 써 두었다(data/train/paraphrase/PROMPT_vi.md) — 다시 쓰지 않는다

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    n = c = dropped = 0
    cnt = {'g': 0, 'gc': 0, 'd': 0}
    with open(OUT / 'vi.jsonl', 'w', encoding='utf-8') as f:
        for p in sorted(glob.glob(str(S.W / 'L*/*.json'))):
            e = json.loads(open(p, encoding='utf-8').read())
            if not e.get('para_raw') or not isinstance(e.get('para'), list): continue
            allb = ' '.join(t['tl'] for t in e['turns']).lower()
            epp = frozenset(x for x in S.PRON if S.re.search(rf'\b{x}\b', allb))
            final = {r['num']: r for r in e['para']}
            for t in e['turns']:
                k = str(t['num']); mine = S.DROP.get(e['id'], {}).get(k, [])
                vs = [S.qnorm(x) for x in e['para_raw'].get(k, [])]
                dr, okv = [], []
                for v in vs:
                    why = '읽고 버림' if any(isinstance(x, str) and x.startswith('-') and x[1:] in v for x in mine) else S.bad(v, t['tl'], e['expressions'], epp)
                    (dr.append({'text': v, 'why': why}) if why else okv.append(v))
                r = final[t['num']]; src = SRC[r['from']]
                row = {'lang': 'vi', 'dialect': 'south', 'dialogue': e['id'], 'turn': t['num'], 'level': e['level'], 'speaker': t['speaker'],
                       'base': t['tl'], 'ko': t['ko'], 'variants': vs or None, 'final': r['tl'], 'source': src, 'dropped': dr,
                       'review': (okv[0] if okv else (vs[0] if vs else None)) if src == 'gc' else None,
                       'model': 'gemma4:31b-it-qat', 'date': '2026-12-03'}
                f.write(json.dumps(row, ensure_ascii=False) + '\n'); n += 1; cnt[src] += 1; dropped += len(dr)
    dst = Path.home() / 'talkverse/train/paraphrase'
    dst.mkdir(parents=True, exist_ok=True)
    for x in ('vi.jsonl', 'PROMPT_vi.md'): shutil.copy(OUT / x, dst / x)
    print(f"바꿔쓰기 학습셋 — {n}줄(g {cnt['g']}·gc {cnt['gc']}·d {cnt['d']}·버린 변형 {dropped})")


if __name__ == '__main__':
    main()
