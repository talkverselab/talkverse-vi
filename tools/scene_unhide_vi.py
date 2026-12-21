#!/usr/bin/env python3
"""그림 없는 회화 숨김 풀기(2026-12-11 첫 심사 「그림 빈칸 금지」) — 서버 장면 매니페스트에 컷이 다 올라간 편을
dialogues/{south,north}/index.json 의 "hidden" 에서 뺀다. 그다음 tools/script_publish.py --publish 로 rev 를 올릴 것.
  python3 tools/scene_unhide_vi.py
"""
import json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raw = subprocess.run(['curl', '-s', '-A', 'curl/8', 'https://auth.talkverse.uk/art/vi/scene/manifest'], capture_output=True, text=True).stdout
have = {}
for i in json.loads(raw)['items']:
    have[i['episode']] = have.get(i['episode'], 0) + 1
for side in ('south', 'north'):
    p = ROOT / f'assets/data/dialogues/{side}/index.json'
    text = p.read_text(encoding='utf-8')
    old = json.loads(text).get('hidden', [])
    keep = []
    for f in old:
        e = json.loads((p.parent / f).read_text(encoding='utf-8'))
        # 4컷 편(12-21 uk 공용 규칙: 대사를 컷 수로 등분)은 4장이면 다 찬 것
        if have.get(e['id'], 0) >= min(4, -(-len(e['turns']) // 2)):
            print('풀기', side, e['id'])
        else:
            keep.append(f)
    line = next(l for l in text.split('\n') if l.strip().startswith('"hidden"'))
    text = text.replace(line, '  "hidden": ' + json.dumps(keep, ensure_ascii=False) + ',')
    json.loads(text)
    p.write_text(text, encoding='utf-8')
    print(side, len(old), '->', len(keep))
