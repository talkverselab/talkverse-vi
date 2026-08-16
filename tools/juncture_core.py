# -*- coding: utf-8 -*-
"""
English Hinge — Juncture(칼집) 분석 코어.

입력: 단어 타임스탬프 리스트 [{"w","start","end"}] (+선택: 오디오 파형)
출력: {"words","chunks","seams","contour","duration","principle"} — 앱이 읽는 스키마

칼집 원칙(Seam Principle): 칼집은 '무거운 것끼리 잇는 큰 관절'에만.
 1) 임베딩 관절(관계절/분사/전치사구/동격) · 종속/등위절 · 문장경계만 후보
 2) 양쪽 단위가 각각 >= MIN_WORDS 단어
 3) 운율 단서(pause/lengthening/pitch reset)가 겹칠 때만 채택
    - 오디오가 없으면(자막만) pause·lengthening 은 단어 타이밍으로 근사, pitch 는 생략
 4) 칼집 간 최소 간격(한 호흡)
"""
import re, statistics as st

SR = 16000

MIN_WORDS   = 4
MIN_BY = {"relcl":7,"acl":7,"prep":5,"appos":5,
          "ccomp":5,"advcl":5,"xcomp":5,"csubj":5,"acomp":5,"conj":5}
MIN_GAP_S   = 0.8
CUE_PAUSE   = 120    # ms
CUE_LENG    = 1.30   # ×
CUE_RESET   = 25     # Hz
SENT_PAUSE  = 250    # ms

# ───────────────────────── 언어 ─────────────────────────
# spaCy 모델: 없으면 자동 다운로드(pip). 목록에 없는 언어는 문장경계(구두점)만.
SPACY_MODEL = {"en":"en_core_web_sm","ja":"ja_core_news_sm","zh":"zh_core_web_sm","ko":"ko_core_news_sm",
               "de":"de_core_news_sm","fr":"fr_core_news_sm","es":"es_core_news_sm","it":"it_core_news_sm",
               "pt":"pt_core_news_sm","nl":"nl_core_news_sm","ru":"ru_core_news_sm","pl":"pl_core_news_sm",
               "sv":"sv_core_news_sm","da":"da_core_news_sm","fi":"fi_core_news_sm","nb":"nb_core_news_sm",
               "el":"el_core_news_sm","ro":"ro_core_news_sm","ca":"ca_core_news_sm","hr":"hr_core_news_sm",
               "lt":"lt_core_news_sm","mk":"mk_core_news_sm","sl":"sl_core_news_sm","uk":"uk_core_news_sm"}
NOSPACE    = {"ja","zh","th"}                        # 띄어쓰기 없는 언어 → 문자 단위 정렬/연결
HEAD_FINAL = {"ja","ko","tr","hi","ta","te","mn"}    # 수식절이 명사 '앞'에 오는 언어 → 관절이 subtree 끝에

def base_lang(lang): return (lang or "en").split("-")[0].lower()
def joiner(lang): return "" if base_lang(lang) in NOSPACE else " "

_nlp = {}
def nlp(lang="en"):
    import spacy
    lg = base_lang(lang)
    if lg in _nlp: return _nlp[lg]
    name = SPACY_MODEL.get(lg)
    if name:
        try: _nlp[lg] = spacy.load(name)
        except OSError:
            print(f"      spaCy 모델 {name} 다운로드…", flush=True)
            from spacy.cli import download; download(name)
            _nlp[lg] = spacy.load(name)
    else:
        print(f"      [{lg}] 전용 spaCy 모델 없음 → 문장경계(구두점)만 사용", flush=True)
        try: n = spacy.blank(lg)
        except Exception: n = spacy.blank("xx")
        n.add_pipe("sentencizer"); _nlp[lg] = n
    return _nlp[lg]

def syllables(w, lang="en"):
    lg = base_lang(lang)
    if lg in ("ja","zh","ko","th"):
        return max(1, len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\u0e00-\u0e7f]", w)))
    w = re.sub(r"[^a-z\u00c0-\u024f]", "", w.lower())
    return max(1, len(re.findall(r"[aeiouy\u00e0-\u00e6\u00e8-\u00ef\u00f2-\u00f6\u00f9-\u00fc\u0153]+", w))) if w else 1

def tool_for(dep, pos, lang="en"):
    if base_lang(lang) in HEAD_FINAL and dep in ("acl","relcl"): return "연체수식절 (adnominal clause)"
    if dep in ("relcl",) or dep == "acl:relcl":           return "관계절 (relative clause)"
    if dep == "acl":                                      return "분사 (participle)"
    if dep == "prep":                                     return "전치사구 (prepositional phrase)"
    if dep == "appos":                                    return "동격 (appositive)"
    if dep in ("ccomp","advcl","xcomp","csubj","acomp"):  return "종속절 (subordinate clause)"
    if dep in ("obl","nmod"):                             return "수식구 (oblique / nominal modifier)"
    if dep == "conj":                                     return "등위접속 (coordination)"
    return "절 경계 (clause boundary)"

# ───────────────────────── 단어 소스 ─────────────────────────
def words_from_audio(audio, model_size=None, lang=None):
    """faster-whisper 로 단어 타임스탬프 추출. lang=None 이면 자동 감지. returns (words, lang)"""
    from faster_whisper import WhisperModel
    if model_size is None: model_size = "base.en" if (lang and base_lang(lang) == "en") else "base"
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segs, info = model.transcribe(audio, language=(base_lang(lang) if lang else None), word_timestamps=True,
                                  vad_filter=True, beam_size=5)
    words = []
    for s in segs:
        for w in (s.words or []):
            t = w.word.strip()
            if t: words.append({"w": t, "start": round(w.start, 3), "end": round(w.end, 3)})
    while len(words) > 1 and words[1]["start"] - words[0]["end"] > 2.5: words.pop(0)
    while len(words) > 1 and words[-1]["start"] - words[-2]["end"] > 2.5: words.pop()
    return words, (lang or getattr(info, "language", "en"))

def words_from_json3(j, t0=0.0, t1=None, lang="en"):
    """유튜브 json3 자막 → 단어 타임스탬프.
    ASR(자동) 자막은 세그먼트별 tOffsetMs 가 있어 단어 단위, 수동 자막은 줄 단위 → 단어를 균등 배분."""
    raw = []   # (start_s, end_s_or_None, text)
    for e in j.get("events", []):
        segs = e.get("segs")
        if not segs: continue
        base = e.get("tStartMs", 0); dur = e.get("dDurationMs", 0)
        toks = []
        for s in segs:
            txt = (s.get("utf8") or "").replace("\n", " ").strip()
            if not txt: continue
            toks.append((base + s.get("tOffsetMs", 0), txt))
        if not toks: continue
        if len(toks) == 1 and " " in toks[0][1]:
            # 줄 단위 자막: 단어를 줄 길이 비례로 균등 배분
            ws = toks[0][1].split()
            per = dur / max(1, len(ws))
            for k, w in enumerate(ws):
                raw.append([ (base + k*per)/1000, (base + (k+1)*per)/1000, w ])
        else:
            for k, (ms, txt) in enumerate(toks):
                nxt = toks[k+1][0] if k+1 < len(toks) else base + dur
                for w in txt.split():
                    raw.append([ ms/1000, nxt/1000, w ])
    raw.sort(key=lambda r: r[0])
    # end 가 다음 단어 start 를 넘지 않게 + 너무 긴 꼬리 자르기
    words = []
    for k, (s, e, w) in enumerate(raw):
        if k+1 < len(raw): e = min(e, raw[k+1][0])
        e = min(e, s + 1.0)
        if e <= s: e = s + 0.05
        words.append({"w": w, "start": round(s, 3), "end": round(e, 3)})
    words = [w for w in words if w["start"] >= t0 and (t1 is None or w["end"] <= t1)]
    # 자동자막은 단어 '시작'만 있어 end=다음 시작 → 침묵이 단어 길이에 흡수됨.
    # 음절당 기준 속도로 발화 길이를 추정해 초과분을 pause 로 돌려준다(lengthening 은 측정 불가 → 보수적).
    if words:
        rates = [(w["end"]-w["start"])/syllables(w["w"], lang) for w in words]
        base = st.median(rates)
        for w in words:
            exp = base*syllables(w["w"], lang)*1.25
            if w["end"]-w["start"] > exp+0.15: w["end"] = round(w["start"]+exp, 3)
    return words

def transfer_punct(words, ref_text, lang="en"):
    """구두점 없는 단어열(자동자막)에 수동자막 텍스트의 구두점·대소문자를 옮긴다(시퀀스 정렬)."""
    import difflib
    if base_lang(lang) in NOSPACE:
        # 문자 단위 정렬: 일치한 문자 뒤에 오는 구두점을 해당 단어 끝에 붙인다
        PUNCT = "。、，．！？「」『』（）：；…,.!?;:"
        chars = []; owner = []
        for i, w in enumerate(words):
            for ch in w["w"]:
                if not ch.isspace(): chars.append(ch); owner.append(i)
        ref = [c for c in ref_text if not c.isspace()]
        sm = difflib.SequenceMatcher(a=chars, b=ref, autojunk=False)
        last_owner = None
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal": last_owner = owner[i2-1]
            elif tag in ("insert", "replace") and last_owner is not None:
                p = "".join(c for c in ref[j1:j2] if c in PUNCT)
                if p and not words[last_owner]["w"].endswith(tuple(PUNCT)): words[last_owner]["w"] += p
        return words
    ref = ref_text.split()
    norm = lambda t: re.sub(r"[^a-z0-9']", "", t.lower())
    a = [norm(w["w"]) for w in words]; b = [norm(t) for t in ref]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2-i1): words[i1+k]["w"] = ref[j1+k]
        elif tag == "replace" and (i2-i1) == (j2-j1):
            for k in range(i2-i1):
                if norm(words[i1+k]["w"]) and norm(words[i1+k]["w"]) == b[j1+k]: words[i1+k]["w"] = ref[j1+k]
    return words

def json3_text(j):
    out = []
    for e in j.get("events", []):
        for s in e.get("segs") or []:
            t = (s.get("utf8") or "").replace("\n", " ").strip()
            if t: out.append(t)
    return " ".join(out)

# ───────────────────────── 운율 ─────────────────────────
def _median_f0(f0, t0, t1, hop):
    import numpy as np
    a = int(t0*SR/hop); b = max(a+1, int(t1*SR/hop))
    seg = f0[a:b]; seg = seg[np.isfinite(seg)]
    return float(np.median(seg)) if len(seg) else float("nan")

def prosody(words, audio=None, leng_ok=True, lang="en"):
    """경계별 운율 측정 + (오디오 있으면) 피치/에너지 곡선. returns (bnd, contour|None)"""
    import numpy as np
    rates = [(w["end"]-w["start"])/syllables(w["w"], lang) for w in words]
    base_rate = st.median(rates) if rates else .2
    f0 = None; hop = 160; contour = None
    if audio is not None:
        import librosa
        f0, _, _ = librosa.pyin(audio, sr=SR, fmin=75, fmax=400, frame_length=1024, hop_length=hop)
        rms = librosa.feature.rms(y=audio, frame_length=1024, hop_length=hop)[0]
        ds = 5; fps = SR/hop/ds
        rmax = float(np.max(rms)) or 1.0
        contour = {"fps": round(fps, 2),
                   "t":  [round(k*ds*hop/SR, 3) for k in range(len(f0[::ds]))],
                   "f0": [None if not np.isfinite(v) else round(float(v), 1) for v in f0[::ds]],
                   "e":  [round(float(v)/rmax, 3) for v in rms[::ds]]}
    bnd = {}
    for i in range(len(words)-1):
        cur, nxt = words[i], words[i+1]
        pause = round(max(0., nxt["start"]-cur["end"])*1000)
        leng = round(rates[i]/base_rate, 2) if base_rate else 1.
        reset = None
        if f0 is not None:
            fe = _median_f0(f0, max(0, cur["end"]-.10), cur["end"], hop)
            fn = _median_f0(f0, nxt["start"], nxt["start"]+.10, hop)
            reset = round(fn-fe) if (np.isfinite(fe) and np.isfinite(fn)) else None
        labels = []
        if pause >= CUE_PAUSE: labels.append("pause")
        if leng_ok and leng >= CUE_LENG: labels.append("lengthening")
        if reset is not None and abs(reset) >= CUE_RESET: labels.append("pitch reset")
        bnd[i] = {"pause_ms": pause, "lengthening": leng, "pitch_reset_hz": reset, "cue_labels": labels}
    return bnd, contour

# ───────────────────────── 칼집 ─────────────────────────
def find_seams(words, bnd, lang="en"):
    lg = base_lang(lang); sp = joiner(lang)
    text = ""; spans = []
    for i, w in enumerate(words):
        if i > 0: text += sp
        s = len(text); text += w["w"]; spans.append((s, len(text)))
    def widx(char):
        for i, (a, b) in enumerate(spans):
            if a <= char < b: return i
        return len(words)-1
    doc = nlp(lang)(text)

    # spaCy 영어 라벨 + UD 라벨(다국어 모델) 모두 수용
    EMB = {"relcl","acl","acl:relcl","prep","appos","ccomp","advcl","xcomp","csubj","acomp","conj",
           "obl","nmod","advcl:relcl","acl:cleft"}
    cand = []
    has_parser = doc.has_annotation("DEP")
    for tok in (doc if has_parser else []):
        dep = tok.dep_
        if dep not in EMB: continue
        if dep == "prep" and tok.head.pos_ not in ("NOUN","PROPN"): continue
        if dep == "nmod" and tok.head.pos_ not in ("NOUN","PROPN"): continue
        if dep == "obl" and lg not in HEAD_FINAL: continue
        if dep == "conj" and tok.pos_ != "VERB": continue
        sub = list(tok.subtree)
        ws = widx(min(t.idx for t in sub)); we = widx(max(t.idx for t in sub))
        clen = we-ws+1
        if clen < MIN_BY.get(dep.split(":")[0], MIN_WORDS): continue
        # 관절 위치: 오른쪽 가지 언어(영어 등)는 수식절 '시작', 머리-마지막 언어(일·한 등)는 수식절 '끝' 다음
        wi = we+1 if lg in HEAD_FINAL else ws
        if wi <= 0 or wi >= len(words): continue
        cand.append({"wi": wi, "type": "embedding", "dep": dep, "pos": tok.pos_, "clen": clen})
    for sent in list(doc.sents)[1:]:
        ws = widx(sent[0].idx)
        if ws > 0: cand.append({"wi": ws, "type": "sentence", "dep": "sent", "pos": "", "clen": len(sent)})

    by_wi = {}
    for c in cand:
        if c["wi"] not in by_wi or (c["type"] == "embedding" and by_wi[c["wi"]]["type"] == "sentence"):
            by_wi[c["wi"]] = c
    cand = sorted(by_wi.values(), key=lambda c: c["wi"])

    seams = []; prev_wi = 0; prev_t = -9
    for c in cand:
        wi = c["wi"]; b = bnd.get(wi-1)
        if not b: continue
        if wi-prev_wi < MIN_WORDS: continue
        if c["type"] == "embedding" and not b["cue_labels"]: continue
        if c["type"] == "sentence" and b["pause_ms"] < SENT_PAUSE and not b["cue_labels"]: continue
        at = words[wi]["start"]
        if at-prev_t < MIN_GAP_S: continue
        tool = "문장 경계 (sentence boundary)" if c["type"] == "sentence" else tool_for(c["dep"].split(":")[0], c["pos"], lang)
        seams.append({"i": wi-1, "at": round(at, 3), "next_word": words[wi]["w"],
                      "type": c["type"], "tool": tool,
                      "pause_ms": b["pause_ms"], "lengthening": b["lengthening"],
                      "pitch_reset_hz": b["pitch_reset_hz"], "cue_labels": b["cue_labels"] or ["pause"]})
        prev_wi = wi; prev_t = at
    return seams

def chunks_from(words, seams, lang="en"):
    sp = joiner(lang)
    seam_idx = {s["i"] for s in seams}; chunks = []; cur = []
    for i, w in enumerate(words):
        cur.append(w)
        if i in seam_idx or i == len(words)-1:
            chunks.append({"text": sp.join(x["w"] for x in cur).replace(" ,", ",").replace(" .", "."),
                           "start": cur[0]["start"], "end": cur[-1]["end"]})
            cur = []
    return chunks

def analyze(words, audio=None, duration=None, leng_ok=None, lang="en"):
    """leng_ok: 길이(lengthening) 단서 신뢰 여부. 자막 타이밍만 있을 땐 False (기본: 오디오 있을 때만)"""
    if leng_ok is None: leng_ok = audio is not None
    bnd, contour = prosody(words, audio, leng_ok, lang)
    seams = find_seams(words, bnd, lang)
    chunks = chunks_from(words, seams, lang)
    if duration is None:
        duration = words[-1]["end"] if words else 0
    return {"duration": round(float(duration), 3),
            "principle": "heavy embedding joints (>=%d words) validated by prosody%s"
                         % (MIN_WORDS, "" if audio is not None else " (timing-only, no pitch)"),
            "lang": lang,
            "words": [{"w": w["w"], "start": w["start"], "end": w["end"]} for w in words],
            "chunks": chunks, "seams": seams, "contour": contour}

def report(out):
    print(f"  청크 {len(out['chunks'])} · 칼집 {len(out['seams'])} · {out['duration']:.1f}s")
    for s in out["seams"]:
        print(f"   t={s['at']:6.2f} [{s['type'][:4]}] →'{s['next_word']:<9}' "
              f"pause={s['pause_ms']:>4} leng×{s['lengthening']:<4} reset={s['pitch_reset_hz']} "
              f"[{', '.join(s['cue_labels'])}]  {s['tool']}")
