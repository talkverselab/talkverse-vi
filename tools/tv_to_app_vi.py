#!/usr/bin/env python3
"""토크버스 필수 회화 5편(data/newdlg/TV) → 앱 편 파일 assets/data/dialogues/{north,south}/R1/essential/tv_0N.json.
  python3 tools/tv_to_app_vi.py
베트남어 = 제미나이 검수 확정본(gemini_review_20261213.txt, 북부·남부), 한국어 뜻·감정·화자 = tv_meta.txt.
독음은 finalize_vi 의 낱말 사전(사전에 없는 낱말은 READ 표에서), 북부는 north_read. 여자판(스텔라)은 1편만 알렉스를 가리키는 anh → chị.
편마다 cliff L1 · series 「토크버스 필수 회화」 · free. 색인에는 맨 앞에 넣고 그림이 올 때까지 hidden(2026-12-13 사용자)."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
import finalize_vi as F  # noqa: E402
T = R / 'data/newdlg/TV'
SERIES = '토크버스 필수 회화'
READ = {'căn': '깐', 'cậu': '꺼우', 'cọc': '꼭', 'k': '까', 'nghìn': '응인', 'tỷ': '띠', 'đô': '도', 'đùa': '두어', 'đấy': '더이'}  # 사전에 없는 낱말의 남부 독음
FEM = {'tv_01': {7: [('của anh', 'của chị')], 8: [('cho anh', 'cho chị')], 9: [('cho anh', 'cho chị')],
                 10: [('cho anh', 'cho chị'), ('Anh nói', 'Chị nói'), ('Anh đọc', 'Chị đọc')], 12: [('cho anh', 'cho chị')]}}


def gemini():
    out, ep, side = {}, 0, None
    for l in open(T / 'gemini_review_20261213.txt', encoding='utf-8'):
        l = l.strip()
        m = re.match(r'^Đoạn (\d):', l)
        if m: ep = int(m.group(1)); continue
        if l in ('Bản Bắc', 'Bản Nam'): side = 'north' if l == 'Bản Bắc' else 'south'; continue
        if l.startswith('Các câu'): side = None; continue
        if side and ':' in l:
            out.setdefault((ep, side), []).append(l.split(':', 1)[1].strip())
    return out


def meta():
    eps, cur = [], None
    for l in open(T / 'tv_meta.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'): continue
        if l.startswith('= '):
            i, title, emo, scene, sp, bg, cg = l[2:].split('|')
            cur = {'id': i, 'title': title, 'emoji': emo, 'scene': scene, 'b': bg, 'c': cg or bg,
                   'speakers': {'A': '{name}', **{k: v for k, v in (x.split('=', 1) for x in sp.split(';'))}}, 'lines': []}
            eps.append(cur)
        else:
            cur['lines'].append(l.split('|', 2))
    return eps


def main():
    G, D, miss = gemini(), F.build_dict(), set()
    D.update(READ)
    files = []
    for n, e in enumerate(meta(), 1):
        for side in ('north', 'south'):
            tls = G[(n, side)]
            assert len(tls) == len(e['lines']), (e['id'], side, len(tls), len(e['lines']))
            turns = []
            for k, ((sp, emo, ko), tl) in enumerate(zip(e['lines'], tls), 1):
                rd = F.reading(tl, D, miss)
                if side == 'north': rd = F.north_read(tl, rd)
                t = {'num': k, 'speaker': sp, 'tl': tl, 'rd': rd, 'ko': ko, 'note': '', 'tags': [], 'twist': k == len(tls), 'emotion': emo}
                if sp in ('C', 'D'): t['male'] = e['c'] == 'male'
                for a, b in FEM.get(e['id'], {}).get(k, []):
                    if a in tl:
                        t['tl_f'] = t.get('tl_f', tl).replace(a, b)
                if 'tl_f' in t:
                    r2 = F.reading(t['tl_f'], D, miss)
                    t['rd_f'] = F.north_read(t['tl_f'], r2) if side == 'north' else r2
                turns.append(t)
            d = {'id': e['id'], 'region': 'R1', 'variant': side, 'place': '', 'purpose': ['essential'], 'domain': ['essential'],
                 'title': e['title'], 'emoji': e['emoji'], 'scene': e['scene'], 'speakers': e['speakers'], 'register': 'casual',
                 'twist': len(turns), 'twist_type': 'end', 'flags': [], 'expressions': [], 'b_gender': e['b'], 'f_written': True,
                 'cliff': 'L1', 'series': SERIES, 'free': True, 'written_by': 'claude+gemini-1213', 'turns': turns}
            p = R / f'assets/data/dialogues/{side}/R1/essential/{e["id"]}.json'
            old = json.load(open(p, encoding='utf-8')) if p.exists() else {}
            for t, o in zip(turns, old.get('turns', [])):  # 낱말·이모지는 뒤 도구가 붙인 것을 유지(같은 대사일 때만)
                if o.get('tl') == t['tl']:
                    for x in ('lemmas', 'lemmas_f', 'emoji', 'emoji_f', 'art'):
                        if x in o: t[x] = o[x]
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        files.append(f'R1/essential/{e["id"]}.json')
    if miss:
        sys.exit('독음 없는 낱말: ' + ' '.join(sorted(miss)))
    for side in ('north', 'south'):
        ip = R / f'assets/data/dialogues/{side}/index.json'
        raw = ip.read_text(encoding='utf-8'); idx = json.loads(raw)
        ei = re.search(r'\n( *)"episodes"', raw).group(1); fi = re.search(r'"episodes": \[\n( *)"', raw).group(1)
        idx['episodes'] = files + [f for f in idx['episodes'] if f not in files]
        idx['hidden'] = idx.get('hidden', []) + [f for f in files if f not in idx.get('hidden', [])]
        # 원래 꼴 그대로: hidden 은 한 줄, episodes 는 한 줄에 하나
        ip.write_text('{\n  "hidden": ' + json.dumps(idx['hidden'], ensure_ascii=False) + ',\n' + ei + '"episodes": [\n'
                      + ',\n'.join(fi + json.dumps(f, ensure_ascii=False) for f in idx['episodes']) + '\n' + ei + ']\n}\n', encoding='utf-8')
        assert set(idx) == {'hidden', 'episodes'}
    print(len(files), '편 × 2 방언 → assets/data/dialogues/*/R1/essential (숨김)')


if __name__ == '__main__':
    main()
