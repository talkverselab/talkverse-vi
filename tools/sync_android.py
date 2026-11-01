# -*- coding: utf-8 -*-
"""
app/index.html → android/app/src/main/assets/web/ 로 동기화.
- 영상 자막에서 만든 content/*.json 과 영상 파일은 **앱 번들에 넣지 않는다**(외부 저작물 — 2026-11-02 사용자 결정).
  예전에 복사돼 남은 assets/web/content·media 는 지운다. 콘텐츠는 나중에 서버(talkverse-api)에서 받는다.
- 브라우저 미리보기용 app/content/ 는 그대로 둔다(git 제외, 로컬 전용).
"""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP  = os.path.join(ROOT, "app")
DST  = os.path.join(ROOT, "android", "app", "src", "main", "assets", "web")

def main():
    os.makedirs(DST, exist_ok=True)
    shutil.copy2(os.path.join(APP, "index.html"), os.path.join(DST, "index.html"))
    for d in ("content", "media"):
        p = os.path.join(DST, d)
        if os.path.isdir(p): shutil.rmtree(p)
    old = os.path.join(DST, "juncture.json")
    if os.path.exists(old): os.remove(old)
    print(f"[ok] synced index.html → {os.path.relpath(DST, ROOT)} (content/media 제외)")

if __name__ == "__main__":
    main()
