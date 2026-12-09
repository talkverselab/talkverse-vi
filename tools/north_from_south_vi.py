#!/usr/bin/env python3
"""남부 편을 고쳐 북부판을 만든다(사용자 2026-12-09 「기존 남부 편을 수정해서 만들어」). 줄거리·장면·그림·한국어 뜻은 남부 편 그대로,
베트남어 대사만 북부 낱말·말끝·호칭으로 바꾼다.
  python3 tools/north_from_south_vi.py draft <작업폴더> <편id>...   표(north_words_vi)로 바꾼 초안 → <작업폴더>/<편id>.json (검수용: 남부·초안 나란히)
  python3 tools/north_from_south_vi.py apply <작업폴더> <편id>...   검수본 <작업폴더>/<편id>.fix.json → assets/data/dialogues/north/R1/<분야>/<편id>.json + north/index.json
검수본 꼴 = {"<턴 번호>": {"tl": 북부 대사, "tl_f": 여자판 북부 대사(남부에 tl_f 가 있을 때만)}} — 모든 턴.
독음은 남부·북부 회화 사전에서 만들고 초성을 북부식으로(finalize_vi.north_read). 사전에 없는 낱말은 '?' 로 남기고 목록을 찍는다.
그다음 ~/.venvs/vi/bin/python tools/add_lemmas_vi.py 로 낱말 칩을 다시 채운다."""
import collections, copy, glob, json, os, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / 'tools'))
from north_words_vi import north  # noqa: E402
from finalize_vi import core, north_read, P  # noqa: E402
from finalize_vi import fix_read  # noqa: E402

SOUTH = {Path(p).stem: p for p in glob.glob(str(R / 'assets/data/dialogues/south/R1/*/*.json'))}


def dic():
    c = collections.defaultdict(collections.Counter)
    for var in ('south', 'north'):
        for f in glob.glob(str(R / f'assets/data/dialogues/{var}/R1/*/*.json')):
            for t in json.load(open(f, encoding='utf-8'))['turns']:
                for a, b in ((t.get('tl', ''), t.get('rd', '')), (t.get('tl_f', ''), t.get('rd_f', ''))):
                    x, y = a.split(), b.split()
                    if x and len(x) == len(y):
                        for u, v in zip(x, y):
                            if core(u) and v.strip(P) and v.strip(P) != '·':
                                c[core(u)][north_read(u, v.strip(P))] += 1
    D = {k: v.most_common(1)[0][0] for k, v in c.items()}
    extra = R / 'tools/north_read_extra_vi.json'   # 사전에 없던 북부 낱말의 독음(손으로 적음)
    if extra.exists():
        D.update(json.load(open(extra, encoding='utf-8')))
    return D


def reading(tl, D, miss):
    out = []
    for w in tl.split():
        k = core(w)
        if k == '{name}' or not k:   # 이름 자리·부호만 있는 토큰(—, …)
            out.append(w); continue
        r = D.get(k)
        if r is None:
            miss[k] += 1; r = '?'
        m = re.match(r'^([' + re.escape(P) + r']*)(.*?)([' + re.escape(P) + r']*)$', w)
        out.append(m.group(1) + r + m.group(3))
    return north_read(tl, fix_read(tl, ' '.join(out))[0])


def draft(work, ids):
    os.makedirs(work, exist_ok=True)
    for e in ids:
        d = json.load(open(SOUTH[e], encoding='utf-8'))
        rows = []
        for t in d['turns']:
            r = {'num': t['num'], 'speaker': t['speaker'], 'ko': t['ko'], 'south': t['tl'], 'north': north(t['tl'])}
            if t.get('tl_f'):
                r['south_f'] = t['tl_f']; r['north_f'] = north(t['tl_f'])
            rows.append(r)
        json.dump({'id': e, 'speakers': d['speakers'], 'b_gender': d.get('b_gender'), 'scene': d['scene'], 'turns': rows},
                  open(f'{work}/{e}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('초안', len(ids))


def apply(work, ids):
    D = dic(); miss = collections.Counter()
    ip = R / 'assets/data/dialogues/north/index.json'; idx = json.load(open(ip, encoding='utf-8'))
    for e in ids:
        fx = json.load(open(f'{work}/{e}.fix.json', encoding='utf-8'))
        d = copy.deepcopy(json.load(open(SOUTH[e], encoding='utf-8')))
        d['variant'] = 'north'
        d['expressions'] = list(dict.fromkeys(north(x) for x in d['expressions']))
        for t in d['turns']:
            f = fx[str(t['num'])]
            t['tl'] = f['tl']; t['rd'] = reading(f['tl'], D, miss)
            if t.get('tl_f'):
                t['tl_f'] = f['tl_f']; t['rd_f'] = reading(f['tl_f'], D, miss)
            t.pop('lemmas_f', None)
            t['tags'] = [g for g in t.get('tags', []) if not g.startswith('expr:')] + ['expr:' + x for x in d['expressions'] if x.lower() in t['tl'].lower()]
        rel = Path(SOUTH[e]).relative_to(R / 'assets/data/dialogues/south')
        out = R / 'assets/data/dialogues/north' / rel; out.parent.mkdir(parents=True, exist_ok=True)
        open(out, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
        if str(rel) not in idx['episodes']:
            idx['episodes'].append(str(rel))
    open(ip, 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False, indent=1) + '\n')
    print('북부판', len(ids), '· 독음 없는 낱말', dict(miss.most_common()))


if __name__ == '__main__':
    cmd, work, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
    {'draft': draft, 'apply': apply}[cmd](work, ids)
