# Malay shorts (from 25 Dec 2026)
Owner's rule: 10 Malay shorts a day, 06:00-21:00 MYT, on Facebook reel, TikTok and YouTube; English posts keep running; join several shorts into one 16:9 YouTube video.

1. Scripts: `scripts_my.py`, `scripts_b.py`. One clip = one or two sentences, numbers written as words. "e-wallet" is spoken from "i-wolet", PIDM from "P I D M".
2. Voice: `say.py` (free CPU Space eaysu/Chatterbox-Multi-CPU, language ms, reference = Husein sample of chiacy/malaysian-tts-1.7b). Native Husein is better but uses the daily ZeroGPU quota. About 45-60 s per clip.
3. Check every clip with `asr.py` (no hint words: hints make it invent text). It writes Malay roughly, sometimes in Vietnamese spelling: read it by sound. Look for lost sentences and extra sounds at the end (`env.py`), cut with `CUTS` in `tl.py`.
4. `python3 tl.py my06` joins and times, `sheet.py out.jpg my06` previews, `render.py my06` renders OUT_my06.mp4.
5. Scenes: `cerita.py`, `cerita2.py` (SC = scene per sentence, CV = cover, end question, music). Style kit: `pop.py`.
6. 16:9: `wide.py` + a list like `w7.py`.
7. Buffer: 10 waiting posts per channel, the rest as drafts. YouTube: Zapier about 3 uploads per window; Buffer 1 YouTube post per 24 h.
