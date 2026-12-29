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

## Production in the six styles (from 26 Dec)
- `source-gaya/hari.py` = engine (cover in the first 2 frames, captions, end question, sounds). `hari1.py` (my11-my15) and `hari2.py` (my16-my20) = scenes. New day: write `scripts_d.py` (voices with `runc.py`, about 45 s a clip), `tl.py`, then `hari3.py`; `sh` = preview, `r` = render (two at a time, about 100 s each).
- `lebar.py` + `gabung.py` + `lthumb.py` + `plan3.py` = 16:9 long video: scenes are redrawn without captions on the left, big captions on the right, ten titles at the end. `L_*.wav`/`L_*.mp4` parts are joined.
- YouTube: the owner wants uploads one hour apart. Zapier takes a few uploads, then it throttles; the rest go up as small copies (3.8 MB limit, `enc2.sh` idea: SVT-AV1) through YouTube Studio in his Chrome, then title/tags/publishAt with a videos.update PUT.
- State 25 Dec 20:30: my11-my20 on YouTube (private, publish Sat 26 Dec 06 07 10 11 14 16 17 18 19 20 MYT), Buffer Facebook/TikTok at the same hours (my14 at 12), part of them still drafts until places free up.

## Last step for every video (Safin's skill "video-final-metadata", 26 Dec)
Render at crf 18, then `source-gaya/finalize.sh in.mp4 out.mp4 "title" msa|eng` (stream copy). Author and copyright are The Hidden Mind here, not Shafin Ahmed Malaysia (that is the Bangla page). No fake device tags, and AI labels on the platforms stay as they are.
- 26 Dec: my21-my25 (`hari3.py`) made on request in about 30 minutes; not yet on YouTube except my25 (Buffer, Sat 22:15): my21-my24. TikTok through Buffer: at most 15 posts a day, drafts of that day count too. The joined 16:9 video moved to Sun 22:30.
- English versions en21-en25 (26 Dec): `scripts_en.py` + `runen.py` (free Kokoro voice, called straight from the shell, 3 s a clip), `hari4.py` scenes, each in another style than the Malay one, 33-41 s because the owner found 25 s short.
- my26-my30 (made Sat 26 Dec evening, for Sun 27): `scripts_f.py`, `hari5.py`. Kenyir landscape = five painted layers with a rising water level (`kenyir`). Voice took about 55 s a clip.
  YouTube (uploaded, private + publishAt Sun): my28 1YkdVQxZGW8 06:00 | my26 bzm0MLY_Wcc 17:00 | my30 67sTZEc0IEg 18:00 | my27 iVXaxrwl93U 19:00 | my29 7PUzgbxV9Ik 20:00
  Buffer Facebook + TikTok Sun: my28 16:00, my26 17:00, my30 18:00, my27 19:00, my29 20:00 (drafts until places come free). TikTok English drafts moved: 41 messages Tue 21:30, suitcase Wed 21:30.

## 27 Dec 2026, 10:55
- my31 "Kamu Sedang Dibina" (line-art style `garis` in hari6.py; little-girl voice). Voice: Space chiacy/malaysian-tts-1.7b, speaker `idayu` (called through the Hugging Face connector, small free daily quota), then `anak3.py kid()` raises pitch and formants to a child voice; `split31.py` cuts it into sentences.
- my31 posts: Facebook 27 Dec 11:05, TikTok 12:10, YouTube 22:15 (Buffer).
- YouTube Buffer posts moved one day: joined-5-ms Mon 28 22:30, 10 Kisah Tue 29 22:45, Nice to Everyone Wed 30 22:55, He Heard a Suitcase Thu 31 23:05.
- TikTok allows 15 posts in any 24 hours; "$900" is a draft for Wed 30 09:00.

## 27 Dec 2026, 15:50: Monday's six Malay videos (my32-my37, hari7.py, scripts_h.py)
- Facebook Mon: my35 08:00, my32 10:00, my37 12:30, my36 15:00, my33 18:00 scheduled; my34 20:30 is a DRAFT (6b30c05f6a8dfd2bf795b016), switch on when a place is free.
- TikTok Mon: my35 08:10, my32 10:00, Her last message 11:00, my37 12:00 scheduled; DRAFTS: Come back 13:00 (6b2d0152cf4001168b72bdb3), my36 14:00 (6b30c06108ffecf39ed2c7b5), rain 15:00 (6b2d56aaa2e9933895f7c9cc), 20 missed 17:00 (6b2f58cc6a8dfd2bf7165a25), my33 18:10 (6b30c06237f76de5f0d1a3a7), my34 20:20 (6b30c062b240e18b874df513), Door 21:30 (6b2d01532880381f19519c42).
- YouTube: my32-my37 not uploaded yet (Zapier 429, laptop Chrome not connected). my31 goes out by Buffer Sun 22:15.
- The YouTube "Deleted video" titles seen on 27 Dec morning were an API glitch; all titles were normal again at 15:00.

## 28 Dec 2026, 15:55: Tuesday's six Malay videos (my38-my43, hari8.py, scripts_i.py)
- Views so far: husband-wife feelings win by far on YouTube ("Kenapa Suami Duduk Lama Dalam Kereta" 1,390), then scam warnings; English shorts and TikTok almost nothing. Topics chosen from that.
- my38 wife tells stories (orb), my39 quiet husband (line art, new man figure `lelaki`), my40 "tak ada apa-apa" (chat), my41 fake child + 997 (neon), my42 one plate (white), my43 one bed two phones (cards).
- `pratonton.py 24 my38` previews scenes with guessed timings before the voices exist.
- Facebook Tue: my42 10:30, my41 12:00 scheduled; drafts my43 14:00 (6b3215461ba997d516316cb0), my40 18:15 (6b3215471ba997d516316cb2), my39 19:20 (6b321547292e10551fc14257), my38 20:25 (6b321547c62895d0de56235b).
- TikTok Tue: my42 10:15, my41 11:50 scheduled; drafts my43 14:05 (6b321548c62895d0de56235e), my40 16:05 (6b3215491ba997d516316cc9), my39 18:15 (6b3215491ba997d516316ce6), my38 20:30 (6b32154a566862e1b5b21f04).
- YouTube: Zapier gives about 4 uploads per 24 h (429 after that). Upload order from now: my39, clip-1 (video-05), my38, my42, then the rest.

## 28 Dec 2026, 20:00: YouTube through Zapier
- Confirmed: 4 uploads per 24 h. Up now: my39 t5vG5lJNIMY Mon 21:00, clip-1 SLtp3zG6Caw Tue 08:30, my42 3fEYabuTHgw Tue 12:30, my38 qrgRQBhhQYA Tue 19:30.
- Not on YouTube yet, best first: my40, my43, my33, my41, my34, my36, clip-2, clip-3, clip-4, clip-5. Next try Tue 29 Dec 20:05.

## 28 Dec 2026, 22:33: Metricool added for YouTube (brand 9359613, free: 10 YouTube a day, 20 posts a month)
- Its TikTok is safin2323, NOT this channel: only ever use provider "youtube" there. YouTube is UCNa6n3RLzQCK7zMvT4T8TlQ (right).
- Scheduled there (do NOT upload again by Zapier): clip-2 Mon 23:40, my40 Tue 10:15, my43 14:00, my41 15:45, my33 17:30, my34 21:15, clip-3 23:50, my36 Wed 10:30, clip-4 Thu 00:05, clip-5 Thu 08:30. 10 of 20 used.
- Zapier's four places a day from Tue 20:00 are free for Wednesday's new videos.

## 29 Dec 2026, 14:10: Metricool's shared YouTube quota
- my40 (10:15) and my43 (14:00) failed: "Quota exceeded ... Video Uploads per day" for Metricool's own Google project (shared by all its customers), not our channel. Google resets it at midnight Pacific = 16:00 MYT. So schedule Metricool YouTube posts only from about 16:15 MYT to midnight.
- New times: Tue my40 16:15, my41 17:20, my33 18:25, my43 20:25, my34 21:15, clip-3 23:50; Wed my36 16:15, clip-5 21:30; Thu clip-4 00:05.

## 29 Dec 2026, 16:25: Wednesday's six Malay videos (my44-my49, hari9.py, scripts_j.py)
- my44 wife in the bathroom (line art), my45 asleep at the TV (white, new sleeping face "tidur"), my46 saved RM210 (chat), my47 he only hears snacks (spheres), my48 mum pretends to forget (cards), my49 like-a-video job scam (neon). Files in the chat: M19-M24.
- Metricool works again after 16:00 MYT: my40 went public Tue 16:15 (qi-EIOIVMcE). YouTube Wed through Metricool: my36 16:15, my47 17:45, my44 19:00, my45 20:15, clip-5 21:30.
- YouTube still to upload through Zapier Tue from about 20:00 (4 places): the long English video, my46 (Wed 10:00), my49 (Wed 12:30), my48 (Wed 15:00). my40, my41, my33, my43, my34 are in Metricool: do not upload again.
- Facebook Wed: my46 09:45 scheduled; DRAFTS my49 12:30 (6b336c2e2e0f5d2fa066fe93), my48 15:30 (6b336c2e2e0f5d2fa066fe96), my47 18:15 (6b336c2f7ea0379e22291aa4), my44 19:30 (6b336c2f7ea0379e22291aa5), my45 20:30 (6b336c2f2e0f5d2fa066ff50).
- TikTok Wed: my46 07:50, s11 12:00, s20 14:30 scheduled; DRAFTS my49 13:15 (6b336c30540cfa94439116f9), my48 16:00 (6b336c317cf40506c8890725), s07 17:30 (6b334d1e13c76ae06221f237), my47 18:30 (6b336c317cf40506c88908a8), my44 19:30 (6b336c32540cfa944391185f), my45 20:30 (6b336c3228d8733306f53dc5), suitcase 21:30 (6b2d015419ced2050aaf3c74).

## 29 Dec 2026, 23:00
- Buffer refused YouTube from now on: "Automatic publishing to YouTube is not available on the Free plan right now". "10 Kisah" did not go out at 22:45. The three YouTube posts in Buffer are drafts now: do NOT publish them, they are in Metricool: 10 Kisah Wed 30 Dec 22:45 (with thumbnail), He Heard a Suitcase Fri 1 Jan 17:00, Nice to Everyone Sat 2 Jan 17:00.
- YouTube routes left: Metricool (16:15 to midnight, 20 posts a month) and Zapier (4 per 24 h).
- Zapier 29 Dec, all 4 used at 19:43: long video BJ2AejA8nVo Wed 08:30, my46 P4B1RjGCnvs 10:00, my49 Tm9RPyCf_V4 12:30, my48 XFSmTFqpz1E 15:00.
- Buffer Facebook/TikTok still drafts: my45 TikTok Wed 20:30, suitcase TikTok 21:30, and the clips of video-06.
