# Malay shorts (from 25 Dec 2026)
Owner's rule: 10 Malay shorts a day, 06:00-21:00 MYT, on Facebook reel, TikTok and YouTube; English posts keep running; join several shorts into one 16:9 YouTube video.

1. Scripts: `scripts_my.py`, `scripts_b.py`. One clip = one or two sentences, numbers written as words. "e-wallet" is spoken from "i-wolet", PIDM from "P I D M".
2. Voice: `say.py` (free CPU Space eaysu/Chatterbox-Multi-CPU, language ms, reference = Husein sample of chiacy/malaysian-tts-1.7b). Native Husein is better but uses the daily ZeroGPU quota. About 45-60 s per clip.
3. Check every clip with `asr.py` (no hint words: hints make it invent text). It writes Malay roughly, sometimes in Vietnamese spelling: read it by sound. Look for lost sentences and extra sounds at the end (`env.py`), cut with `CUTS` in `tl.py`.
4. `python3 tl.py my06` joins and times, `sheet.py out.jpg my06` previews, `render.py my06` renders OUT_my06.mp4.
5. Scenes: `cerita.py`, `cerita2.py` (SC = scene per sentence, CV = cover, end question, music). Style kit: `pop.py`.
6. 16:9: `wide.py` + a list like `w7.py`.
7. Buffer: 10 waiting posts per channel, the rest as drafts. YouTube: Zapier about 3 uploads per window; Buffer 1 YouTube post per 24 h.

## Six new styles (25 Dec) - made from the motion ideas in Safin's 20 template videos
Folder `source-gaya/`. No logos, faces or pictures from the templates are used.
1 NEON (`gaya1.py`: n_bal, n_search, n_rows, n_num) questions, tips, bank warnings
2 KAD 3D (`gaya1.py`: c_num, c_bars, c_row, warp) money, salary, lists
3 CHAT (`gaya2.py`: h_head, h_msg, h_dots, h_flip) couple stories
4 KACA (`gaya2.py`: l_ask, l_pin; `alam.py`: painted landscapes, add one per place) travel
5 PUTIH (`gaya3.py`: w_words, w_btn, own objects) funny everyday topics
6 GELOMBANG (`gaya3.py`: orb, wave, dcap) feelings, psychology
`contoh.py` = sample (`st <n> <times>` stills, `clip <n>`, `join`), `bunyi.py` = interface sounds, `neo.py` = shared kit.
Rule: never the same style twice in a row; the paper-sticker style (`pop.py`) stays as the seventh.
Check `k.c.status()==0` every frame: a zero scale stops all later drawing (guarded in cairoffi_shim.py).
