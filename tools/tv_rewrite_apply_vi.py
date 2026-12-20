#!/usr/bin/env python3
"""토크버스 필수 회화 대사만 바꾸기 — 다시 쓴 원고 JSON → assets/data/dialogues/{north,south}/R1/essential/tv_0N.json.
  ~/.venvs/vi/bin/python tools/tv_rewrite_apply_vi.py data/newdlg/TV/rewrite_20261221.json [--dry]
원고 = {tv_0N: [{num, speaker, south, north, ko, emotion, south_f?, north_f?}]}. 줄 수·번호·화자가 지금과 다르면 멈춘다(그림·학습 기록이 줄 번호에 묶임).
장면·제목·태그·male·twist 는 그대로 두고 tl·rd·ko·emotion·여자판·lemmas·emoji 만 새로 만든다. 끝에 방언별 바뀐 줄 번호를 찍는다(음성 다시 만들 줄)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
import finalize_vi as F  # noqa: E402
from add_lemmas_vi import lemmas_of  # noqa: E402
from tv_to_app_vi import READ  # noqa: E402

READ = {**READ, 'cốc': '꼭', 'tắc': '딱'}


def emoji_tools():  # add_emoji_vi 는 불러오면 전 편을 다시 쓰므로 함수 부분만 읽는다
    ns = {'__file__': str(R / 'tools/add_emoji_vi.py')}
    exec((R / 'tools/add_emoji_vi.py').read_text(encoding='utf-8').split('\nn = t_n = 0')[0], ns)
    return ns['has_particle'], ns['pick']


def main():
    args = [a for a in sys.argv[1:] if a != '--dry']; dry = '--dry' in sys.argv
    new = json.load(open(args[0], encoding='utf-8'))
    D, miss = F.build_dict(), set(); D.update(READ)
    part, pick = emoji_tools()
    out, changed = [], {}
    for ep, lines in new.items():
        for side in ('south', 'north'):
            p = R / f'assets/data/dialogues/{side}/R1/essential/{ep}.json'
            d = json.load(open(p, encoding='utf-8'))
            assert [(t['num'], t['speaker']) for t in d['turns']] == [(x['num'], x['speaker']) for x in lines], (ep, side)

            def rd(s):
                r = F.reading(s, D, miss)
                return F.north_read(s, r) if side == 'north' else r
            for t, x in zip(d['turns'], lines):
                tl, fem = x[side].strip(), (x.get(side + '_f') or '').strip()
                if fem == tl: fem = ''
                if (tl, fem) != (t['tl'], t.get('tl_f', '')): changed.setdefault((side, ep), []).append(t['num'])
                for k in ('tl_f', 'rd_f', 'lemmas_f', 'emoji', 'emoji_f'): t.pop(k, None)
                t.update(tl=tl, rd=rd(tl), ko=x['ko'].strip(), emotion=x['emotion'])
                t['lemmas'] = lemmas_of(tl, t['rd'])
                if fem:
                    t['tl_f'], t['rd_f'] = fem, rd(fem)
                    lf = lemmas_of(fem, t['rd_f'])
                    if lf != t['lemmas']: t['lemmas_f'] = lf
                key = f"{ep}:{t['num']}"
                m = pick(x['emotion'], key) if part(tl) else ''
                w = pick(x['emotion'], key) if part(fem or tl) else ''
                if m: t['emoji'] = m
                if w != m: t['emoji_f'] = w
            d['written_by'] = 'fable+gemini-1221'
            out.append((p, json.dumps(d, ensure_ascii=False, indent=1) + '\n'))
    if miss: sys.exit('독음 없는 낱말: ' + ' '.join(sorted(miss)))
    if not dry:
        for p, s in out: p.write_text(s, encoding='utf-8')
    for (side, ep), n in changed.items(): print(side, ep, len(n), n)


if __name__ == '__main__':
    main()
