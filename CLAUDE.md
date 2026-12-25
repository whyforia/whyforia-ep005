# CLAUDE.md — Whyforia ep. 005 (Why Gen Z isn't having sex)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Subiect (ales de proprietar, 11–12 dec 2026) | „sex recession” la Gen Z; seria „Gen Z, Explained” |
| Research de subiect | `research/ep005-topic.md` (cerere, sugestii, prima pagină, viteza: citirea 2 pe 12 dec, tema vie) |
| Titlu (final, proprietarul, 13 dec 2026, 00:16) | **Why Gen Z Isn't Having Sex (It's Not What You Blame)** (fără „porn” în titlu; mitul pornografiei rămâne în video) |
| Thumbnail (ales de proprietar, 13 dec 2026, 00:09) | **E „REPLACED BY AI.”** — Maya cu fața mare, Dan mic în spate, zâmbind la telefon (`thumbnails/make_ep005_ai.py`); varianta pentru A/B: D „1 IN 3.” (recomandare) |
| Fapte | `research/ep005-facts.md` (trecerea 2: 13 dec) |
| Script | `episodes/005-gen-z-sex.md` (v3: draft → fapte → retenție + regulile canalului; 103 replici, ~1.435 de cuvinte) ← `sound/ep005/ep005_lines.json` |
| Voce + mix | `voice-tests:lines/ep005-v2` (v1 + 10 replici refăcute) + lanț de studio `sound/voice_chain.py`; mix 8:32,4, −14,1 LUFS, LRA 2,2, `renders:audio/ep005_audio.m4a` |
| Grafică | `graphics/motion/scenes_ep005.py` (180 de desene, toate ≤ 4,9 s, 0 reframe-uri), `ep005.py`; plan vizual `plans/ep005-visual.md` |
| Randări | 1080p: Release `ep005-render-3`; **4K: `ep005-render-4`** (după corecturile din 13 dec; `render-1`/`render-2` sunt vechi) |
| Pachet YouTube | `episodes/publish/005-youtube.md`, subtitrări EN + 14 limbi (`captions005/`), titluri/descrieri traduse (`005-translations-built.json`), thumbnail-uri `thumbnails/final/` (E + D pentru A/B) |
| Reguli speciale | **doar date și personaje adulte (18+)**; nimic sugestiv în imagine/thumbnail; ton educativ; fără sfaturi intime; reclame probabil limitate |
| Personaje | Dan și Maya (personajele fixe ale seriei) |
| Atenție | ep. 004 e gata dar neurcat: se publică înaintea acestuia |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-13 | Repo pornit (era gol); research de subiect copiat; fișa de fapte, prima trecere (S1–S6): teza „nu e pornografia” e susținută de GSS (Ueda 2020) |
| 2026-12-13 | 3 schițe de thumbnail (`thumbnails/make_ep005_sketch.py`): A „STILL AT HOME.” (S3), B „TOO BROKE TO DATE.” (S3), C „SHE'S AN APP.” (S4). Trimise proprietarului împreună cu titlul, spre alegere |
| 2026-12-13 | Proprietarul (00:05): thumbnail-ul trebuie să meargă pe unghiul AI (S4, 1 din 3 Gen Z single). Variante noi `make_ep005_ai.py`: D „1 IN 3.”, E „REPLACED BY AI.” (Maya), F „ZERO REJECTION.” + C „SHE'S AN APP.” |
| 2026-12-13 | Titlul final ales (00:16). Fișa de fapte, trecerea 2 (S3 detaliat: 60% teama de respingere, 64% vs 27% locuit cu părinții). Script v3 scris (Dan și Maya, 24 de ani, prieteni din școală; prima imagine = thumbnail-ul E; mitul → bani → camera din copilărie → frica → AI ca rival → partea cinstită → vineri, din nou). Workflow-urile și uneltele de voce copiate din ep. 004; pornite LanguageTool și vocea (CPU) |
| 2026-12-13 | Lucrat peste noapte (proprietarul, 00:28: „lucrezi la el până îl termini”): LanguageTool (5 corecturi), voce + QA pe două modele (10 replici refăcute: a0 „nine o'clock”, a3 „It isn't a person. It's an app.”, g1 „Twenty past nine”, b4, e9 + cele 5 de la LanguageTool), mix 8:30, 180 de desene, audit (0 erori; a0 rămâne la scara thumbnail-ului E: Maya mare în față, Dan mic în spate, intenționat; restul semnalărilor = fotografii în cadru), randare 1080p verificată, 4K, pachet complet. **Neurcat: ep. 004 se publică primul** |
| 2026-12-13 | **Corecturi după previzualizare (proprietarul, 15:45):** Dan întins în pat cu telefonul (0:07, și 2:54, 5:27, 7:26), așezat corect pe pat/scaun/canapea/scaun de bar peste tot (`sit_on_bed`, `seat_chair`, `sofa_for`, `stool`), mâinile pe tastatură la laptop (0:41, 2:17; `at_laptop`), cifrele mari crem cu contur gros (31%, 43%, 64%, 27%, ~1/2, 1 IN 5, 4 IN 10…), DAN · 24 pe etichetă proprie, părinții desenați bătrâni (păr alb, ochelari, riduri) + etichete MUM/DAD și TV la „Friday night”, Dan în autobuz (vizibil prin geam), scara, sala de curs, masa de la SINGLES, panoul REJECTION, portofelul, profilul, semnele de pe drum. Audit nou: FLOAT + HANDS, 0 semnalări. Vocea: lanț de studio pe fiecare replică (`sound/voice_chain.py`); diferența de volum între replici 11,7 → 1,5 LU, LRA 2,2 LU, −14,1 LUFS. Randare 1080p nouă pornită |
| 2026-12-15 | **Upload pe YouTube (00:12–00:35):** video `Bzv0dW8XjxE` (4K `ep005-render-4`), **unlisted**. Completat: titlu, descriere (capitole noi + surse), 15 tag-uri, playlist „Gen Z, Explained”, nu e pentru copii, fără promovare plătită, AI use = Yes, locuri/concepte automate oprite, Education + English (UK), **test A/B thumbnail E vs D**, ecran de final (abonare + „Best for viewer”, 8:12–8:32), subtitrare EN + **14 limbi** (titlu + descriere + subtitrare, toate „Published”). Publicarea publică: vineri/sâmbătă, la 3–4 zile după ep. 004 |
| 2026-12-15 | **+6 limbi (proprietarul, 00:24: „adaugă mai multe limbi, perfecte”):** nl, uk, zh-Hans, ar, th, fil — subtitrări (`captions005/<lang>.txt` → `.srt`, `build_captions_ep005.py`: 0 erori; doar avertismente de viteză de citire), titlu + descriere + capitole (`005-translations*.json`). Puse în Studio, toate „Published”: **20 de limbi** pe `Bzv0dW8XjxE` |
| 2026-12-15 | **Thumbnail-uri v2 după research** (`whyforia-core/research/thumbnail-research-2026-12-15.md`): fundal luminos, acuzația între ghilimele, față mare cu emoție, obiect-metaforă. **Test A/B nou cu 3 variante (00:45): E (vechi) + S1 „“SHE'S NOT REAL.”” + S2 „REPLACED BY AI.”** (`thumbnails/make_v2_research.py`, `thumbnails/v2/`). Pornește când videoul devine public |
| 2026-12-16 | **Thumbnail nou după research (proprietarul, 19:19): „SEX RECESSION”** — Dan mare, trist, cu telefonul, grafic roșu care se prăbușește spre o inimă ruptă (`thumbnails/make_v3_research.py`, `thumbnails/v3/ep005_thumb_V1_sex_recession.png`). Research: câștigătorii pe subiect scriu subiectul mare (Front Page 388k, Shokan 175k, Cole Hastings 96k în 3 săpt.). Testul A/B vechi (E/S1/S2) șters; thumbnail-ul pus și salvat pe `Bzv0dW8XjxE` (verificat după reîncărcare) |
| 2026-12-18 | **Thumbnail nou pus (proprietarul, 13:30): „LOVE CRASHED.”** — Dan în stilul cu fețe detaliate (people08), ecran de bursă „LOVE” cu lumânări care se prăbușesc (`thumbnails/make_v4_faces.py` → `v5/ep005_thumb_v5_E_love_crashed`), mărit pentru telefon; fără test A/B. Motiv: la 1 h după publicare, 34 de afișări, 0% CTR; omulețul simplu arăta a desen pentru copii lângă câștigătorii de pe „gen z sex recession” (fețe reale, grafic care cade). Verificat după reîncărcare |
| 2026-12-25 | **Titlu și thumbnail noi (proprietarul, 17:21), după 0,2% CTR la 1,7k afișări (21 de vizualizări):** „FRIDAY NIGHT | An Animated Short Film” + thumbnail noapte: Dan singur în camera din copilărie, fața luminată de telefon, fără text (`thumbnails/make_ep005_v6_friday_night.py` → `v6/ep005_thumb_v6_friday_night.jpg`). „Friday night” e în replicile a0, e1, g1. Salvate pe `Bzv0dW8XjxE`, verificat după reîncărcare |
