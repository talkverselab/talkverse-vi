#!/usr/bin/env python3
"""토크버스 필수 회화 새 편(data/newdlg/TV/new_20261221.json) → 앱 편 파일 assets/data/dialogues/{north,south}/R1/essential/tv_NN.json.
  ~/.venvs/vi/bin/python tools/tv_new_to_app_vi.py tv_06 tv_08 tv_09 tv_10 [--dry]
원고 줄 = {num, speaker, south, north, south_f?, north_f?, ko, ko_f?, note, emotion}. 줄 풀이(note)는 앱이 보여 주지 않아 싣지 않는다(원고에 남음).
독음·낱말 칩·이모지는 tv_rewrite_apply_vi 와 같은 방법. 색인에는 있던 필수 회화 바로 뒤에 넣고 숨기지 않는다(12-25 사용자 — 그림·음성 없이 올림)."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
import finalize_vi as F  # noqa: E402
from add_lemmas_vi import lemmas_of  # noqa: E402
from tv_rewrite_apply_vi import READ as READ0, emoji_tools  # noqa: E402

READ = {**READ0, 'nhỉ': '니', 'a': '아', 'bin': '빈', 'bát': '밧', 'bọ': '보', 'cân': '껀', 'giời': '여이', 'muỗi': '무오이'}
MALE = {'tv_06': {'C': False, 'D': True}}  # 셋째·넷째 화자의 성별(목소리 고르기)


def main():
    eps = [a for a in sys.argv[1:] if a != '--dry']; dry = '--dry' in sys.argv
    src = json.load(open(R / 'data/newdlg/TV/new_20261221.json', encoding='utf-8'))
    D, miss = F.build_dict(), set(); D.update(READ)
    part, pick = emoji_tools()
    out = []
    for ep in eps:
        e = src[ep]
        for side in ('south', 'north'):
            def rd(s):
                r = F.reading(s, D, miss)
                return F.north_read(s, r) if side == 'north' else r
            turns = []
            for x in e['turns']:
                tl, fem = x[side].strip(), (x.get(side + '_f') or '').strip()
                if fem == tl: fem = ''
                t = {'num': x['num'], 'speaker': x['speaker'], 'tl': tl, 'rd': rd(tl), 'ko': x['ko'].strip(), 'note': '', 'tags': [],
                     'twist': x['num'] == e['twist'], 'emotion': x['emotion']}
                if x['speaker'] in MALE.get(ep, {}): t['male'] = MALE[ep][x['speaker']]
                t['lemmas'] = lemmas_of(tl, t['rd'])
                if fem:
                    t['tl_f'], t['rd_f'] = fem, rd(fem)
                    lf = lemmas_of(fem, t['rd_f'])
                    if lf != t['lemmas']: t['lemmas_f'] = lf
                kf = (x.get('ko_f') or '').strip()
                if kf and kf != t['ko']: t['ko_f'] = kf
                key = f"{ep}:{t['num']}"
                m = pick(x['emotion'], key) if part(tl) else ''
                w = pick(x['emotion'], key) if part(fem or tl) else ''
                if m: t['emoji'] = m
                if w != m: t['emoji_f'] = w
                turns.append(t)
            d = {'id': ep, 'region': 'R1', 'variant': side, 'place': '', 'purpose': ['essential'], 'domain': ['essential'],
                 'title': e['title'], 'emoji': e['emoji'], 'scene': e['scene'], 'speakers': e['speakers'], 'register': e.get('register', 'casual'),
                 'twist': e['twist'], 'twist_type': e['twist_type'], 'flags': [], 'expressions': [], 'b_gender': e['b_gender'], 'f_written': True,
                 'cliff': e['cliff'], 'series': '토크버스 필수 회화', 'free': True, 'written_by': e['written_by'], 'turns': turns}
            out.append((R / f'assets/data/dialogues/{side}/R1/essential/{ep}.json', json.dumps(d, ensure_ascii=False, indent=1) + '\n'))
    if miss: sys.exit('독음 없는 낱말: ' + ' '.join(sorted(miss)))
    print(len(out), '파일', '(쓰지 않음)' if dry else '')
    if dry: return
    for p, s in out: p.write_text(s, encoding='utf-8')
    files = [f'R1/essential/{ep}.json' for ep in eps]
    for side in ('north', 'south'):
        ip = R / f'assets/data/dialogues/{side}/index.json'
        raw = ip.read_text(encoding='utf-8'); idx = json.loads(raw)
        assert set(idx) == {'hidden', 'episodes'}
        ei = re.search(r'\n( *)"episodes"', raw).group(1); fi = re.search(r'"episodes": \[\n( *)"', raw).group(1)
        rest = [f for f in idx['episodes'] if f not in files]
        k = max(i for i, f in enumerate(rest) if f.startswith('R1/essential/tv_')) + 1
        eplist = rest[:k] + files + rest[k:]
        ip.write_text('{\n  "hidden": ' + json.dumps(idx['hidden'], ensure_ascii=False) + ',\n' + ei + '"episodes": [\n'
                      + ',\n'.join(fi + json.dumps(f, ensure_ascii=False) for f in eplist) + '\n' + ei + ']\n}\n', encoding='utf-8')


if __name__ == '__main__':
    main()
