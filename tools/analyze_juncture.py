# -*- coding: utf-8 -*-
"""
Longform — Juncture(Seam) 추출기.

칼집 원칙(Longform Seam Principle): 칼집은 '무거운 것끼리 잇는 큰 관절'에만.
 1) 임베딩 관절(관계절/분사/전치사구/동격) · 종속/등위절 · 문장경계만 후보
 2) 양쪽 단위가 각각 >= MIN_WORDS 단어(짧은 관계사/동명사절은 청크 안에 묶음)
 3) 원음에 실제 운율 단서(pause/lengthening/pitch reset)가 겹칠 때만 채택
 4) 칼집 간 최소 간격(한 호흡)

파이프라인: faster-whisper(단어 타임스탬프) + spaCy(의존구문) + librosa(운율).
출력: app/juncture.json (청크/칼집/측정 단서/피치·에너지 곡선)
"""
import json, re, statistics as st
import numpy as np
import librosa, spacy
from faster_whisper import WhisperModel
from faster_whisper.audio import decode_audio

VIDEO = r"C:\Users\Johnjeon\talkverse\en\media\grit_trim.mp4"
OUT   = r"C:\Users\Johnjeon\talkverse\en\app\juncture.json"
SR    = 16000

# ── 칼집 원칙 파라미터 ───────────────────────────────
MIN_WORDS   = 4      # 왼쪽 단위 최소 단어 수(무거움)
# 임베딩 타입별 최소 무게(단어) — 단순한 관계절·분사는 높게 잡아 제외
MIN_BY = {"relcl":7,"acl":7,"prep":5,"appos":5,
          "ccomp":5,"advcl":5,"xcomp":5,"csubj":5,"acomp":5,"conj":5}
MIN_GAP_S   = 0.8    # 칼집 간 최소 간격(한 호흡)
CUE_PAUSE   = 120    # ms
CUE_LENG    = 1.30   # ×
CUE_RESET   = 25     # Hz
SENT_PAUSE  = 250    # 문장경계로 인정할 최소 멈춤(ms)

def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    return max(1, len(re.findall(r"[aeiouy]+", w))) if w else 1

def median_f0(f0, t0, t1, hop):
    a = int(t0*SR/hop); b = max(a+1, int(t1*SR/hop))
    seg = f0[a:b]; seg = seg[np.isfinite(seg)]
    return float(np.median(seg)) if len(seg) else float("nan")

def tool_for(dep, pos):
    if dep in ("relcl",) or dep == "acl:relcl":           return "관계절 (relative clause)"
    if dep == "acl":                                      return "분사 (participle)"
    if dep == "prep":                                     return "전치사구 (prepositional phrase)"
    if dep == "appos":                                    return "동격 (appositive)"
    if dep in ("ccomp","advcl","xcomp","csubj","acomp"):  return "종속절 (subordinate clause)"
    if dep == "conj":                                     return "등위접속 (coordination)"
    return "절 경계 (clause boundary)"

def main():
    print("[1/5] 오디오 디코드...", flush=True)
    audio = decode_audio(VIDEO); dur = len(audio)/SR

    print("[2/5] 전사(faster-whisper base.en)...", flush=True)
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    segs,_ = model.transcribe(audio, language="en", word_timestamps=True,
                              vad_filter=True, beam_size=5)
    words=[]
    for s in segs:
        for w in (s.words or []):
            t=w.word.strip()
            if t: words.append({"w":t,"start":round(w.start,3),"end":round(w.end,3)})
    while len(words)>1 and words[1]["start"]-words[0]["end"]>2.5: words.pop(0)
    while len(words)>1 and words[-1]["start"]-words[-2]["end"]>2.5: words.pop()
    print(f"      단어 {len(words)}개 · {dur:.1f}s", flush=True)

    print("[3/5] 피치/에너지 분석...", flush=True)
    hop=160
    f0,_,_ = librosa.pyin(audio, sr=SR, fmin=75, fmax=400, frame_length=1024, hop_length=hop)
    rms = librosa.feature.rms(y=audio, frame_length=1024, hop_length=hop)[0]
    ds=5; fps=SR/hop/ds
    contour_t=[round(k*ds*hop/SR,3) for k in range(len(f0[::ds]))]
    contour_f0=[None if not np.isfinite(v) else round(float(v),1) for v in f0[::ds]]
    rmax=float(np.max(rms)) or 1.0
    contour_e=[round(float(v)/rmax,3) for v in rms[::ds]]

    # 단어 경계별 운율 측정(boundary i = word i 와 i+1 사이)
    rates=[(w["end"]-w["start"])/syllables(w["w"]) for w in words]
    base_rate=st.median(rates) if rates else .2
    bnd={}
    for i in range(len(words)-1):
        cur,nxt=words[i],words[i+1]
        pause=round(max(0.,nxt["start"]-cur["end"])*1000)
        leng=round(rates[i]/base_rate,2) if base_rate else 1.
        fe=median_f0(f0,max(0,cur["end"]-.10),cur["end"],hop)
        fn=median_f0(f0,nxt["start"],nxt["start"]+.10,hop)
        reset=round(fn-fe) if (np.isfinite(fe) and np.isfinite(fn)) else None
        labels=[]
        if pause>=CUE_PAUSE: labels.append("pause")
        if leng>=CUE_LENG:   labels.append("lengthening")
        if reset is not None and abs(reset)>=CUE_RESET: labels.append("pitch reset")
        bnd[i]={"pause_ms":pause,"lengthening":leng,"pitch_reset_hz":reset,"cue_labels":labels}

    print("[4/5] 구문 분석 + 임베딩 관절 탐지...", flush=True)
    nlp=spacy.load("en_core_web_sm")
    # 단어 -> 문자 오프셋, spaCy 토큰을 단어 인덱스로 정렬
    text=""; spans=[]
    for i,w in enumerate(words):
        if i>0: text+=" "
        s=len(text); text+=w["w"]; spans.append((s,len(text)))
    def widx(char):                      # 문자 오프셋 -> 단어 인덱스
        for i,(a,b) in enumerate(spans):
            if a<=char<b: return i
        return len(words)-1
    doc=nlp(text)

    EMB={"relcl","acl","prep","appos","ccomp","advcl","xcomp","csubj","acomp","conj"}
    cand=[]   # 후보 칼집
    # (a) 임베딩 관절
    for tok in doc:
        dep=tok.dep_
        if dep not in EMB: continue
        # 전치사구는 '명사에 붙는' 후치수식만(동사 부착 PP 제외)
        if dep=="prep" and tok.head.pos_ not in ("NOUN","PROPN"): continue
        if dep=="conj" and tok.pos_!="VERB": continue            # 절 등위만
        sub=list(tok.subtree)
        ws=widx(min(t.idx for t in sub))
        we=widx(max(t.idx for t in sub))
        clen=we-ws+1
        if clen<MIN_BY.get(dep,MIN_WORDS) or ws==0: continue     # 타입별 무거움 조건
        cand.append({"wi":ws,"type":"embedding","dep":dep,"pos":tok.pos_,"clen":clen})
    # (b) 문장 경계
    for sent in list(doc.sents)[1:]:
        ws=widx(sent[0].idx)
        if ws>0: cand.append({"wi":ws,"type":"sentence","dep":"sent","pos":"","clen":len(sent)})

    # 중복 wi 정리(임베딩 우선)
    by_wi={}
    for c in cand:
        if c["wi"] not in by_wi or (c["type"]=="embedding" and by_wi[c["wi"]]["type"]=="sentence"):
            by_wi[c["wi"]]=c
    cand=sorted(by_wi.values(), key=lambda c:c["wi"])

    print("[5/5] 운율 검증 + 간격/무게 필터...", flush=True)
    seams=[]; prev_wi=0; prev_t=-9
    for c in cand:
        wi=c["wi"]; b=bnd.get(wi-1)
        if not b: continue
        left_len=wi-prev_wi
        # 무거운 것끼리: 왼쪽 단위도 충분히 길어야
        if left_len<MIN_WORDS: continue
        # 운율 실재: 임베딩은 단서 1개+, 문장경계는 충분한 멈춤
        if c["type"]=="embedding" and not b["cue_labels"]: continue
        if c["type"]=="sentence"  and b["pause_ms"]<SENT_PAUSE and not b["cue_labels"]: continue
        at=words[wi]["start"]
        if at-prev_t<MIN_GAP_S: continue                          # 한 호흡 간격
        tool = "문장 경계 (sentence boundary)" if c["type"]=="sentence" else tool_for(c["dep"],c["pos"])
        seams.append({
            "i":wi-1, "at":round(at,3), "next_word":words[wi]["w"],
            "type":c["type"], "tool":tool,
            "pause_ms":b["pause_ms"], "lengthening":b["lengthening"],
            "pitch_reset_hz":b["pitch_reset_hz"], "cue_labels":b["cue_labels"] or ["pause"],
        })
        prev_wi=wi; prev_t=at

    # 칼집 기준 청크 분할
    seam_idx={s["i"] for s in seams}; chunks=[]; cur=[]
    for i,w in enumerate(words):
        cur.append(w)
        if i in seam_idx or i==len(words)-1:
            chunks.append({"text":" ".join(x["w"] for x in cur).replace(" ,",",").replace(" .","."),
                           "start":cur[0]["start"],"end":cur[-1]["end"]})
            cur=[]

    out={"video":"../media/grit_trim.mp4","duration":round(dur,3),
         "principle":"heavy embedding joints (>=%d words) validated by prosody"%MIN_WORDS,
         "words":[{"w":w["w"],"start":w["start"],"end":w["end"]} for w in words],
         "chunks":chunks,"seams":seams,
         "contour":{"fps":round(fps,2),"t":contour_t,"f0":contour_f0,"e":contour_e}}
    with open(OUT,"w",encoding="utf-8") as f: json.dump(out,f,ensure_ascii=False,indent=1)

    print(f"\n[ok] {OUT}")
    print(f"  청크 {len(chunks)} · 칼집 {len(seams)} (이전 19개에서 축소)")
    for s in seams:
        c=chunks[[ch["start"] for ch in chunks].index(s["at"])] if any(ch["start"]==s["at"] for ch in chunks) else None
        print(f"   t={s['at']:5.2f} [{s['type'][:4]}] →'{s['next_word']:<9}' "
              f"pause={s['pause_ms']:>4} leng×{s['lengthening']:<4} reset={s['pitch_reset_hz']} "
              f"[{', '.join(s['cue_labels'])}]  {s['tool']}")
    print("\n  --- 청크(긴 단위) ---")
    for ch in chunks: print(f"   [{ch['start']:5.2f}-{ch['end']:5.2f}] {ch['text']}")

if __name__=="__main__":
    main()
