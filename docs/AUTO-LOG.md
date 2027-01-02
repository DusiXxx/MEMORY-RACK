# Rack Memory – log automatické práce

Nové záznamy nahoru. Databáze přístrojů a jejich stav: `Data/hardware_db.json`.

## 2027-01-02 19:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Empirical Labs FATSO EL7x (`empiricallabs.fatso`, 19" 1U, 17 ovladačů): na kanál Input („drive“, 0–10½), Output (kalibrovaný, +4 → 7,5), Warmth 8 kroků 0–7, kompresory jako 4 LED Buss / Eleven / Track / Spank (Spank kombinovatelný, celkem 7 typů), Bypass (hardwarové relé, multiplex s TRANNY); společně Stereo Link (obě COMP naráz, oranžová LED). Zdroj: FATSO EL7x Users Manual, s. 4, 6, 8–16, kopie u prodejce c3.zzounds.com/media/fatso_el7x_manual-15f4450f48d9c6b01e45a10ae1795ab3.pdf.
- **openQuestions:** rozmístění; stavy tlačítka TRANNY manuál nevypisuje (neukládá se); jestli jde kompresor úplně vypnout; 10½ uvedeno pro knoby obecně; starší link přes WARMTH; 1U odvozeno z „single height“.
- Zkoušeno a nebráno: Golden Age COMP-54 (manuál vintageking bez hodnot Threshold/Ratio/Attack/Release/HPF).
- Builder `Tools/build_gear_2027_01_02k.py` (nová třída Panel1U), nápovědy ke všem 17 ovladačům, Data/hardware_db.json, testy v Tests.cpp (profilů 101 → 102, Warmth 0–7, žádný TRANNY, hledání „fatso“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Empirical Labs Fatso“ 0 nových.
- Celý běh testů: 49165 kontrol OK, 0 selhalo (předchozí záznam 48821; zahrnuje i nové kontroly); nápověda 1757/1757 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: ELOP 1994–2000 (STEREO ADJUST); Golden Age COMP-54 jen s manuálem s hodnotami (MkIII?); ladění čtení, až bude Mac připojený.

## 2027-01-02 17:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley Stereo ELOP – starší verze bez „+“ (`manley.elop`, 19" 2U, 11 ovladačů), kusy 9/2000–2016 (MELOPB566 a výš) se sidechain filtrem: na kanál Gain (unity ~1 h, max. +15 dB), In/Bypass (elektronka zůstává v cestě), Reduction (threshold, max. 22 dB GR), Sidechain Filter Flat / 100 Hz / 200 Hz, Meter Select Reduction/Output; společně Stereo Link / Normal. Attack 10 ms a release 2,5 s pevné, bez Compress/Limit. Zdroj: THE ELOP OWNERS MANUAL (obálka 3.31.11cd), s. 4, 6–8, 13–14, kopie barryrudolph.com/recall/manuals/manley_melopb.pdf + oficiální manley.com/legacy/melopb.
- **openQuestions:** rozmístění; rozdělení na kanál × společné (text neuvádí, podle šablony 2 sady); verze do MELOPB564 mají STEREO ADJUST místo filtru (bez profilu); názvy poloh filtru manuál × web.
- Zkoušeno a nebráno: SSL 500 G Comp (oficiální User Guide V2.0 má hodnoty jen v obrázku panelu, PDF z shellu blokované 403, kopie manualmachine bez hodnot), Dangerous BAX EQ (v4 manuál uvádí polohy jen „na panelu“, v6 a výkres panelu nešly načíst).
- Builder `Tools/build_gear_2027_01_02j.py`, nápovědy ke všem 11 ovladačům, Data/hardware_db.json, testy v Tests.cpp (profilů 100 → 101, polohy filtru, chybí Compress/Limit a Attack, hledání „stereo elop“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley ELOP“ 0 nových.
- Celý běh testů: 48821 kontrol OK, 0 selhalo (předchozí záznam 48663; zahrnuje i nové kontroly); nápověda 1740/1740 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: ELOP 1994–2000 (STEREO ADJUST) podle manley_elop_1994-1997.pdf; SSL 500 G Comp až s čitelným panelem/recall sheetem; ladění čtení, až bude Mac připojený.

## 2027-01-02 15:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley SLAM! – Mastering verze (`manley.slam.mastering`, 19" 2U, 24 ovladačů): na kanál Input, Opto (práh), Opto Ratio 10:1 / 5:1 / 3:1 / 2:1 / AUTO HF, SC Hz, FET (práh), FET Mode (5 režimů – NORM, LP LIM, 50 %, CLIP + pátý nepojmenovaný; ukládá se číslo 1–5), Attack, Release, Output; společně Bypass (hard-wire, stereo), Limiter Bypass (elektronky zůstávají), Stereo Link, LED, VU, VU Attenuate. Bez mic pre a DI. Zdroj: **oficiální** Owner's Manual rev4/21/11 – 7/29/22, manley.com/s/MSLAM_manual-2012-v2.pdf, dodatek s. 25–27 (+ standardní panel s. 7–10, 12).
- **openQuestions:** rozmístění; dodatek neuvádí počty poloh krokových přepínačů (Input/Opto/FET/Output/Release uloženy jako natočení); pořadí FET Mode a Ratio; Attack/Release/SC/Link/LED/VU převzaty ze standardu.
- Builder `Tools/build_gear_2027_01_02i.py`, nápovědy ke všem 24 ovladačům (tipy z dodatku: +18 proti overům, nižší ratio → snížit práh, LP LIM jen na extrémní hlasitost, 50 % na tiché pasáže, raději 2–3 kompresory po pár dB, Output není make-up), Data/hardware_db.json, testy v Tests.cpp (profilů 99 → 100, ratio, režimy, bypassy, hledání „slam“ teď 2).
- Dávka menší (1 přístroj) – sobota, šetřím limit na neděli.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley SLAM“ 0 nových.
- Celý běh testů: 48663 kontrol OK, 0 selhalo (předchozí záznam 48017; zahrnuje i nové kontroly); nápověda 1729/1729 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: starý ELOP; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 13:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley Stereo Variable Mu – Mastering verze (`manley.varimu.mastering`, 19" 2U, 16 ovladačů): na kanál IN/BYPASS (hard-wire), COMP 1,5:1 / LIMIT 4:1, Recovery 0,2 / 0,4 / 0,6 / 4 / 8 s, Threshold 24 kroků (LIMIT po 0,5 dB, COMP ~0,25 dB; ukládá se číslo kroku), Output Attenuate po 0,5 dB −11,5 až 0 dB, Attack 11 kroků 90–15 ms, Input 5 poloh po 2 dB; společně LINK (SEP/LINK) a HP SC. Zdroj: **oficiální** Owner's Manual rev Oct 2023, manley.com/s/MSLCHP_manual_2023-v1.pdf, s. 6, 9–11, 14.
- **openQuestions:** rozmístění, Input s. 11 (5 poloh) × s. 14 (−8…+8 dB), počet kroků Output jen dopočten, směr Threshold, Bypass/Comp-Limit na kanál, pořadí Recovery.
- Builder `Tools/build_gear_2027_01_02h.py`, nápovědy ke všem 16 ovladačům (tipy z manuálu: začít v BYPASS/SEP/COMPRESS, vstupem 3–6 dB stažení, pomalejší Recovery je méně slyšet, LINK drží střed), Data/hardware_db.json, testy v Tests.cpp (profilů 98 → 99, polohy Attack/Output/Input, psaní hodnot, hledání „variable mu“).
- Dávka menší (1 přístroj) – sobota, šetřím limit na neděli. Vintageking kopie manuálu bez schválení nešla načíst → použit oficiální manuál z manley.com.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley Variable Mu“ 0 nových.
- Celý běh testů: 48017 kontrol OK, 0 selhalo (předchozí záznam 47703; zahrnuje i nové kontroly); nápověda 1705/1705 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SLAM! Mastering, starý ELOP; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 11:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley NU MU (`manley.numu`, stereo elektronkový limiter/kompresor, 19" 2U, 17 ovladačů): na kanál Input Level +3 / 0 / −3 dB, Threshold MIN–MAX, Attack SLOW / MID / FAST (0,13 / 0,07 / 0,013 s při 63 %), Recovery 5 poloh 0,1 / 0,16 / 0,32 / 0,64 / 1,7 s, Output −40 až +10 dB (unity ~11 h), Compress (~3:1) / Limit (~10:1); společně In/Bypass (hardwire), HIP, Meter Select GR/Output, Link (levý kanál řídí), HP SC 100 Hz. Zdroj: Owner's Manual © 2016 Rev. 1.3 2017, s. 3–7, 11–15, kopie u prodejce vintageking.com/cdn/shop/files/manley-nu-mu-manual.pdf; 2U z manley.com/pro/mnumu.
- **openQuestions:** rozmístění (manuál má jen číslované odkazy), Compress/Limit na kanál odvozeno, Bypass/HIP společné nebo na kanál, směr Attack a pořadí Recovery, rozpor 90 % × 30 % u druhé řady časů, Output min −40 dB × −∞.
- Builder `Tools/build_gear_2027_01_02g.py`, nápovědy ke všem 17 ovladačům (tipy z manuálu: Threshold u MIN + Attack FAST + 2–4 dB vstupem, střední Attack/Recovery na mix, 2–6 dB GR, porovnávat s Bypass), Data/hardware_db.json, testy v Tests.cpp (profilů 97 → 98, polohy, rozsahy, hledání „nu mu“).
- Dávka menší (1 přístroj) – sobota, šetřím limit na neděli.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley Nu Mu“ 0 nových.
- Celý běh testů: 47703 kontrol OK, 0 selhalo (předchozí záznam 47362; zahrnuje i nové kontroly); nápověda 1689/1689 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SLAM! Mastering, starý ELOP, Variable Mu Mastering; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 09:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley VOXBOX (`manley.voxbox`, kanálový pás 19" 3U, 21 ovladačů): Phantom 48V, Phase 0 / Line / 180, Low Filter (Flat / 80 / 120 Hz), Input (atenuátor, výchozí naplno), Gain 40–60 dB; opto kompresor – In, Threshold (~3:1), Attack Fast/Medium/Slow, Release Fast / Med Fast / Med / Med Slow / Slow, Link; pasivní EQ – In, EQ Input Line In / Pre O/P / Insert, Low Peak 20 Hz–1 kHz (11 poloh) + 0–14 dB, Mid Dip 200 Hz–7 kHz + 0 až −12 dB, High Peak 1k5–20 kHz + 0–10 dB; De-Ess In, Select (3 kHz … LIMIT), Threshold. Zdroj: Owner's Manual rev Aug 2021, s. 4, 6–8, 12–13, kopie u prodejce api.meleven.de/…/MVBXmanualen.PDF; kontrola rev 2011 (barryrudolph.com) a rev 2015 (manualmachine.com).
- **Nový přístroj (jen ruční zadání):** Manley Massive Passive Mastering (`manley.massivepassive.mastering`, 48 ovladačů): HP Off/12/16/23/30/39 Hz, LP Off/52K/40K/27K/20K/15K, Gain pásem s aretacemi max. 11 dB, Gain Trim 11 poloh po 0,5 dB −2,5 až +2,5 dB, ostatní jako standard. Zdroj: Owner's Manual rev Nov 2020, s. 9, 30, 32 (kmraudio.com/cdn/shop/files/Manley_Massive_Passive_Manual_2020.pdf).
- **openQuestions:** VOXBOX – polohy kmitočtových přepínačů, De-Ess Select a Gain ověřený text nevypisuje (uloženo jako natočení), Attack počet poloh, Low Peak 14 vs. 10 dB podle revize, 3U jen ze specifikací, Meter Select vynechán; Mastering – kmitočty pásem převzaty ze standardu (šablona s. 32), počet kroků Gain, rozpor strmosti filtrů.
- Buildery `Tools/build_gear_2027_01_02e.py` a `…02f.py`, nápovědy ke všem 69 ovladačům, Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 95 → 97, polohy, rozsahy, hledání „voxbox“ a „massive“ (teď 2), filtr předzesilovačů 20 → 21).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley Voxbox“ 0 nových.
- Celý běh testů: 47362 kontrol OK, 0 selhalo (předchozí záznam 44425; zahrnuje i nové kontroly); nápověda 1672/1672 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SLAM! Mastering, starý ELOP; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 07:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley SLAM! (`manley.slam`, stereo elektronkový Opto + FET limiter s mic předzesilovačem, 19" 2U, 22 ovladačů): na kanál Source (Line / DI / Mic / Mic ø / Mic 100 Hz), Input (Mic/DI ~60 dB, Line −20 až +20, 12 h), Opto (ELOP) práh (+26 = vypnuto, 9 h ≈ 4 dB), SC Hz Flat/100/200, FET práh, Attack VF 0,1 / F 1 / M 10 ms, Release 11 poloh 2 s–10 ms + CLIP, Output −20 až +20 dB, Limit (modré tlačítko, ne tvrdý bypass); společně Stereo Link / Dual Mono / Both & Ext, LED GR/Peak, VU I/P / O/P / GR, VU Attenuate 0 / −3 / −6 dB. Zdroj: oficiální Owner's Manual rev4/21/11 – 7/29/22, manley.com/s/MSLAM_manual-2012-v2.pdf, s. 4, 8–10, 12, 15–20, 24.
- **openQuestions:** rozmístění, zdvojení po kanálech („L&R“), mezipolohy a směr Release (uloženo jako natočení), typ Source a SC Hz, VU přepínače společné/na kanál, Mastering verze zatím ne.
- Builder `Tools/build_gear_2027_01_02d.py`, nápovědy ke všem 22 ovladačům (tipy z manuálu: 2–6 dB na mix, Opto na zpěv s SC 100/200, Release pod 100 ms zkresluje basy, CLIP na kytaru/synth, Both & Ext na mastering, VU −3 dB na mastering), Data/hardware_db.json, testy v Tests.cpp (profilů 94 → 95, polohy, rozsahy, hledání „slam“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley SLAM“ 0 nových.
- Celý běh testů: 44425 kontrol OK, 0 selhalo (předchozí záznam 43878; zahrnuje i nové kontroly); nápověda 1603/1603 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Manley Voxbox, Massive Passive Mastering, SLAM! Mastering; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 05:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley Stereo ELOP+ (`manley.elopplus`, stereo elektronkový opto limiter/kompresor, 19" 2U, 13 ovladačů): na kanál Gain (jednotkový zisk ~1 h, max. +13 dB), Reduction (threshold), HP SC 80 Hz, In/Bypass (elektronky zůstávají v cestě), Compress (~3:1, náběh 75 ms) / Limit (~10:1, 15 ms), doběh pevně 200 ms, Meter Select GR/Output; Link. Zdroj: oficiální Owner's Manual (© 2015, Rev. 1.5 ZF 2017) manley.eu.com/s/ELOP-MANUAL-REV-15_WEB.pdf, s. 3–4, 6–8, 12; manley.com/pro/melpp.
- **Nový přístroj (jen ruční zadání):** Manley CORE (`manley.core`, kanálový pás, 19" 2U, 19 ovladačů): Input Level (atenuátor), Mic/Line, 120Hz HPF, Hi/Low Gain (+10 dB), 48V, Phase; ELOP kompresor Compression (max. 16 dB GR), Attack 60–30–5 ms, Release 1,5 s–1 s–100 ms, In/Bypass; EQ Low ±12 dB (90 Hz), Mid ±10 dB + rozsah 100 Hz–1 kHz / 1–10 kHz + Frequency, Hi ±12 dB (12 kHz); FET limiter Limiting (+20 až +3,5 dBu), Release 300–150–2,3 ms; Output Gain −6 až +4 dB; Meter O/P 1 / GR / O/P 2. Zdroj: Owner's Manual (© 2014, Rev. 4.7 ZF 2018), s. 4–6, 14, kopie u prodejce adorama.com/col/productManuals/MLMCORE.pdf.
- **openQuestions:** ELOP+ – Meter Select (manuál × web opačně), rozsah přepínačů na kanál, starý ELOP bez Compress/Limit; CORE – typy přepínačů, která poloha Mic/Line svítí, stupnice Frequency, DI rozpor; u obou rozmístění.
- Builder `Tools/build_gear_2027_01_02c.py`, nápovědy ke všem 32 ovladačům (tipy z manuálu: Attack/Release ve 12 h a 1–3 dB GR, Gain na Low, rychlý release limiteru zkresluje, Link s de-esserem), Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 92 → 94, polohy, rozsahy, hledání „elop+“, filtr předzesilovačů 19 → 20).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley ELOP“ 0 nových.
- Celý běh testů: 43878 kontrol OK, 0 selhalo (předchozí záznam 43256; zahrnuje i nové kontroly); nápověda 1581/1581 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Manley Massive Passive Mastering, starý ELOP, Manley Voxbox / SLAM!; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 03:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Manley Massive Passive (`manley.massivepassive`, stereo elektronkový pasivní EQ, standardní verze, 19" 3U, 2 × 24 = 48 ovladačů): na kanál High Pass Off/22/39/68/120/220 Hz; 4 pásma (Low 22 Hz–1 kHz, Low Mid 82 Hz–3,9 kHz, High Mid 220 Hz–10 kHz, High 560 Hz–27 kHz, vždy 11 poloh) s Boost/Out/Cut, Shelf/Bell, Gain (Flat–20 dB), Bandwidth (Wide–Narrow), Frequency; Low Pass Off/18/12/9/7,5/6 kHz; Gain Trim −6 až +4 dB; EQ In. Zdroj: Owner's Manual rev Nov 2020 (© 2020 Manley Laboratories), přední panel s. 5–6, tipy s. 8, kopie u prodejce kmraudio.com/cdn/shop/files/Manley_Massive_Passive_Manual_2020.pdf; kmitočty pásem a 3U z oficiální stránky manley.com/pro/msmp.
- **openQuestions:** rozmístění, Mastering verze (jiné filtry, krokové Gain ±11 dB, trim ±2,5 dB) zatím ne, rozpor v manuálu, která pásma mají šelf, Gain Trim možná trimr šroubovákem (FAQ), čísla stupnic.
- Builder `Tools/build_gear_2027_01_02b.py` (nová třída Panel3U), nápovědy ke všem 48 ovladačům (tipy z manuálu: spíš ubírat než přidávat, Bandwidth šelfu začít mezi 11. a 1. hodinou, několik pásem přidat a několik ubrat, nevěřit číslům na knobu), Data/hardware_db.json, testy v Tests.cpp (profilů 91 → 92, polohy kmitočtů a filtrů, rozsah trimu, hledání „massive“).
- Drawmer 1962 vynechán: digitální, parametry v menu – do profilu s polohami knobů se nehodí.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Manley Massive Passive“ 0 nových.
- Celý běh testů: 43256 kontrol OK, 0 selhalo (předchozí záznam 40819; zahrnuje i nové kontroly); nápověda 1549/1549 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Manley Vari-Mu už je → Manley ELOP+ / Core, Massive Passive Mastering; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-02 01:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1960 (`drawmer.1960`, dvoukanálový elektronkový kompresor s mic předzesilovačem a Aux nástrojovým vstupem, 19" 2U, 27 ovladačů): na kanál Source (Line/Mic/Mic +48V/Aux), Mic Gain plynule 0–60 dB, High-Pass Off/50/100 Hz, Threshold −24 dB až ∞ (bez Ratio, měkké koleno), Attack Fast/Medium/Slow, Release 400 ms / 1 s / 2 s / 4 s / auto 400 ms–2 s / auto 200 ms–20 s, Output ±20 dB, VU/GR, Norm/Bypass (elektronka zůstává v cestě), S/C Listen; Aux Bass (+15 dB/40 Hz), Treble (+18 dB/16 kHz), Gain (30/40 dB), Low/High, Flat/EQ, Norm/Bright; Stereo Link. Zdroj: 1960 Operators' Manual (© 1993), s. 5–9, kopie u prodejce r2.gear4music.com/media/18/182814/download_182814.pdf.
- **openQuestions:** pořadí poloh Source a High-Pass, Aux jednou/na kanál, stupnice Aux, časy Attack v ms, typy ovladačů, rozmístění.
- Builder `Tools/build_gear_2027_01_02a.py`, nápovědy ke všem 27 ovladačům (tipy z manuálu: Attack Medium + Release 6 jako start, měřidlo na GR, Aux s Bright a ~5 dB redukce, Mic do horního a Aux do dolního kanálu), Data/hardware_db.json, testy v Tests.cpp (profilů 90 → 91, polohy Attack/Release, rozsahy, hledání „1960“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1960“ 0 nových.
- Celý běh testů: 40819 kontrol OK, 0 selhalo (předchozí záznam 40011; zahrnuje i nové kontroly); nápověda 1501/1501 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer DS404 (manuál se zatím nenašel), 1962; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-01 23:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1961 Vacuum Tube Equaliser (`drawmer.1961`, dvoukanálový elektronkový EQ, 19" 2U, 2 × 22 = 44 ovladačů): na kanál Input −20 až +20 dB; High-Pass 15–500 Hz + In; Bass / Low-Mid / High-Mid / Treble – Hz přepínač 6 poloh (20–200 Hz, 100 Hz–1 kHz, 500 Hz–5 kHz, 2,5–25 kHz), Octave 0,3–3 okt., Cut/Boost ±18 dB, In; Low-Pass 2,5–56 kHz + In; EQ Out. Zdroj: Operators Manual (© 1995), s. 5–7 (pořadí zleva doprava), tipy s. 7–9, kopie u prodejce r2.gear4music.com/media/18/182858/download_182858.pdf.
- **openQuestions:** přesné rozmístění, Input/EQ Out na kanál (manuál popisuje ovladače jednou pro oba identické kanály), typ Input, směr stupnic.
- Builder `Tools/build_gear_2027_01_01n.py`, nápovědy ke všem 44 ovladačům (tipy z manuálu: Input do rozsvícení LED Soft, hledání problému max. zdvihem, nejužší Octave na brum 50/100 Hz, Low-Pass proti šumu), Data/hardware_db.json, testy v Tests.cpp (profilů 89 → 90, polohy Hz, rozsahy, hledání „1961“).
- **Shadow Hills Mastering Compressor zatím NE:** dohledán jen manuál pluginu (media.uaudio.com), bez úplného seznamu poloh Ratio/Attack/Recover a bez hardwarového manuálu → nic nevymýšleno. Drawmer DS404: stránka výrobce bez rozsahů, odkaz na PDF se nepodařilo získat.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1961“ 0 nových.
- Celý běh testů: 40011 kontrol OK, 0 selhalo (předchozí záznam 37958; zahrnuje i nové kontroly); nápověda 1474/1474 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer DS404 (manuál PDF), 1960/1962; Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2027-01-01 21:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1971 (`drawmer.1971`, dvoukanálový 4pásmový parametrický EQ, 19" 2U, 2 × 27 = 54 ovladačů): na kanál Input ±15 dB; Low Cut 10–240 Hz + In; Low 35–700 Hz, Slope 6/9/12 dB/Peak, ±12 dB, Crush, In; Low-Mid 60 Hz–2,1 kHz a High-Mid 450 Hz–13,7 kHz, BW 0,33–3,3 okt., ±12 dB, Crush, In; High 1,2–20 kHz, Slope 6/12 dB, ±12 dB, Crush, In; High Cut 4–31 kHz + In; Output ±15 dB; Bypass. Zdroj: Operator's Manual (© 2024, „1971 ver 01 B 25/3/24“), Control Description s. 8–10 + Tips, kopie u prodejce api.meleven.de/out/sea/6d.f0.87.1971manualen.PDF.
- **Nový přístroj (jen ruční zadání):** Drawmer 1977 Channel Strip (`drawmer.1977`, jednokanálový, 19" 2U, 32 ovladačů): Select (+48V / 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument), Gain 12 poloh 0–66 dB, Phase, HPF 16–130 Hz + In, EQ>Comp/Comp>EQ; EQ Low 40–725 Hz + Slope, Mid 140 Hz–13 kHz + BW 0,25–2,75 okt., High 530 Hz–20 kHz + Slope, vše ±12 dB, E.Q. In; Threshold −40 až +20 dB, Ratio 1:1–10:1, Attack 0,2–100 ms, Release 0,05–2 s, Big, Air, PGM, Comp In; Saturate 0–10 + Type 1/2; Make Up Gain −10 až +20 dB, Mix, Fade Off–+12 dB, Preamp Direct, +10dB Pad. Zdroj: Operator's Manual (© 2023, „1977 ver 01 A 23/05/23“), s. 6–9, kopie u distributora www.soundhouse.co.jp/download/drawmer/1977operatorsmanual.pdf.
- **openQuestions:** 1971 – zdvojení po kanálech odvozené, rozpor rozsahů Low/High Cut (úvod × Control Description), rozmístění; 1977 – popisky přepínačů Saturate Type, význam Fade, Gain v režimu Line/Instrument, rozmístění.
- Builder `Tools/build_gear_2027_01_01m.py`, nápovědy ke všem 86 ovladačům (tipy z manuálu 1971: brum 50/100 Hz nejužší šířkou, kopák Peak ~80 Hz, zpěv Low Cut 100 Hz / High Cut 10 kHz), Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 87 → 89, rozsahy, polohy, hledání „1971“, „1977“, filtr předzesilovačů 18 → 19).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1971“ 0 nových.
- Celý běh testů: 37958 kontrol OK, 0 selhalo (předchozí záznam 33790; zahrnuje i nové kontroly); nápověda 1430/1430 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer DS404 / 1961 / 1972, Shadow Hills (zatím chybí); ladění čtení, až bude Mac připojený.

## 2027-01-01 19:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1969 (`drawmer.1969`, dvoukanálový elektronkový kompresor s mic a Aux předzesilovačem, 19" 2U, 30 ovladačů): na kanál Source (Line/Mic/Mic +48V/Aux), Mic Gain 0–66 dB po 6 dB, Phase, High Pass Off/50/100 Hz, Threshold −20 dB až ∞ (bez Ratio, měkké koleno), Attack 6 poloh 2–50 ms, Release 6 poloh (100 ms…1–10 s auto), Output ±20 dB, VU/GR, Norm/Bypass, S/C Listen; Aux Bass (+15 dB/40 Hz), Treble (+18 dB/16 kHz), Gain (30/40 dB), Low/High, Flat/EQ, Norm/Bright; Stereo Link, Big Link. Zdroj: Operators Manual (© 2008), s. 5–8, kopie u prodejce r2.gear4music.com/media/18/182890/download_182890.pdf.
- **Nový přístroj (jen ruční zadání):** Drawmer 1970 (`drawmer.1970`, dvoukanálový FET kompresor + předzesilovač, 19" 2U, 37 ovladačů): na kanál Mic Gain 12 poloh 0–66 dB, Select (Mic +48V / 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument), Phase, HPF 70 Hz, Threshold −40 až +20 dB, Ratio 1:1–10:1, Attack 0,2–100 ms, Release 0,05–3,5 s, PGM, Big, Air, Mix Wet/Dry, Gain, Bypass; Instrument Gain/Bass/Treble/Boost/E.Q/Bright; Comp Link, Output Link, +10dB Pad. Zdroj: Operator's Manual (© 2019, „1970 ver 01 A 08/01/20“), s. 6–9, kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1970-manual.pdf.
- **openQuestions:** 1969 – polohy Source, Aux jen u jednoho kanálu, stupnice Aux, Big Link; 1970 – rozsah výstupního Gain (manuál jen „Off – On“), stupnice Mix, Pad jednou/na kanál; u obou rozmístění a typy ovladačů.
- Builder `Tools/build_gear_2027_01_01l.py`, nápovědy ke všem 67 ovladačům (tipy z manuálu: Attack 3 / Release 6, Mix 3–4 u paralelní komprese, zátěž mikrofonu), Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 85 → 87, rozsahy, polohy, hledání „1969“, „1970“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1970“ 0 nových.
- Celý běh testů: 33790 kontrol OK, 0 selhalo (předchozí záznam 31328; zahrnuje i nové kontroly); nápověda 1344/1344 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer 1971 / 1977 / DS404, Shadow Hills (zatím chybí); ladění čtení, až bude Mac připojený.

## 2027-01-01 17:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1974 (`drawmer.1974`, stereo parametrický EQ, 19" 1U, 18 ovladačů): Input Gain ±15 dB; Low Cut 10–225 Hz + In; Low 35–700 Hz, Slope 6/9/12 dB/Peak, ±12 dB; Low-Mid 55 Hz–2,1 kHz, BW 0,33–3,3 okt., ±12 dB; High-Mid 400 Hz–14 kHz, BW 0,33–3,3 okt., ±12 dB; High 1,2–20 kHz, Slope 6/12 dB, ±12 dB; High Cut 4–32 kHz + In; Power Bypass. Zdroj: Operator's Manual (© 2019, schéma „1974 ver 01 A 25/04/19“), Control Description a Tips, kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1974-eq-manual.pdf.
- **Nový přístroj (jen ruční zadání):** Drawmer 1976 (`drawmer.1976`, stereo 3pásmová saturace a šířka, 19" 1U, 21 ovladačů): Input OFF–+15 dB; Low X-Over 70 Hz–1,5 kHz, High X-Over 800 Hz–15 kHz; na pásmo Low/Mid/High Saturate 0–10, Width −5 (mono) až +5 (wide), Level OFF–+6, Bypass, Mute; Output OFF–+12 dB, Mono, Bypass. Zdroj: Operator's Manual (© 2019, schéma „1976 ver 01 A 04/04/19“), s. 6–11, kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1976-manual.pdf.
- **openQuestions:** 1974 – „21 position indented“ bez přiřazení k ovladačům, typy Slope/Bypass, rozmístění; 1976 – jednotka Level pásem (OFF–+6 × „0dB“ v Quick Setup), aretace knobů, typy přepínačů, rozmístění.
- Builder `Tools/build_gear_2027_01_01k.py`, nápovědy ke všem 39 ovladačům (vč. tipů z manuálu: zpěv Low Cut 100 Hz / High Cut 10 kHz, Peak na kopák, basy v mono), Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 83 → 85, rozsahy, polohy Slope, hledání „1974“, „1976“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1974“ 0 nových.
- Build: v nové session chyběly X11 hlavičky (Xrandr.h) → doinstalováno přes apt, pak build OK.
- Celý běh testů: 31328 kontrol OK, 0 selhalo (předchozí záznam 30458; zahrnuje i nové kontroly); nápověda 1277/1277 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer 1969 (manuál na gear4music/manualslib), DS404, 1970; ladění čtení, až bude Mac připojený.

## 2027-01-01 15:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1978 (`drawmer.1978`, stereo FET kompresor s tvarováním side chain, 19" 1U, 18 ovladačů): Threshold (… až +20 dB), Ratio 1:1–10:1, Attack 0,2–100 ms, Release 0,05–3,5 s; Release Curve Log/Linear, Channel Link Normal/Wide, PGM, Smooth; Saturation 0–10; L.F. Frequency (Shelf 60/125/250/500, Bell 200/400 Hz) + L.F. Level 0–10, H.F. Frequency (Bell 3/6, Shelf 2/4/8/16 kHz) + H.F. Level 0–10, Shaping In; Mix Dry–Wet, Gain −20 až +10 dB, Bypass, +10dB Pad. Zdroj: Operator's Manual (© 2015, schéma „1978 ver 01 B 22/03/16“), s. 6–8, kopie u distributora www.avc-group.com/assets/products/Drawmer/pdf/drawmer-um-1978.pdf.
- **Nový přístroj (jen ruční zadání):** Drawmer 1979 Channel Strip (`drawmer.1979`, předzesilovač + EQ + kompresor, 19" 1U, 23 ovladačů): Select (+48V / Mic 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument), Phase, Gain 12 poloh 0–66 dB, Low Cut Off/30/80/110 Hz, Lift; EQ Low 50–700 Hz, Mid 75 Hz–10 kHz + Bandwidth, High 1,25–12 kHz, vše ±12 dB, EQ In, Swap; Threshold −30 až +20 dB, Ratio 1:1–20:1, Attack 0,2–200 ms, Release 0,01–2,5 s, Comp In; Mix, Gain −10 až +20 dB, Bypass, +10dB Pad. Zdroj: oficiální Operator's Manual (© 2025, „1979 ver 01 A 27/10/25“), s. 6–9, www.drawmer.com/uploads/manuals/1979_operators_manual.pdf.
- **openQuestions:** 1978 – dolní mez Threshold v PDF „40.0dB“ bez jasného znaménka (ponecháno bez popisku), Shelf/Bell jeden či dva přepínače, chybějící jednotky u Shelf 60–500 a Bell 3/6; 1979 – Low Cut = 2 spínače uložené jako 1 výběr, Gain popisky v režimu Mic; u obou rozmístění, typy potenciometrů a směr stupnic.
- Builder `Tools/build_gear_2027_01_01j.py`, nápovědy ke všem 41 ovladačům, Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 81 → 83, rozsahy, polohy, hledání „1978“, „1979“, filtr předzesilovačů 17 → 18).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1978“ 0 nových.
- Celý běh testů: 30458 kontrol OK, 0 selhalo (předchozí záznam 29489; zahrnuje i nové kontroly); nápověda 1238/1238 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer 1969 / 1976 / 1974 (manuály dohledány – kopie u prodejců), DS404; ladění čtení, až bude Mac připojený.

## 2027-01-01 13:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Drawmer 1973 (`drawmer.1973`, trojpásmový stereo FET kompresor, 19" 2U, 24 ovladačů): na pásmo Low/Mid/High Threshold ∞ až −32 dB, Attack 6 poloh, Release 6 poloh (3 pevné + F/M/S), Gain −10 až +20 dB, Status Mute/On/Bypass; Big (jen Low), Air (jen High); Low X-Over 50 Hz–1,3 kHz, High X-Over 1–14 kHz; Pad VU/+10 dB, Peak VU/VU; Mix Wet–Dry, Output Gain ±12 dB, Bypass. VU a GR měřidla a Power se neukládají. Zdroj: oficiální Operator's Manual (© 2014, schéma „1973 ver 01 D 23/05/23“), s. 4, 7–10, www.drawmer.com/uploads/manuals/1973_operator_manual.pdf.
- **Nový přístroj (jen ruční zadání):** Drawmer 1968 MkII (`drawmer.1968`, dvoukanálový elektronkový kompresor, 19" 1U, 2 × 7 + 1 = 15 ovladačů): na kanál Threshold −30 dB až ∞, Big/Bigger, Attack 2/8/15/25/30/50 ms, Release 100 ms / 500 ms / 1 s / 200 ms–2 s / 500 ms–5 s / 1–10 s, Output ±20 dB, Meter VU +10 dB/VU/GR, Side Chain/Norm/Bypass; Stereo Link. Zdroj: oficiální Operator's Manual (© 2011, „1968mkII ver 02 A 03/05/11“), s. 4, 7–8, www.drawmer.com/uploads/manuals/1968mkii_operators_manual.pdf.
- **openQuestions:** 1973 – popisky poloh Attack (jen v obrázku manuálu) a Release (3 pevné + F/M/S, celkem 6 odvozeno), pořadí na panelu, typy přepínačů; 1968 – rozmístění, Meter/Mode zdvojené po kanálech (manuál v jedn. čísle), popisky Big/Bigger, směr Threshold, Attack pol. 2 = 8 ms × 9 ms v úvodu.
- Buildery `Tools/build_gear_2027_01_01h.py` a `…i.py`, nápovědy ke všem 39 ovladačům, Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 79 → 81, rozsahy, polohy, hledání „1973“, „1968“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer 1973“ 0 nových.
- Celý běh testů: 29489 kontrol OK, 0 selhalo (předchozí záznam 28569; zahrnuje i nové kontroly); nápověda 1197/1197 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer 1969 / 1978 / 1979 (oficiální PDF na drawmer.com), DS404; ladění čtení, až bude Mac připojený.

## 2027-01-01 11:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** dbx 160X / 160XT (`dbx.160x`, jednokanálový kompresor/limiter, 19" 1U, 7 ovladačů): Bypass, Slave (stereo spojení dvou kusů), Threshold −40 až +20 dBu, OverEasy, Compression Ratio 1:1 – ∞:1 – INFINITY+ až −1:1, Output Gain ±20 dB, Display (INPUT/OUTPUT). LED prahu a měřidla LEVEL (19 LED) / GAIN REDUCTION (12 LED) se neukládají. Zdroje: 160X Instruction Manual (AKG Acoustics), odd. 1.2 a 1.4, kopie www.technicalaudio.com/pdf/dbx/dbx_160x.pdf; 160XT manual PN 96010-000-02 (© 1993), kopie manuals.plus/dbx/160x-compressor-and-limiter-manual.
- **Nový přístroj (jen ruční zadání):** Drawmer DS201 (`drawmer.ds201`, dvoukanálový gate, 19" 1U, 2 × 10 + 1 = 21 ovladačů): na kanál L.F. 25 Hz–4 kHz, H.F. 250 Hz–35 kHz, Key Listen/Gate/Bypass, Threshold −50 dB až ∞, Attack 10 µs–1 s, Hold 2 ms–2 s, Decay 2 ms–4 s, Range 0–90 dB, Ext/Int, Gate/Duck; Stereo Link. Semafor se neukládá. Zdroj: Operator's Manual (© 2008 Drawmer Electronics), s. 3, 6–7, 13, kopie vintageking.com/cdn/shop/files/drawmer-ds201-manual.pdf.
- **openQuestions:** 160X – rozmístění (jen obrázek A–I), dBu × dBm, stupnice Ratio, release 0–600 ms × 8/80/400 ms; DS201 – zdvojení ovladačů po kanálech odvozené (manuál je popisuje jednou), rozmístění, typ přepínačů a LED.
- Buildery `Tools/build_gear_2027_01_01f.py` a `…g.py`, nápovědy ke všem 28 ovladačům, Data/hardware_db.json (2 položky), testy v Tests.cpp (profilů 77 → 79, rozsahy, polohy Key Listen, hledání „160xt“, „ds201“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „Drawmer DS201“ 0 nových.
- Celý běh testů: 28569 kontrol OK, 0 selhalo (předchozí záznam 28001; zahrnuje i nové kontroly); nápověda 1158/1158 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Drawmer 1968/1973 nebo DS404 (oficiální PDF), dbx 160SL; ladění čtení, až bude Mac připojený.

## 2027-01-01 09:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** dbx 166xs (`dbx.166xs`, 2kanálový kompresor/limiter/gate, 19" 1U, 2 × 13 + 1 = 27 ovladačů): na kanál Gate Threshold OFF až +15 dBu, SC Enable, Gate Release SLOW–FAST (30 ms–3 s), Contour, Threshold −40 až +20 dBu, OverEasy, Ratio 1:1 až ∞:1, Attack FAST–SLOW (3–340 ms), Release FAST–SLOW (200–3 dB/s), Auto, Output Gain ±20 dB, PeakStop Level 0 až +20 dBu, Bypass; jedno Stereo Couple pro celý přístroj. Měřidla GR, LED prahů a LED PeakStop se neukládají. Zdroj: User Manual dbx 166xs „Dual Compressor/Limiter/Gate“ (PN 5055035-A, © 2015 Harman), s. 5–9, 14–19, 22, kopie r2.gear4music.com/media/47/478716/download_478716.pdf.
- **openQuestions:** rozmístění (manuál nemá obrázek panelu); Attack/Release na panelu bez ms; „Hard Knee On/Off“ v kap. 4 × jen tlačítko OverEasy; PeakStop „Gain Adjustment ±20 dB“ ve specifikaci × text.
- Builder `Tools/build_gear_2027_01_01e.py`, nápovědy ke všem 27 ovladačům (vč. tipů z manuálu: zpěv ~4:1, kopák 6:1, line amp PeakStop +20), Data/hardware_db.json (dbx.166xs), testy v Tests.cpp (profilů 76 → 77, rozsahy, hledání „166xs“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos „dbx 166xs“ 0 nových.
- Celý běh testů: 28001 kontrol OK, 0 selhalo (předchozí záznam 27210; zahrnuje i nové kontroly); nápověda 1130/1130 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 512v / SSL G Comp 500 až půjdou oficiální PDF, dbx 160x/160xt; ladění čtení, až bude Mac připojený.

## 2027-01-01 07:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** dbx 266xs (`dbx.266xs`, 2kanálový kompresor/gate, 19" 1U, 2 × 10 + 1 = 21 ovladačů): na kanál Gate Threshold OFF až +15 dBu, Gate Ratio (jemná expanze až MAX), Threshold −40 až +20 dB, OverEasy (měkké/tvrdé koleno), Ratio 1:1 až ∞:1, Attack FAST–SLOW, Release FAST–SLOW, Auto (AutoDynamic), Output Gain −20 až +20 dB, Bypass; společný Stereo Couple. Měřidla GR a LED prahů se neukládají. Zdroj: User Manual dbx 266xs „Dual Compressor/Gate“ (tiskové číslo 18-0806-C), s. 5–8 a 10, kopie www.adorama.com/col/productManuals/DBX266XS.pdf.
- **openQuestions:** rozmístění; Stereo Couple jednou × u každého kanálu; Gate Threshold +15 dBu (text) × −60 až +10 dBu (spec.); Gate Ratio MAX × 1:1–4:1; Attack/Release bez ms.
- Builder `Tools/build_gear_2027_01_01d.py`, nápovědy ke všem 21 ovladačům, Data/hardware_db.json (dbx.266xs), testy v Tests.cpp (profilů 75 → 76, rozsahy, hledání „266xs“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 27210 kontrol OK, 0 selhalo (předchozí záznam 26719; zahrnuje i nové kontroly); nápověda 1103/1103 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: dbx 166xs (stejná rodina), SSL G Comp 500 / B-Dyn 500 až půjde recall sheet, API 512v; ladění čtení, až bude Mac připojený.

## 2027-01-01 05:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** SSL UltraViolet Stereo EQ 500 (`ssl.uveq500`, stereo EQ, 15 ovladačů): HPF OFF/30/40/50 Hz (18 dB/okt), Trim ±12 dB, HMF Freq 600 Hz–9 kHz + Q + Gain ±9 dB + Focus, LMF Freq 100 Hz–1,1 kHz + Q + Gain ±9 dB + Focus, IN (oba kanály, fialová LED), LF 30/50/70/90 Hz + Gain ±9 dB, HF 8/12/16/20 kHz + Gain ±9 dB. Zdroj: User Guide SSL Part 82BPHM01B, Rev. V2.0 (prosinec 2022), s. 4 a 6 – www.solidstatelogic.com/assets/uploads/downloads/500_UltraViolet_User_Guide.pdf; stránka solidstatelogic.com/products/uv-eq.
- **openQuestions:** rozmístění (ilustrace bez textu), šířka ve slotech neuvedena (uloženo 1), HMF 600 Hz (guide) × 400 Hz (stránka), rozsah Q a zúžení Focus neuvedeny (Focus ±18 dB jen stránka).
- **Zkoumáno a odloženo:** SSL 500 G Comp (Bus Compressor) – guide V2.0 (2020) i starší 82BPDM02A (2014) neuvádějí polohy Attack/Ratio/Release ani rozsahy Threshold/Make-up; recall sheet (…/500-mods/Bus-Compressor_500-Module-Recall-Sheet.pdf) načíst nešlo (oprávnění). SSL B-Dyn 500 – guide V2.1 neuvádí rozsahy Thresh/Range, mezipolohy Release kompresoru ani typ HPF. Tube-Tech SSA 2A – manuál (3 s.) nepopisuje čelní panel.
- Builder `Tools/build_gear_2027_01_01c.py`, nápovědy ke všem 15 ovladačům, Data/hardware_db.json (ssl.uveq500), testy v Tests.cpp (profilů 74 → 75, polohy HPF/LF/HF, rozsahy, hledání „ultraviolet“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 26719 kontrol OK, 0 selhalo (předchozí záznam 26452; zahrnuje i nové kontroly); nápověda 1082/1082 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL G Comp 500 a B-Dyn 500, až půjde recall sheet; API 512v; ladění čtení, až bude Mac připojený.

## 2027-01-01 03:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** API 525 (`api.525`, kompresor/limiter, 500 series, 1 slot, 10 ovladačů): Input (práh), Output (make-up), Ceiling (Input i Output najednou), Release 1 a 2 (oba vyp. 0,1 s / 1 = 0,5 s / 2 = 2,0 s / 1+2 = 2,5 s), Compression 2:1, Limit 20:1, OFF (bez stahování, signál prochází), D-S (de-esser), Bypass (relé). Attack pevně 15 µs, max. stažení 25 dB; VU stažení se neukládá. Zdroj: stránka apiaudio.com/product/525-compressor/ (spec. tabulka), brožura www.apiaudio.com/docs/brochures/br525.pdf, list „525 Discrete Compressor“ (kopie www.barryrudolph.com/recall/manuals/br525.pdf).
- **openQuestions:** release v popisu 0,1/0,5/1,5/2,0 s × spec. a list 0,1/0,5/2,0/2,5 s (uloženo podle spec.); jeden „compression/limit switch“ (brožura) × dva spínače (list); rozsahy knobů v dB neuvedeny; rozmístění neuvedeno.
- **Odloženo:** API 512v – oficiální manuál apiaudio.com/docs/manuals/512v_user_2021-04-29.pdf se nepodařilo načíst (oprávnění), samotná produktová stránka nestačí na přesné popisky.
- Builder `Tools/build_gear_2027_01_01b.py`, nápovědy ke všem 10 ovladačům, Data/hardware_db.json (api.525), testy v Tests.cpp (profilů 73 → 74, ovladače, hledání „api 525“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 26452 kontrol OK, 0 selhalo (předchozí záznam 26325; zahrnuje i nové kontroly); nápověda 1067/1067 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 512v (až půjde manuál), API 550A/B verze 500 hotové – zvážit Tube-Tech SSA 2A, recall sheet 560; ladění čtení, až bude Mac připojený.

## 2027-01-01 01:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** API 560 (`api.560`, 10pásmový grafický EQ, 500 series, 1 slot, 11 ovladačů): posuvníky 31 / 63 / 125 / 250 / 500 Hz / 1 / 2 / 4 / 8 / 16 kHz, každý ±12 dB plynule se středovou aretací 0 (Proportional Q, 12 dB/okt při plném zdvihu, jemnější rozlišení v pásmu ±4 dB), tichý spínač IN/OUT s LED IN. Posuvníky uloženy jako plynulý ovladač −12…+12 dB. Zdroj: brožura www.apiaudio.com/docs/brochures/br560.pdf, specifikace apiaudio.com/product/560-graphic-eq/, list „560 Ten Band Graphic Equalizer“ (kopie www.barryrudolph.com/recall/manuals/br560.pdf).
- **openQuestions:** pořadí a orientace posuvníků a potisk stupnice v textu nejsou (recall sheet apiaudio.com/docs/files/setup560.pdf načíst nešlo – oprávnění); nejnižší pásmo 31 Hz × jednou 32 Hz v listu.
- Builder `Tools/build_gear_2027_01_01.py`, nápovědy ke všem 11 ovladačům, Data/hardware_db.json (nová položka api.560), testy v Tests.cpp (profilů 72 → 73, rozsahy pásem, hledání „api 560“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 26325 kontrol OK, 0 selhalo (předchozí záznam 26176; zahrnuje i nové kontroly); nápověda 1057/1057 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 525 / 512v, Tube-Tech SSA 2A, recall sheet 560 (pořadí posuvníků); ladění čtení, až bude Mac připojený.

## 2026-12-31 21:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech HLT 2A (`tubetech.hlt2a`, stereo elektronkový EQ 19" 2U, 12 ovladačů): Low Cut Off/18/25/40/60/85 Hz (6 dB/okt), Low Shelf 18/37/80/180/370/800 Hz + Gain ±12 dB + In, T-filtr (tilt) 0,5/1/2 kHz + Gain +4/−7 dB, High Cut 12/15/18/20/25 kHz/Off (6 dB/okt), T-Filter/High Cut In, High Shelf 1/2/5/10/15/22 kHz + Gain ±12 dB + In, Bypass. Zdroj: manuál HLT 2A (Lydkraft ApS), s. 1–3, 5, kopie r2.gear4music.com/media/37/373655/download_373655.pdf.
- **Nový přístroj (jen ruční zadání):** Tube-Tech MP 2A (`tubetech.mp2a`, 2kanálový elektronkový mic pre + DI, 2 × 7 = 14 ovladačů): Gain +20 až +60 dB po 10 dB, Fine −10 až +10 dB po 2 dB, LF Cut Off/20 Hz (12 dB/okt)/40 Hz (6 dB/okt), Impedance 600/1200/2400 Ω, +48V, Pad −20 dB, Phase. Zdroj: manuál MP 2A (Lydkraft ApS, zápatí 130530/130815), s. 1–2, kopie manualsdir.com/manuals/742800/tube-tech-mp2a-microphone-preamplifier-and-di.html.
- **openQuestions:** HLT 2A – manuál popisuje jednu sadu ovladačů pro stereo přístroj (uložena jedna sada), typ prvků a pořadí poloh Off neuvedeny; MP 2A – volba DI, výška v U, specifikace v kopii chybí.
- Builder `Tools/build_gear_2026_12_31i.py`, nápovědy ke všem 26 ovladačům, Data/hardware_db.json (2 nové položky), testy v Tests.cpp (profilů 70 → 72, předzesilovačů 16 → 17, polohy, hledání „hlt 2a“, „mp 2a“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 26176 kontrol OK, 0 selhalo (předchozí záznam 25754; zahrnuje i nové kontroly); nápověda 1046/1046 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Shadow Hills jen s hardwarovým manuálem, Tube-Tech SSA 2A (manualsdir 742819); ladění čtení, až bude Mac připojený.

## 2026-12-31 19:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech LCA 2B (`tubetech.lca2b`, 19" 2U, 2 nezávislé kanály × 10 ovladačů = 20): na kanál Threshold off až −10 dBu, Ratio 1,6:1–20:1, Attack 0,3–70 ms, Release 0,07–2 s, Gain −6 až +10 dB, Att/Rel Manual + předvolby 1–6 (1,5 ms/0,25 s … 1,5 ms/0,5–4–20 s), Limiter Threshold off až 0 dBu (limiter pevně 0,6 ms / 0,5 s / 20:1), Limiter On/Off, Link Off/Link 1/Link 2, In/Bypass. LED stažení (0–20 dB) a LED limiteru se neukládají. Zdroj: manuál LCA 2B (Lydkraft ApS, zápatí 150205 / 940530 / 941010 / 150130 JGP), s. 1–3 a 7, kopie manualsdir.com/manuals/742814/tube-tech-lca-2b-dual-channel-tube-vca-compressor.html, ověřeno proti www.tube-tech.com/lca-2b-dual-channel-tube-vca-compressor/.
- **openQuestions:** Threshold −10 dBu (manuál) × −20 dBu (web); Attack 0,3–70 (s. 2) × 0,3–10 (s. 3) × 0,2–70 ms (s. 7); Release 0,07 × 0,1 s; attack limiteru 0,6 × 0,8 ms (web); Att/Rel uložen jako jeden přepínač Manual/1–6 (manuál fyzickou podobu neuvádí); rozmístění a typ prvků neuvedeny.
- Builder `Tools/build_gear_2026_12_31h.py`, nápovědy ke všem 20 ovladačům, Data/hardware_db.json (nová položka tubetech.lca2b), testy v Tests.cpp (profilů 69 → 70, polohy Att/Rel a Link, rozsahy, hledání „lca 2b“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 25754 kontrol OK, 0 selhalo (předchozí záznam 25301; zahrnuje i nové kontroly); nápověda 1020/1020 ovladačů.
- Čísla: umělá sada 761/910, špatně 0 (záznam uvádí 1; kód čtení nezměněn, baseline neměněna). Skutečné fotky a rack: neměřeno (Mac).
- Další běh: Shadow Hills jen s hardwarovým manuálem (zatím nenalezen), Tube-Tech HLT 2A / SSA 2B s oficiálním PDF; ladění čtení, až bude Mac připojený.

## 2026-12-31 15:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech CL 2A Dual Opto Compressor (`tubetech.cl2a`, 19" 2U, 2 nezávislé kanály × 9 ovladačů = 18): na kanál Gain off až +10 dB (za obvodem stažení), Ratio 1,5:1–10:1, Threshold off až −20 dBu, Attack 1–60 ms, Release 0,06–2 s, Att/Rel Fixed (3 ms / 60 ms) / Manual, Meter Comp/Output (0 VU = +4 dBu), Link Off/Link 1/Link 2, In/Out (celý bypass, relé); VU na kanál. Zdroj: manuál CL 2A (Lydkraft ApS, zápatí 150203 / 981214 / 150130), s. 1–3 a 7, kopie manualsdir.com/manuals/742813/tube-tech-cl-2a-dual-opto-compressor.html (+ manualmachine.com/tubetech/cl2a/1807595-user-manual), ověřeno proti www.tube-tech.com/cl-2a-dual-opto-compressor/.
- **openQuestions:** manuál popisuje ovladače jen jednou – rozdělení na 2 kanály a VU na kanál podle webu výrobce („two independent, linkable channels“, „VU meters“); Attack 1 ms (s. 3) × 3 ms (spec s. 7); popisek Comp × Compression; polohy Link odvozeny z textu; síťový vypínač a LED neuvedeny. Oficiální PDF (brožura, spec sheet) nešlo načíst (přesměrování 302).
- Builder `Tools/build_gear_2026_12_31g.py`, nápovědy ke všem 18 ovladačům, Data/hardware_db.json (nová položka tubetech.cl2a), testy v Tests.cpp (profilů 68 → 69, polohy Link/Att-Rel, rozsahy, hledání „cl 2a“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 25301 kontrol OK, 0 selhalo (předchozí záznam 24927; zahrnuje i nové kontroly); nápověda 1000/1000 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Tube-Tech LCA 2B (manuál MANLCA2A na tube-tech.com existuje pro LCA 2A), kompresor Portico II Channel, Shadow Hills; ladění čtení, až bude Mac připojený.

## 2026-12-31 13:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech MEC 1A Recording Channel (`tubetech.mec1a`, elektronkový kanálový pás 19" 2U, 27 ovladačů): předzesilovač Gain +20 až +60 dB po 10 dB, Fine Gain 0 až +10 dB po 1 dB, Low Cut Off/20/40 Hz, Phantom, Pad −20 dB, Phase; EQ Low Shelf 20–160 Hz (6 poloh) + Gain 0–15 dB + Boost/Cut, Mid 40 Hz–10 kHz (12 poloh) + Gain 0–20 dB + BW Sharp–Broad + Boost/Cut, High Shelf 4–26 kHz (6 poloh) + Gain 0–15 dB + Boost/Cut, EQ In; kompresor Ratio 1,5:1–10:1, Threshold off až −20 dBu, Attack 1–100 ms, Release 0,07–2,5 s, Att/Rel Fixed/Manual, Link 1/Off/2, Comp In; Output Gain off až +10 dB, Meter Compression/Output, EQ-COMP/COMP-EQ. Zdroj: manuál MEC 1A (Lydkraft ApS, kód 980112), s. 1–4, kopie manualsdir.com/manuals/742807/… a soundland.de/media/pdf/49/c7/ed/a_269608_tubetechmec1a.pdf, ověřeno proti tube-tech.com/mec1a-recording-channel/.
- **openQuestions:** Release 0,07–2,5 s (manuál) × 60 ms–2 s (spec sheet); Threshold dBm × dBu; Mid gain 0–20 dB × „±12 nebo ±20 dB“; typ prvku Phase/Low Cut/Boost-Cut; DI a rozmístění neuvedeny.
- **Zkoumáno a odloženo:** Tube-Tech SSA 2B – kopie manuálu (manualsdir) nepopisuje čelní ovladače kromě atenuátoru 2×23 poloh a přepínačů mono/stereo bez popisků poloh; oficiální PDF načíst nešlo → nebráno.
- Builder `Tools/build_gear_2026_12_31f.py`, nápovědy ke všem 27 ovladačům, Data/hardware_db.json (nová položka tubetech.mec1a), testy v Tests.cpp (profilů 67 → 68, předzesilovačů 15 → 16, polohy Gain/Mid/HS/Link, hledání „mec 1a“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 24927 kontrol OK, 0 selhalo (předchozí záznam 24121; zahrnuje i nové kontroly); nápověda 982/982 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: kompresor Portico II Channel, Shadow Hills, další Tube-Tech (CL 2A, LCA 2B); ladění čtení, až bude Mac připojený.

## 2026-12-31 09:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Universal Audio 6176 (`ua.6176`, kanálový pás 19" 2U: elektronkový předzesilovač 610 + shelf EQ + kompresor 1176LN, 17 ovladačů): Gain (po 5 dB, ukládá se poloha), Input Select Mic/Line/Hi-Z, Level, −15 dB Pad, Polarity, High Frequency 4.5K/7K/10K, Low Frequency 70/100/200 Hz, High/Low Boost/Cut −9 až +9 dB (11 kroků), +48v, Join/Split; kompresor Input, Attack 20–800 µs, Release 50–1100 ms, Output, Ratio BP/1/4/8/12/20/All, Meter Function PRE/GR/COMP. Zdroj: „Model 6176 Channel Strip“ PN 65-40634 Rev 01 (© 2009 Universal Audio), s. 1–8, kopie kmraudio.com/cdn/shop/files/6176_Manual.pdf.
- **openQuestions:** popisky poloh Gain, ovladač volby impedance (Mic 500 Ω/2.0K, Hi-Z 47K/2.2M), trimr GR Zero Set (s. 27 nečtena), přesné pořadí zleva doprava. Stránky manualsdir (s. 4, 6) načíst nešlo (oprávnění).
- Builder `Tools/build_gear_2026_12_31e.py`, nápovědy ke všem 17 ovladačům, Data/hardware_db.json (nová položka ua.6176, poznámka u ua.610b), testy v Tests.cpp (profilů 66 → 67, předzesilovačů 14 → 15, polohy Ratio/EQ, hledání „6176“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované podle minulých běhů).
- Celý běh testů: 24121 kontrol OK, 0 selhalo (předchozí záznam 23781; číslo zahrnuje i nové kontroly); nápověda 955/955 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Tube-Tech SSA 2B / MEC 1A, kompresor Portico II Channel, Shadow Hills; ladění čtení, až bude Mac připojený.

## 2026-12-31 07:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech MP 1A (`tubetech.mp1a`, 2kanálový elektronkový mikrofonní předzesilovač + DI, 8 ovladačů): na kanál Gain +20 až +70 dB po 5 dB (11 poloh), LF Cut Off / 20 Hz (12 dB/okt) / 40 Hz (6 dB/okt), +48V, Pad −20 dB. Zdroj: manuál „TUBE-TECH MP 1A microphone pre-amplifier“ (Lydkraft ApS, kód 040902), s. 1–2, kopie manualsdir.com/manuals/742806/tube-tech-mp-1a-mic-preamplifier-and-di.html. Oficiální stránka tube-tech.com nešla načíst (oprávnění).
- **openQuestions:** rozpor zisku s. 2 (+20 až +70 dB, uloženo) × s. 1 (DI +10 až +60 dB); jak se volí DI, fáze, LED, síťový vypínač, výška v U a rozmístění manuál neuvádí → neukládá se.
- Builder `Tools/build_gear_2026_12_31d.py`, nápovědy ke všem 8 ovladačům, Data/hardware_db.json (nová položka tubetech.mp1a), testy v Tests.cpp (profilů 65 → 66, předzesilovačů 13 → 14, polohy Gain/LF Cut, hledání „mp 1a“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény stále blokované podle minulých běhů).
- Celý běh testů: 23781 kontrol OK, 0 selhalo (předchozí záznam 23689; číslo zahrnuje i nové kontroly); nápověda 938/938 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Tube-Tech SSA 2B / MEC 1A, kompresor Portico II Channel (jiná kopie manuálu), Shadow Hills; ladění čtení, až bude Mac připojený.

## 2026-12-31 05:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech SMC 2B Stereo Multiband Compressor (`tubetech.smc2b`, 19" 2U, 3pásmový optický kompresor, 21 ovladačů): na pásmo Low/Mid/High Threshold off až −20 dBu, Ratio 1,5:1–10:1, Attack 3–200 ms, Release 0,06–2 s, Gain off až +10 dB; X-Over Low 60–300 Hz (×4 = 240–1200 Hz) + násobič ×1/×4, X-Over High 1,2–6 kHz, Output Gain off až +10 dB, Balance ±1,5 dB, COMP in/out (relé, bypass). Zdroj: manuál SMC 2B (Lydkraft ApS), s. 1–2, 4–5, 7–8, kopie manualsdir.com/manuals/742815/tube-tech-smc-2b-multiband-opto-compressor.html; starší revize 030318 mat.our.dmu.ac.uk/…/Tube_Tech_ManSMC2B-1.pdf; www.tube-tech.com/smc-2b-multiband-opto-compressor/.
- **Rozpor (openQuestions):** Attack/Release 3–200 ms / 0,06–2 s (rev. 131113 a specifikace s. 7, uloženo) × 1–100 ms / 0,07–2,5 s (rev. 030318). Oficiální PDF Manual-SMC-2B-230227 a Tech Spec Sheet načíst nešlo (žádost o oprávnění bez odpovědi). Rozmístění, počet LED displeje, typ prvků ×1/×4 a COMP in → openQuestions; displej se neukládá. Mastering SMC 2BM (stupňované děliče) nebráno.
- Builder `Tools/build_gear_2026_12_31c.py`, nápovědy ke všem 21 ovladačům, Data/hardware_db.json (nová položka tubetech.smc2b), testy v Tests.cpp (profilů 64 → 65, rozsahy, hledání „smc 2b“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 23689 kontrol OK, 0 selhalo (předchozí záznam 23199; číslo zahrnuje i nové kontroly); nápověda 930/930 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: kompresor Portico II Channel (jiná kopie manuálu), Shadow Hills (hardware manuál), Tube-Tech SSA 2B / MP 1A; ladění čtení, až bude Mac připojený.

## 2026-12-31 03:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech ME 1B Midrange Equalizer (`tubetech.me1b`, 1kanálový pasivní středový EQ, 7 ovladačů): Low Frequency 0.2/0.3/0.5/0.7/1 kHz + Peak 0 až +10 dB; Mid Frequency 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 3, 4, 5, 7 kHz + Dip 0 až −10 dB; High Frequency 1.5/2/3/4/5 kHz + Peak 0 až +8 dB (všechny zvonové, šířka pevná); In/Out (zesilovač zůstává v cestě). Zdroj: manuál „TUBE-TECH ME 1B mid equalizer“ (LYDKRAFT ApS, kód 040319), s. 1–2, kopie manualsdir.com/manuals/742810/tube-tech-me-1b-midrange-equalizer.html, ověřeno proti www.tube-tech.com/me-1b-midrange-equalizer/. Výška v U, síťový vypínač a přesné rozmístění → openQuestions (zdroj říká jen pořadí sekcí a „přepínač vlevo od knobu“).
- Builder `Tools/build_gear_2026_12_31b.py`, nápovědy ke všem 7 ovladačům, Data/hardware_db.json (nová položka tubetech.me1b), testy v Tests.cpp (profilů 63 → 64, polohy kmitočtů, rozsahy, hledání „me 1b“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 23199 kontrol OK, 0 selhalo (předchozí záznam 23124; číslo zahrnuje i nové kontroly); nápověda 909/909 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Tube-Tech SMC 2B, kompresor Portico II Channel (jiná kopie manuálu), Shadow Hills (hardware manuál); ladění čtení, až bude Mac připojený.

## 2026-12-31 02:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Tube-Tech PE 1C Program Equalizer (`tubetech.pe1c`, 1kanálový pasivní EQ ve stylu Pultec, 9 ovladačů): LF Boost 0 až +14 dB, LF Atten 0 až −18 dB, Low Frequency 20/30/60/100 Hz; HF Boost (zvon) 0 až +18 dB při SHARP / 0 až +10 dB při BROAD, Bandwidth SHARP–BROAD, High Frequency 1, 1.5, 2, 3, 4, 5, 8, 10, 12, 16 kHz; HF Atten 0 až −18 dB, Atten Sel 5/10/20 kHz; In/Out (páčka, zesilovač zůstává v cestě). Zdroj: manuál „TUBE-TECH PE 1C program equalizer“ (LYDKRAFT ApS, kód 030507), s. 1–3, kopie manualsdir.com/manuals/742809/tube-tech-pe-1c-program-equalizer.html, ověřeno proti www.tube-tech.com/pe-1c-program-equalizer/. Výška v U (Tech Spec Sheet PDF nešel načíst), pořadí na panelu a síťový vypínač → openQuestions; formFactor jen „19"“.
- Builder `Tools/build_gear_2026_12_31a.py`, nápovědy ke všem 9 ovladačům, Data/hardware_db.json (nová položka tubetech.pe1c), testy v Tests.cpp (profilů 62 → 63, polohy LF/HF/Atten Sel, rozsahy, hledání „pe 1c“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 23124 kontrol OK, 0 selhalo (předchozí záznam 23013; číslo zahrnuje i nové kontroly); nápověda 902/902 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Tube-Tech ME 1B / SMC 2B, kompresor Portico II Channel (jiná kopie manuálu), Shadow Hills (hardware manuál); ladění čtení, až bude Mac připojený.

## 2026-12-30 23:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Cranborne Audio 500R8 (`cranborne.500r8`, USB rozhraní + sumační mixer + 8slotový 500 series rack, 44 ovladačů): na slot Source (C.A.S.T. / ANLG / USB), Chain, Mix Level −∞ až +10 dB, Pan (aretace, pan law −4,5 dB); monitor sekce Aux Blend, Monitor Blend (Mix ↔ DAW), DAW Select Aux / Monitor, Aux Level, Monitor Level, Talkback Level (30 dB), Talk (stisk = drží, podržení = push-to-talk, −12 dB Aux + Dim), SPKR A/B, Mono, Mute, Dim (−12 dB). Zdroj: 500R8 User Manual (© 2024 Cranborne Audio Ltd), s. 6, 12–13, 17–27, 42–43, kmraudio.com/cdn/shop/files/500R8_User_Manual_30_04_24.pdf. Výška 4U (s. 56 nečtena doslovně), typy přepínačů, Slot Bypass (rozpor čelní panel × backplane → neukládá se), počet DAW Select → openQuestions.
- **Zkoumáno a odloženo:** Dangerous BAX EQ – User Guide rev. 4.0 (duben 2013) ani Chop Shop PDF neuvádí kmitočty filtrů/shelfů ani rozsah zisku (jsou jen na potisku); Front Panel PDF / Recall Sheet z dangerousmusic.com/bax-eq-downloads bez odkazu → nebráno, poznámka v Data/hardware_db.json.
- Builder `Tools/build_gear_2026_12_30l.py`, nápovědy ke všem 44 ovladačům, Data/hardware_db.json (cranborne.500r8: plán → hotovo), testy v Tests.cpp (profilů 61 → 62, polohy Source, hledání „500r8“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 23013 kontrol OK, 0 selhalo (předchozí záznam 20975; číslo zahrnuje i nové kontroly); nápověda 893/893 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: kompresor Portico II Channel (jiná kopie manuálu), Shadow Hills (hardware manuál), BAX EQ jen s čitelným Front Panel PDF; ladění čtení, až bude Mac připojený.

## 2026-12-30 21:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Focusrite ISA 428 MkII (`focusrite.isa428`, 4kanálový mikrofonní předzesilovač, 19" 2U, 40 ovladačů): na kanál Input (Mic / Line / Instrument), Z In (Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ; u nástroje High 2.4 MΩ / Low 470 kΩ), 30–60, Gain po 10 dB (Mic 0–30 / 30–60 dB, Line −20 až +10 dB), Input Trim (Mic 0 až +20 dB, Instrument +10 až +40 dB), Filter Frequency 16–420 Hz (18 dB/okt) + Filter, Insert, +48V, Phase. Zdroj: ISA 428 MkII User Guide 1.1 English (FA0438-03), s. 4–7, 10, 17, fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/downloads/ISA%20428%20MkII%20User%20Guide%201.1%20English%20-%20EN.pdf. Rozpor filtru 16–420 Hz (s. 6) × „75 Hz knee“ (s. 17), typ prvků Input/Gain, rozmístění, karta A-D (Clock/Ext – typ ovladačů neuveden, neukládá se) → openQuestions.
- Builder `Tools/build_gear_2026_12_30k.py`, nápovědy ke všem 40 ovladačům, Data/hardware_db.json (focusrite.isa: ISA 428 hotovo), testy v Tests.cpp (profilů 60 → 61, předzesilovačů 12 → 13, polohy Z In/Input, hledání „isa 428“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 20975 kontrol OK, 0 selhalo (předchozí záznam 19276; číslo zahrnuje i nové kontroly); nápověda 849/849 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Cranborne 500R8, kompresor Portico II Channel (jiná kopie manuálu), Dangerous BAX EQ; ladění čtení, až bude Mac připojený.

## 2026-12-30 19:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Warm Audio WA73 (`warmaudio.wa73`, 1kanálový předzesilovač ve stylu 1073 **bez EQ**, 9 ovladačů): +48V, Polarity, Tone (transformátor 1:2 → 1:4, 1200 / 300 Ω), Line, Insert, Instrument, Input (červený, 22 poloh, celkem 80 dB), HI Pass 50/80/160/300 Hz (18 dB/okt, cívkový), Output. Zdroj: manuál „WA73, Single Channel British Microphone Preamplifier“ (© 2018 Warm Audio LLC), položky 1–11 s. 3–4 a Specifications, kopie manuals.online/warm-audio/amplifier/wa73/user-manual/1nduj (německá část té kopie patří k Tone Beast TB12 → nepoužita). Výška v U, dB kroků zisku, rozsah Output, poloha OFF u HI Pass → openQuestions.
- **Zkoumáno a odloženo:** WA73-EQ – oficiální manuál nenalezen (nalezené kopie jsou WA73 bez EQ) → zůstává plán. Portico II Channel kompresor (s. 16–19): PDF rupertneve.com přesměruje na static1.squarespace.com a to načíst nešlo (oprávnění) → stále nedoplněno.
- **Oprava databáze:** `ssl.fusion` měl v Data/hardware_db.json stav „plán“, profil ale existuje od 29. 12. → stav, manuál a poznámka doplněny (úkol „SSL Fusion – doplnit db“).
- Builder `Tools/build_gear_2026_12_30j.py`, nápovědy ke všem 9 ovladačům, testy v Tests.cpp (profilů 59 → 60, předzesilovačů 11 → 12, HI Pass polohy, bez EQ, hledání „wa73“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 19276 kontrol OK, 0 selhalo (před: 19169); nápověda 809/809 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Portico II kompresor (jiná kopie manuálu), Cranborne 500R8, ISA 428, Shadow Hills; ladění čtení, až bude Mac připojený.

## 2026-12-30 17:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené), částečný:** Rupert Neve Designs Portico II Channel (`rupertneve.portico2.ch`, 19" 2U, 30 ovladačů): Mic Pre (MIC GAIN Line + 0–66 dB po 6 dB, TRIM ±6 dB, LINE, +48V, PHASE, MUTE), Filter (HPF 20–250 Hz 12 dB/okt, HPF IN, S/C HPF), EQ (ALL EQ IN, POST COMP; LF ±15 dB 35/60/100/220 Hz + IN + PEAK; LMF ±15 dB, Q 0,7–5, 70–1400 Hz; LMF/HMF IN; HMF ±15 dB, Q 0,7–5, 0,7–14 kHz; DE-ESS; HF ±15 dB 4,7/6,8/12/25 kHz + IN + PEAK), kompresor jen THRESHOLD −30 až +20 dB, RATIO 1,1:1–LIMIT, BLEND 0–100 %. Zdroj: Portico II Channel User Guide (titul „Operations Manual“), s. 4, 6, 10–15, rupertneve.com/s/porticoII-manual-print.pdf.
- **Nedoděláno:** zbytek kompresoru (COMP IN, FF/FB, GAIN, ATTACK, RELEASE, FAST, SILK/SILK+, TEXTURE, s. 16–19) se z PDF nepodařilo přečíst doslovně (načtení skončilo u BLEND, kopie manuals.online neobsahuje) → v profilu chybí, v openQuestions; nevymýšleno. Rozpor „12-way“ × 13 poloh MIC GAIN a LINE jako tlačítko → openQuestions.
- Builder `Tools/build_gear_2026_12_30i.py`, nápovědy ke všem 30 ovladačům, Data/hardware_db.json (rupertneve.portico2.ch: plán → částečně hotovo), testy v Tests.cpp (profilů 58 → 59, předzesilovačů 10 → 11, „neve“ 7 → 8, polohy MIC GAIN/LF/HF, hledání „portico ii channel“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 19169 kontrol OK, 0 selhalo (před: 18195); nápověda 800/800 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: doplnit kompresor Portico II Channel (jiná kopie manuálu, s. 16–19), Cranborne 500R8, ISA 428; ladění čtení, až bude Mac připojený.

## 2026-12-30 15:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Kush Audio Clariphonic (`kush.clariphonic`, původní hardware, 2kanálový paralelní „high-shelving“ EQ, 10 ovladačů): na kanál Focus gain, Focus (Lift ~800 Hz, Open ~3 kHz, Tight = zvon, Out = bypass, Diffuse = plató shelf), Clarity gain, Clarity (Presence ~5 kHz, Sheen ~9 kHz, Out, Shimmer ~19 kHz, Silk ~39 kHz), FF (ztlumí suchý signál). Zdroj: The Clariphonic User Manual (12 s., © 2010 Kush Audio, LLC), s. 1, 2, 4–8, kopie manualmachine.com/kushaudio/theclariphonic/20987259-user-manual. Výška 1U jen z recenze Sound On Sound (2011); rozdělení poloh Focus/Clarity na páčky, stupnice knobů, rozpor 38k × 39k → openQuestions. Mk3 (thehouseofkush.com) je plugin → nebráno; zadní Bal/Unbal se neukládá.
- **Zkoumáno a odloženo:** Focusrite ISA One – User Guide (titul v1.2, FA0187-04, mcgill.ca, s. 11) popisuje volně stojící skříňku 220 mm s madlem, bez 19" montáže → nebráno (jako UA SOLO/610), poznámka v Data/hardware_db.json.
- Builder `Tools/build_gear_2026_12_30h.py`, nápovědy ke všem 10 ovladačům, Data/hardware_db.json (kush.clariphonic: plán → hotovo), testy v Tests.cpp (profilů 57 → 58, polohy Focus/Clarity, hledání „clariphonic“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 18195 kontrol OK, 0 selhalo (před: 18063); nápověda 770/770 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL Fusion (doplnit db), Cranborne 500R8, ISA 428; ladění čtení, až bude Mac připojený.

## 2026-12-30 13:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Focusrite ISA Two (`focusrite.isatwo`, 2kanálový mikrofonní předzesilovač, 20 ovladačů): na kanál Input (Mic / Line / Instrument), Z In (Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ), 30–60 (rozsah zisku), Gain po 10 dB (Mic 0–30 / 30–60 dB, Line −20 až +10 dB), Input Trim (Mic/Line 0 až +20 dB, Instrument +10 až +40 dB), Filter Frequency 16–420 Hz (18 dB/okt) + Filter, Insert, +48V, Phase. Zdroj: ISA Two User Guide Version 2.0 (Focusrite), s. 4–6, 8, 13, fael-downloads-prod.focusrite.com/customer/prod/downloads/isa_two_user_guide_v2_en.pdf. Rozpor výšky (s. 8 „1U“ × s. 13 88 mm ≈ 2U; v profilu 2U), typ prvků Input/Gain, rozmístění → openQuestions; Power, Instrument jacky a LED metry se neukládají.
- **Zkoumáno a odloženo:** Chandler TG1 Limiter – samostatný manuál nenalezen (gear4music PDF je TG Microphone Cassette, B&H 790219 je TG2) → nebráno, poznámka v Data/hardware_db.json. Shadow Hills – nalezené manuály jsou UAD pluginu, ne hardwaru.
- Builder `Tools/build_gear_2026_12_30g.py`, nápovědy ke všem 20 ovladačům, Data/hardware_db.json (focusrite.isa: ISA Two hotovo, ISA One / 428 plán), testy v Tests.cpp (profilů 56 → 57, předzesilovačů 9 → 10, Z In/Gain/Input texty, hledání „isa two“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 18063 kontrol OK, 0 selhalo (před: 17608); nápověda 760/760 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Focusrite ISA One (manuál v1.3, mcgill.ca), Kush Clariphonic, SSL Fusion, Cranborne 500R8; ladění čtení, až bude Mac připojený.

## 2026-12-30 11:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** AMS Neve 33609/N (`neve.33609n`, 2kanálový kompresor / limiter, 19" 2U, 24 ovladačů): na kanál Bypass / In, Limit In, Limit Attack (Fast ≈ 2 ms / Slow ≈ 4 ms), Limit Threshold 4–15 dBu, Limit Recovery 50–800 ms + a1 / a2, Compress In, Compress Attack (Fast ≈ 3 ms / Slow ≈ 6 ms, méně citlivý pod 100 Hz), Compress Threshold, Ratio 1.5:1–6:1, Compress Recovery 100–1500 ms + a1 / a2, Gain (make-up); společné External / Internal a Mono / Stereo. Zdroj: 33609/N User Manual, doc. 527-409, Issue 1.0 (© 2015 AMS Neve Ltd), s. 4–6 a 9, www.ams-neve.com/wp-content/uploads/2022/01/33609N1.0usermanual.pdf. Typ a aretace Threshold/Recovery/Ratio/Gain, rozsah Compress Threshold a Gain, pořadí na panelu → openQuestions; Power a GR metry se neukládají.
- **Zkoumáno a odloženo:** UA SOLO/610 – manuál (Part 65-00055 Rev. B, © 2011, mcgill.ca) je kompletní, ale jde o stolní „lunchbox“ 5¾" šířky (do racku jen na polici, 3 kusy = 3U) → 19" panel by nebyl pravdivý, nebráno. SSL 500 G Comp – user guide V2.0 (červen 2020) nemá v textu hodnoty Attack/Release/Ratio; recall sheet se nepodařilo načíst.
- Builder `Tools/build_gear_2026_12_30f.py`, nápovědy ke všem 24 ovladačům, Data/hardware_db.json (neve.33609: plán → hotovo), testy v Tests.cpp (profilů 55 → 56, hledání „33609“ a „neve“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované, předchozí běhy 0 nových).
- Celý běh testů: 17608 kontrol OK, 0 selhalo (před: 16968); nápověda 740/740 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Chandler TG1, Focusrite ISA (19" verze), Kush Clariphonic, Shadow Hills; SSL 500 G Comp jen s čitelným recall sheetem; ladění čtení, až bude Mac připojený.

## 2026-12-30 10:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Universal Audio 2-610 (`ua.2610`, 2kanálový elektronkový předzesilovač, 19" 2U, 20 ovladačů): na kanál Input Select (Mic / Line / Hi-Z), Gain (po 5 dB), Level (čísla nejsou dB), −15 dB Pad, Polarity (IN ø / OUT ø), Low EQ Frequency 70 / 100 / 200, Low EQ Boost/Cut a High EQ Boost/Cut (11 poloh −9 … +9 dB), High EQ Frequency 4.5K / 7K / 10K, +48 V. Zdroj: manuál Model 2-610 Rev. 1.2/WS (© 2007 Universal Audio), s. 1–5, kopie cf3.zzounds.com/media/2-610-manual-4274585670d809dcc49c7026bda3c532.pdf. Polohy Gain (−10 … +10) a stupnice Level jen z textové vrstvy obrázku, volba impedance Mic/Hi-Z, typy přepínačů → openQuestions; Power se neukládá.
- **Behringer PX3000:** oficiální Quick Start Guide V 6.0 (cdn.mediavalet.com, Music Tribe) popisuje jen režimy NORMAL / HALF-NORMAL / THRU, žádný přepínač ani jiný ovladač → bez ovladačů, poznámka v Data/hardware_db.json.
- Builder `Tools/build_gear_2026_12_30e.py`, nápovědy ke všem 20 ovladačům, testy v Tests.cpp (profilů 54 → 55, předzesilovačů 8 → 9, EQ polohy, hledání „2-610“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované, předchozí běhy 0 nových).
- Celý běh testů: 16968 kontrol OK, 0 selhalo (před: 16505); nápověda 716/716 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: UA SOLO/610 (manuál mcgill.ca / gear4music), BAX EQ (jen s čitelným Front Panel PDF), SSL 500 G Comp; ladění čtení, až bude Mac připojený.

## 2026-12-30 08:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** SPL Iron (`spl.iron`, Model 1520 / 1524, stereo elektronkový mastering kompresor, 19" **4U**, 27 ovladačů): na kanál Input (6 kroků po 2 dB) + přepínač −/0/+, Threshold (aretace, 41 kroků), Tube Bias Low/Mid/High, Attack a Release (6 kroků Fast → Slow), Rectifier (GE 1mF, GE 2mF, LED 3.3mF, Si 330nF, Ge 220nF, Ge/Si 100nF), Side Chain EQ (Off, 1–4, EXT), Output + přepínač −/0/+, VU Switch (GR / VU 0 / VU +10), oranžový spínač kanálu; společné Auto Bypass Interval, AirBass / Bypass / Tape Roll-Off, Link. Zdroj: IRON Manual Version 1.2 – 11/2015 (SPL electronics GmbH), s. 12–20, kopie r2.gear4music.com/media/26/263670/download_263670.pdf. Opraveno v Data/hardware_db.json: Iron je 4U (Specifications s. 20), ne 2U. Popisky stupnic jen v obrázku, počet kroků Output, „Position 3-5“ u SC EQ, společné/oddělené Interval a AirBass, typ přepínačů → openQuestions.
- **Zkoumáno a odloženo:** Dangerous BAX EQ – manuál v4 (duben 2013) i stránka výrobce mají kmitočty a rozsahy jen v obrázku panelu → bez čitelných hodnot nebráno (příště „BAX EQ Front Panel (PDF)“ z dangerousmusic.com/bax-eq-downloads, pokud půjde přečíst).
- Builder `Tools/build_gear_2026_12_30d.py`, nápovědy ke všem 27 ovladačům, testy v Tests.cpp (profilů 53 → 54, Rectifier/SC EQ texty, hledání „iron“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (domény blokované, předchozí běhy 0 nových).
- Celý běh testů: 16505 kontrol OK, 0 selhalo (před: 15695); nápověda 696/696 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: UA 2-610 / SOLO/610 (ua.610b), Behringer PX3000 ovladače, BAX EQ (jen s čitelným Front Panel PDF); ladění čtení, až bude Mac připojený.

## 2026-12-30 06:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Warm Audio WA273-EQ (`warmaudio.wa273eq`, 2kanálový předzesilovač + EQ ve stylu 1073, 32 ovladačů): na kanál +48V, Polarity, Tone (transformátor 1:2 → 1:4, 1200 / 300 Ω), Line, Insert, Instrument, Input (červený, 22 poloh, celkem 80 dB), HI Pass 50/80/160/300 Hz (18 dB/okt), Low 35/60/110/220 Hz ±16 dB, Mid 360/700/1600/3200/4800/7200 Hz ±18 dB (pevné Q), High 10/12/16 kHz ±16 dB, EQ (in), Output. Zdroj: manuál WA273-EQ (© 2018 Warm Audio LLC), Technical Specs s. 3–5, Specifications s. 9, kopie www.musicalstore2005.com/strumenti_accessori/warm-audio-wa273eq.pdf. dB kroků zisku, rozsah Output, výška v U, poloha OFF voličů, soustřednost knobů EQ, rozpor impedance (600/150 × 300/1200 Ω) → openQuestions.
- Jednokanálový WA73-EQ: oficiální manuál se nepodařilo najít (odkaz gear4music byl EQP-WA) → zůstává v plánu.
- Builder `Tools/build_gear_2026_12_30c.py`, nápovědy ke všem 32 ovladačům, Data/hardware_db.json (nový záznam warmaudio.wa273eq), testy v Tests.cpp (profilů 52 → 53, předzesilovačů 7 → 8, kmitočty Mid/High, hledání „wa273“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 15695 kontrol OK, 0 selhalo (před: 14590); nápověda 669/669 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: UA 610-B, Dangerous BAX EQ, SPL Iron, WA73-EQ (až bude manuál); ladění čtení, až bude Mac připojený.

## 2026-12-30 04:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** SPL Passeq Model 2595 (`spl.passeq`, 2kanálový pasivní EQ, 19" 4U, 29 ovladačů): na kanál 3 útlumová pásma (LF-LMF Cut 30 Hz – 1k9, max −22 dB; MF-MHF Cut 1k – 8k6, −11,5 dB; MHF-HF Cut 580 Hz – 19k5, −14,5 dB) a 3 zdvihová (LF Boost 10–550 Hz, +17 dB; LMF-MHF Boost 220 Hz – 4k8, +10 dB; HF Boost 5k – 20k, +12,5 dB), každé s voličem 12 kmitočtů a knobem Boost/Cut; HF Boost Q (0,1–1,0); podsvícený spínač On (bypass) na kanál; Output (ALPS Big Blue, 41 kroků, „over both channels“). Zdroj: manuál Version 1.0 – 7/2006 (© 2008 SPL electronics GmbH), EN s. 6–15, 25, kopie www.musicalstore2005.com/strumenti_accessori/spl-passeq.pdf. Popisky panelu jen v obrázku; rozpor tabulky s. 12–13 × text s. 15 (MHF-HF Cut), přiřazení +12,5 dB, směr Q, společný/oddělený Output, stupňování Boost/Cut → openQuestions.
- Builder `Tools/build_gear_2026_12_30b.py`, nápovědy ke všem 29 ovladačům, Data/hardware_db.json (spl.passeq: plán → hotovo), testy v Tests.cpp (profilů 51 → 52, kmitočty 12 poloh, hledání „passeq“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 14590 kontrol OK, 0 selhalo (před: 13672); nápověda 637/637 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Warm Audio WA73-EQ, UA 610-B, Dangerous BAX EQ, SPL Iron (z plánu v hardware_db); ladění čtení, až bude Mac připojený.

## 2026-12-30 02:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Warm Audio BUS-COMP (`warmaudio.buscomp`, 2kanálový stereo VCA bus kompresor, jedna sada ovladačů, 9 ovladačů): THRESHOLD (stupnice −20 … +20), ATTACK - mS (příklady 0,1 / 3–4 / 30 ms), RATIO (např. 3:1), RELEASE - S (příklad 0,3 s, na stupnici Auto), HPF-Hz (stupňový: OFF, 30, 60, 105, 125, 185 Hz – ověřeno s. 6 a 10), MAKE-UP (stupnice 0 … +20), COMPRESSOR (ENGAGE / bypass), EXTERNAL SIDE-CHAIN, ENGAGE TRANSFORMERS (CineMag). Zdroj: manuál Warm Audio BUS-COMP (verze/datum neuvedeny), EN s. 4–7 a 10, kopie cf3.zzounds.com/media/Product_Manual-0192ef03ee9dc6c71b1223402192b3dd.pdf. Úplné hodnoty Ratio/Release/Attack (jen v obrázku panelu), výška v U a typ spínačů → openQuestions; POWER a metr se neukládají.
- Builder `Tools/build_gear_2026_12_30a.py`, nápovědy ke všem 9 ovladačům, Data/hardware_db.json (warmaudio.bus: plán → hotovo), testy v Tests.cpp (profilů 50 → 51, hledání „bus-comp“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 13672 kontrol OK, 0 selhalo (před: 13566); nápověda 608/608 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SPL Passeq, Warm Audio WA73-EQ, UA 610-B, Dangerous BAX EQ (z plánu v hardware_db); ladění čtení, až bude Mac připojený.

## 2026-12-29 23:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** elysia xpressor 19" (`elysia.xpressor.1u`, stereo kompresor, jedna sada ovladačů pro oba kanály, 12 ovladačů): Thresh, Attack (čas do 10 dB GR), Release, Ratio (i záporné poměry), Hit It! (hardwarový bypass, GR metr aktivní), Warm (slew-rate výstupu), Log Rel, Auto Fast, SCF (low-cut v sidechainu), GRL (vždy aktivní), Gain, Mix (dry/wet). Zdroj: xpressor manual Version 1.2 (© 2015 elysia GmbH), EN s. 4–13, kopie r2.gear4music.com/media/37/374099/download_374099.pdf. Číselné rozsahy (jen v obrázku panelu), výška v U a typ spínačů Log Rel / Auto Fast → openQuestions; externí sidechain = jack v EXT 1 (neukládá se).
- Builder `Tools/build_gear_2026_12_29m.py`, nápovědy ke všem 12 ovladačům, záznam v Data/hardware_db.json, testy v Tests.cpp (profilů 49 → 50, hledání „xpressor“ = 19" + 500).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: nezkoušeno (předchozí běhy 0 nových, domény blokované).
- Celý běh testů: 13566 kontrol OK, 0 selhalo (před: 13392); nápověda 599/599 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: 73JR (I) / HA73, Golden Age Premier (další modely), SSL 500 G Comp a Portico II Channel jen s čitelným oficiálním zdrojem; ladění čtení, až bude Mac připojený.

## 2026-12-29 21:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** elysia alpha compressor (`elysia.alpha`, stereo / M/S, 19" **3U**, 45 ovladačů): na kanál Threshold (rozsah 33 dB), Attack 0,01–150 ms, Release 60 ms – 1k8, Ratio (kalibrováno při 6 dB GR), Auto Fast (Attack), Auto Fast (Release), Feed Forward, Niveau filtr (EQ On, EQ Freq 20 Hz – 2 kHz, x10 → 200 Hz – 20 kHz, EQ Gain Lo/Hi), sidechain filtr (SC On, SC Freq, SC Gain LP/HP), Mix (Dir/Com), Direct, Compressed, Gain 0–12 dB, Transformer, Soft Clip + Soft Clip On; společné M/S Mode, Active (hardwarový bypass), Channel Link. Zdroj: anglický User Manual (© 2006 elysia GmbH), s. 2–30 a 35, kopie manualsdir.com/manuals/674349. Opraveno v Data/hardware_db.json: alpha je 3U (Technical Data s. 35), ne 2U. Pořadí čísel stupnic (textová vrstva), krajní hodnoty Threshold/Ratio/Soft Clip, typ spínačů, titulní strana → openQuestions.
- Builder `Tools/build_gear_2026_12_29l.py`, nápovědy ke všem 45 ovladačům, testy v Tests.cpp (profilů 48 → 49, hledání „alpha compressor“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 13392 kontrol OK, 0 selhalo (před: 11271); nápověda 587/587 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: 73JR (I) / HA73, Golden Age Premier (další modely), SSL 500 G Comp a Portico II Channel jen s čitelným oficiálním zdrojem; ladění čtení, až bude Mac připojený.

## 2026-12-29 19:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** elysia museq (`elysia.museq`, stereo EQ, 19" 2U, 44 ovladačů): na kanál 5 pásem – Low (shelf / Low Cut s rezonancí, 9–200 Hz), Bottom (peak 18–400 Hz), Middle (peak 150 Hz – 3,5 kHz), Top (peak 700 Hz – 16 kHz), High (shelf / High Cut s rezonancí, 1,8–35 kHz); Gain každého pásma 0–15 dB (zdvih, s Cut Gain útlum), Narrow Q (Q 0,5 / 1,3) u peak pásem, Low Cut / High Cut, Left / Right (hardwarový bypass), Warm. Potenciometry 23 kroků. Zdroj: museq User Manual (© 2009 elysia GmbH), s. 6–14, kopie barryrudolph.com/recall/manuals/elysiamuseq.pdf. Pořadí hodnot na stupnicích, Warm 1× nebo 2×, rozsah rezonance, typ spínačů → openQuestions. Link manuál neuvádí → v profilu není.
- Builder `Tools/build_gear_2026_12_29k.py`, nápovědy ke všem 44 ovladačům, Data/hardware_db.json (elysia.museq: plán → hotovo), testy v Tests.cpp (profilů 47 → 48, hledání „museq“).
- **Odloženo:** elysia alpha compressor – německý manuál (thomann, © 2006) čitelný doslovně jen s. 6–18; výška v U, technická data a spínač Soft Clip On neověřeny, rozsahy x10/EQ si odporují (s. 6 × s. 17) → nebráno, příště anglický manuál.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 11271 kontrol OK, 0 selhalo (před: 9240); nápověda 542/542 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: elysia alpha compressor (anglický manuál), 73JR (I) / HA73; ladění čtení, až bude Mac připojený.

## 2026-12-29 17:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** elysia mpressor 19" (`elysia.mpressor.2u`, stereo, 2U, 31 ovladačů): na kanál Threshold (rozsah 34 dB, stupnice +16 … −18 dB), Attack 0,01–150 ms, Release od 5 ms, Ratio (i záporné), Niveau Filter (EQ Gain ±6 dB Lo/Hi, EQ Freq 26 Hz – 2,2 kHz, x10 → 260 Hz – 22 kHz, On), GR Limit 0–21 dB + On, Gain 0–20 dB, SC Extern, Auto Fast, Anti Log, Left/Right (hardwarový bypass); společný Link. Zdroj: mpressor User Manual Version 1.3 (© 2007 elysia GmbH), s. 6–24, kopie cdn.shopify.com/s/files/1/2422/2859/files/manual_mpressor_v1.3.pdf. Směr stupnic, jednotky Release nad 930 ms, typ spínačů a rozpor „500 kHz“ (s. 23) → openQuestions. Opraveno v Data/hardware_db.json: 19" verze je 2U (ne 1U).
- Builder `Tools/build_gear_2026_12_29j.py`, nápovědy ke všem 31 ovladačům, testy v Tests.cpp (profilů 46 → 47, hledání „elysia mpressor“).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 9240 kontrol OK, 0 selhalo (před: 8211); nápověda 498/498 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: 73JR (I) / HA73, elysia alpha compressor, museq; SSL 500 G Comp a Portico II Channel jen s čitelným oficiálním zdrojem; ladění čtení, až bude Mac připojený.

## 2026-12-29 15:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - elysia karacter 19" (`elysia.karacter.1u`, stereo, 16 ovladačů): 2× Drive (Warp 0–11), Color (dub / flat / shred), Gain (střed = 0), Mix (dry–wet), FET Shred (LED), Turbo Boost, On; Stereo Link, M/S Mode. Zdroj: karacter User Manual Version 1.0 (© 2016 elysia GmbH), EN s. 4–5, 7, 13, kopie r2.gear4music.com/media/37/375503/download_375503.pdf. Výšku v U manuál neuvádí (kresba 1U), potisk Gain/Mix nejasný → openQuestions.
  - Heritage Audio 73 JR II (`heritage.73jr2`, 500 series, 9 ovladačů): INPUT GAIN 30–80 dB po 5 dB, +48V, PAD 20 dB, 300Ω (1200/300 Ω), LINE, Ø, HPF zap., HPF FREQ (jen poloha – manuál si odporuje: 20–220 Hz × −3 dB na 82 Hz), OUTPUT ATTENUATOR 0…∞. Zdroj: manuál Rev. 1.0 (August 2022), s. 3, 4, 7, 8, kopie manuals.plus. Poloha „Off“ na voliči zisku neuvedena → v profilu chybí (openQuestions).
  - Builder `Tools/build_gear_2026_12_29i.py`, nápovědy ke všem 25 novým ovladačům, záznamy v Data/hardware_db.json (elysia.karacter, heritage.73jr), testy v Tests.cpp (profilů 44 → 46, předzesilovačů 6 → 7, zápis poloh zisku 73 JR II).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 8211 kontrol OK, 0 selhalo (před: 7811); nápověda 467/467 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: 73JR (I) / HA73, elysia mpressor 1U, alpha, museq; SSL 500 G Comp a Portico II Channel jen s čitelným oficiálním zdrojem; ladění čtení, až bude Mac připojený.

## 2026-12-29 13:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** AMS Neve 1073N (`amsneve.1073n`, modul 45 × 222 mm do racku 3U / 5U, 10 ovladačů): MIC / LINE GAIN (MIC +20…+80 dB, LINE −10…+20 dB po 5 dB), HF 12 kHz ±16 dB, MF 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz ±18 dB, LF 35 / 60 / 110 / 220 Hz ±16 dB, HPF 50 / 80 / 160 / 300 Hz (18 dB/okt), EQL, Ø, OUTPUT LEVEL (vpravo = jednotkový zisk, uprostřed −20 dB). Zdroj: 1073N Channel Amplifier User Manual 527-404 Issue 1.4 (© 2016), ams-neve.com/wp-content/uploads/2021/08/1073n_user_manual_issue_1_4.pdf. Pořadí poloh voliče zisku, polohy OFF (manuál je neuvádí) a umístění OUTPUT LEVEL → openQuestions. Builder `Tools/build_gear_2026_12_29h.py`, nápovědy ke všem 10 ovladačům, záznam v Data/hardware_db.json, testy v Tests.cpp (hledání „neve“ 5 → 6, „1073“ 3 → 4, předzesilovačů 5 → 6); profilů 43 → 44.
- **Odloženo:** Kush Clariphonic – oficiální manuál thehouseofkush.com popisuje plugin, ne hardware → nebráno. Shadow Hills Mastering Compressor – hardwarový manuál nenalezen (media.uaudio.com = plugin UAD; „compressor-manual-v7.pdf“ na vintageking.com je ve skutečnosti Dangerous Music COMPRESSOR) → nebráno.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových (api.openverse.org 403 od proxy).
- Celý běh testů: 7811 kontrol OK, 0 selhalo (před: 7678); nápověda 442/442 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL 500 G Comp a Portico II Channel s čitelným oficiálním PDF, Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2026-12-29 11:16 – naplánovaný běh
- **Nový patchbay:** Behringer ULTRAPATCH PRO PX3000 (`behringer.px3000`, 48 jacků TRS, 24 kanálů A/B), režimy Normal / Half Normal / Thru přepínačem každého kanálu na horní straně. Zdroj: Behringer Product Information Document (© MUSIC Group 2016, kopie fullcompass.com/common/files/40151-PX3000DataSheet.pdf) + Quick Start Guide (kopie manuals.plus). Která řada je A/B a výška v U → openQuestions. Builder `Tools/build_gear_2026_12_29g.py`, testy v Tests.cpp (uložení/obnova režimů a popisků, prohlížeč: 4 patchbaye); profilů 42 → 43. Ovladače nemá (jen režimy kanálů), nápověda tedy beze změny.
- **Odloženo:** SSL 500 G Series Bus Compressor – oficiální User Guide V2.0 (červen 2020) má hodnoty jen v obrázku panelu, text bez rozsahů a poloh → nebráno. Rupert Neve Portico II Channel – rupertneve.com přesměrovává na squarespace, fetch neschválen.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 7678 kontrol OK, 0 selhalo (před: 7673); nápověda 432/432 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL 500 G Comp jen s čitelnými hodnotami (jiný oficiální zdroj), Portico II Channel/543/5043 s dostupným PDF; ladění čtení, až bude Mac připojený.

## 2026-12-29 09:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Warm Audio WA-1B (`warmaudio.wa1b`, tube-opto kompresor, 10 ovladačů): THRESHOLD Off…−40 dBu, RATIO 2:1…10:1, ATTACK 0,5–300 ms, RELEASE 0,05–10 s, GAIN Off…+30 dBu, ATTACK/RELEASE FIXED (1 ms / 50 ms) / MANUAL / COMBINED, METER INPUT/COMPRESSION/OUTPUT, SIDECHAIN BUS OFF/BUS 1/BUS 2 (polohy ze stránky výrobce), METER CAL, ON/BYPASS. Zdroj: WA-1B User Manual (Warm Audio, © 2023), s. 4–7, kopie cf3.zzounds.com/media/WA-1B-Manual-2023_Web-1-….pdf + warmaudio.com/wa-1b. Výška v U, typ voličů, směr stupnic a novější manuál (June 2025, nepřečten) → openQuestions. Builder `Tools/build_gear_2026_12_29f.py`, nápovědy ke všem 10 ovladačům, testy v Tests.cpp; profilů 41 → 42.
- **Odloženo:** RND Portico 543 – manuál Rev B2 (kopie adorama.com) má poškozenou textovou vrstvu, čísla rozsahů nečitelná. RND Portico 5043 – oficiální PDF na rupertneve.com přesměrovává na squarespace, fetch odmítnut (chybí schválení).
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 7673 kontrol OK, 0 selhalo (před: 7540); nápověda 432/432 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Portico 543/5043 s čitelným oficiálním PDF, Kush/Shadow Hills jen s hardwarovým manuálem, WA-1B ověřit proti manuálu 2025; ladění čtení, až bude Mac připojený.

## 2026-12-29 07:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** API 529 Stereo Compressor (`api.529`, 500 series, 2 sloty, 11 ovladačů): THRESHOLD +10…−20 dB, RATIO 1,5:1…∞:1, ATTACK 1–50 ms, RELEASE 0,05–4 s, GAIN 0…+24 dB (vše 31 zarážek), MAKE UP MANUAL/AUTO, TYPE NEW/OLD, KNEE HARD/MED/SOFT, THRUST LOUD/MED/NORM, METER OUTPUT/INPUT, IN/BYP. Zdroj: Operator's Manual V1.5 (API, 2018), kopie bhphotovideo.com/lit_files/1233875.pdf. Směr stupnic, poloha páček, rozpor THRUST (s. 8 × s. 9) → openQuestions. Builder `Tools/build_gear_2026_12_29e.py`, nápovědy ke všem 11 ovladačům, testy v Tests.cpp; profilů 40 → 41.
- **Odloženo:** API 525 – oficiální brožura br525.pdf nemá polohy ani rozsahy (jen 2:1/20:1 a 4 doběhy bez přiřazení k přepínačům). Pultec BANDWIDTH/IN-OUT – nalezen jen manuál Manley Enhanced EQP1-A (jiný výrobce), nebrán.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 7540 kontrol OK, 0 selhalo (před: 7382); nápověda 422/422 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 525 jen s operator's manualem, Kush/Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2026-12-29 05:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - API 527A (`api.527a`, 500 series, 11 ovladačů): THRESHOLD +10…−20 dB, RATIO 1:1…∞:1, ATTACK 1–25 ms, RELEASE 0,3–3 s (soustředně s ATTACK), OUT −∞…+10 dB (vše 31 zarážek), TYPE NEW/OLD, KNEE HARD/SOFT, THRUST IN/OUT, LINK, METER GR/OUT, IN/BYP (OUT/IN/BYP). Zdroj: Operator's Manual v20-07-13, apiaudio.com/docs/manuals/527A_user_20-07-13.pdf. Směr stupnic, poloha páček a rozmístění → openQuestions.
  - SSL Fusion (`ssl.fusion`, 19" 2U, 21 ovladačů): INPUT/OUTPUT TRIM ±12 dB, HPF OFF/30/40/50 Hz, Vintage Drive (DRIVE 1–11, DENSITY MIN–MAX, IN), Violet EQ (LOW 30/50/70/90 Hz ±9 dB, HIGH 8/12/16/20 kHz ±9 dB, IN), HF Compressor (THRESHOLD, X-OVER/WET-DRY, OUT/IN/LMC), Stereo Image (WIDTH, SPACE, IN), TRANSFORMER, INSERT (OUT/STEREO/M-S), PRE EQ, BYPASS (OFF/BYPASS/POST TRIM). Zdroj: SSL Fusion User Guide (leden 2021), kopie fullcompass.com/common/files/86617-FUSIONSSLUserGuide.pdf. Rozsahy THRESHOLD, X-OVER, WIDTH, SPACE guide neuvádí → ukládá se poloha.
  - Builder `Tools/build_gear_2026_12_29d.py`, nápovědy ke všem 32 novým ovladačům, testy v Tests.cpp; profilů 38 → 40.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 7382 kontrol OK, 0 selhalo (před: 6728); nápověda 411/411 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 529 / 525, Pultec BANDWIDTH/IN-OUT, Kush/Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2026-12-29 03:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - AMS Neve 1073SPX (`amsneve.1073spx`, 1U, 17 ovladačů): FRONT, +48V, Lo-Z, DI −20, LIFT, GAIN (LINE −20…+10, OFF, MIC −20…−80 po 5 dB, 2× OFF), EQ, HF 12 kHz ±16 dB, MID 0,36–7,2 kHz/OFF ±18 dB, LOW 35–220 Hz/OFF ±16 dB, HPF 50/80/160/300 Hz/OFF, Ø, PRE, INS, O/P LEVEL −∞…+5 dB. Zdroj: User Manual Issue 1.2, ams-neve.com/wp-content/uploads/2026/06/1073SPX_1.2_User_Manual.pdf. Pořadí druhého OFF, soustředné ovladače a rozpor rozsahů zisku (s. 8 × s. 15) → openQuestions.
  - SSL XLogic G Series Compressor (`ssl.xlogic.gcomp`, 1U, 9 ovladačů): THRESHOLD −15…+15, ATTACK .1–30 ms, RATIO 2/4/10, RELEASE .1–1.2 s/Auto, MAKE-UP −5…+15, IN, EXT SIDE-CHAIN, AUTOFADE + RATE 1–60 s. Zdroj: Owner's Manual 82S6XL051A Rev. 0A (2005), solidstatelogic.com/…/XLogic_G-Comp.pdf. Pořadí poloh přepínačů z textu nejde ověřit (v profilu vzestupně); HPF manuál nemá.
  - Builder `Tools/build_gear_2026_12_29c.py`, nápovědy ke všem 26 novým ovladačům, testy v Tests.cpp; profilů 36 → 38, hledání „neve“ 4 → 5, předzesilovačů 4 → 5.
- Neutrik NYS-SPP-L1: doplněn oficiální list neutrik.com (výrobně „Half Normalled bottom row“, mění se otočením desky; jaký režim vznikne otočením, výrobce slovy neuvádí). Samson S-patch Plus a patchbaye: ovladače = režimy kanálů (už v profilu), nic dalšího k doplnění.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 6728 kontrol OK, 0 selhalo (před: 6280); nápověda 379/379 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL Fusion, Pultec BANDWIDTH/IN-OUT, Kush/Shadow Hills jen s hardwarovým manuálem; ladění čtení, až bude Mac připojený.

## 2026-12-29 01:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Pultec EQP-1A (`pultec.eqp1a`, 7 ovladačů): LOW FREQUENCY 20/30/60/100 CPS, LOW BOOST 0–13,5 dB, LOW ATTEN 0–17,5 dB, HIGH FREQUENCY 3/4/5/8/10/12/16 KCS, HIGH BOOST 0–18 dB, ATTEN SEL 5/10/20 KCS, HIGH ATTEN 0–16 dB. Zdroj: Pulse Techniques, pulsetechniques.com/products/eqp-1a (Specifications). BANDWIDTH, IN/OUT a vypínač zdroj nepopisuje → v profilu chybí (openQuestions). Manuál Manley Enhanced EQP1-A (jiný výrobce, jiné rozsahy) nebrán.
- **Nový patchbay:** dbx PB-48 (`dbx.pb48`, 2 × 24 jacků, režimy Half-Normalled (z výroby) / De-Normalled – otočením desky uvnitř, bez přepínače). Zdroj: návod dbx 18-2128-B (1996), kopie ccslightsound.com.au/assets/brochures/DBX-PB48.pdf. Farnell „PB48“ datasheet je ve skutečnosti ART P48 – nebrán.
- Builder `Tools/build_gear_2026_12_29b.py`, nápovědy ke všem 7 novým ovladačům, testy v Tests.cpp (zápis hodnot, uložení/obnova režimu patchbaye, prohlížeč: 3 patchbaye); profilů 34 → 36.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 6280 kontrol OK, 0 selhalo (před: 6201); nápověda 353/353 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Neve 1073 (rack), Pultec BANDWIDTH/IN-OUT z návodu Pulse Techniques (pokud se najde), Manley Vari-Mu doplnit?, Samson S-patch Plus ovladače; ladění čtení, až bude Mac připojený.

## 2026-12-28 23:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Lindell Audio 7X-500 mono (`lindell.7x500`, 8 ovladačů): Input Level, Comp Mix, Output Level (Gain MakeUp), Attack 2 ms / 0,5 ms / 20 µs, Release 0,7 s / 80 ms / 50 ms, Ratio 100:1 / 12:1 / 4:1, SC HPF 300 Hz / 100 Hz / Off, Comp In. Zdroj: 7X-500 User Manual Rev.1 (2012-07-05), r2.gear4music.com/media/24/243539/download_243539.pdf. Číselné rozsahy knobů a typ/pořadí poloh přepínačů manuál neuvádí → openQuestions, ukládá se poloha. Neoficiální kopie (manuals.plus) se s manuálem rozchází – nebrána. Builder `Tools/build_gear_2026_12_29.py`, nápovědy ke všem 8 ovladačům, testy v Tests.cpp; profilů 33 → 34.
- **Odloženo:** Kush Clariphonic – oficiální stránka thehouseofkush.com popisuje jen plugin Mk3, ne hardware. Shadow Hills Mastering Compressor – nalezen jen manuál pluginu (UA) a cizí PDF (Dangerous Music Compressor), hardwarový manuál ne.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 6201 kontrol OK, 0 selhalo (před: 6109); nápověda 346/346 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Neve 1073 (rack), dbx PB48, Pultec EQP-1A, SSL G Comp jen s oficiálním zdrojem hodnot; ladění čtení, až bude Mac připojený.

## 2026-12-28 21:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** elysia mpressor 500 (`elysia.mpressor500`, 10 ovladačů): Thresh, Attack, Release, Ratio (i záporné poměry), GRL, Gain, Auto Fast, Anti Log, THD Boost, Hit It!. Zdroj: mpressor 500 User Manual v1.1 (2019), s. 4–11 (fullcompass.com/common/files/62573-Mpressor500UserManual.pdf). Čísla stupnic jsou jen v kresbě panelu bez přiřazení ke knobům → ukládá se poloha. Builder `Tools/build_gear_2026_12_28g.py`, nápovědy ke všem 10 ovladačům, test v Tests.cpp; profilů 32 → 33.
- **Odloženo:** SSL 500 G Comp – oficiální user guide V2.0 neuvádí žádné rozsahy ani polohy (Threshold, Attack, Release, Ratio, HPF), jen typy ovladačů; hodnoty z obchodů nebrány. Behringer PX3000 – QSG nepopisuje žádný nastavitelný ovladač (režim NORMAL/HALF NORMAL/THRU bez přepínače) → nic k uložení.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0). Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 6109 kontrol OK, 0 selhalo (před: 5985); nápověda 338/338 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: Lindell 7X-500 (mono), Shadow Hills, Kush, Neve 1073 500; SSL G Comp jen s oficiálním zdrojem hodnot; ladění čtení, až bude Mac připojený.

## 2026-12-28 21:14 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - Lindell Audio 77X-500 (`lindell.77x500`, stereo, 2 sloty, 10 ovladačů): Input Level, Output Level, Comp Mix, Output Fine Trim, Attack (20–800 µs), Release (50 ms–1,1 s), Ratio 4:1 / 12:1 / 100:1, Side Chain HPF OFF / 100 / 200 Hz, LINK, Comp In. Zdroj: 77X-500 User Manual Rev.1 (2015-05-02), adorama.com/col/productManuals/LN77X500.pdf. Číselné rozsahy knobů a pořadí poloh manuál neuvádí → ukládá se poloha. Mono 7X-500 dál plán.
  - Rupert Neve Designs Portico II Master Buss Processor (`rupertneve.portico2.mbp`, 34 ovladačů): 2× Threshold (−30…+20 dBu), Ratio (1,1:1…LIMIT), Attack, Release, Gain (−6…+20 dB), Blend (0–100 %), Texture, Limit, Comp In, FF/FB, S/C 250 Hz, RMS, Peak, Silk (OFF/Red/Blue); Width, Depth, Width EQ, Depth EQ, SFE→COMP, LINK. Zdroj: User Guide Rev-H, adorama.com/col/productManuals/RNDP2MB.pdf. Manuál si odporuje (attack 75 vs 80 ms, release 2,2 vs 3 s, ratio 20:1 vs 40:1) → zapsáno v openQuestions, ukládá se poloha.
  - Nápovědy ke všem 44 novým ovladačům; builder `Tools/build_gear_2026_12_28f.py`; testy zápisu hodnot v Tests.cpp; počet profilů 30 → 32; test hledání „neve“ 3 → 4.
- **SSL G bus compressor 500 nehotový:** oficiální user guide (solidstatelogic.com) neuvádí polohy ATTACK/RATIO/RELEASE/HPF ani rozsahy; obrázek panelu nešel přečíst (doména z cloudu blokovaná). Hodnoty z e-shopů nebrány.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 5985 kontrol OK, 0 selhalo (před: 4625); nápověda 328/328 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL bus comp (potřeba stránka/recall sheet výrobce s polohami), elysia mpressor, Kush, Shadow Hills, patchbaye; ladění čtení, až bude Mac připojený.

## 2026-12-28 19:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - API 550A (`api.550a`, 10 ovladačů): HF 2,5–20 kHz, MF 200 Hz–5 kHz, LF 30–400 Hz (po 7 polohách), krokový zisk ±2/4/6/9/12 dB, PEAK/SHELF u LF a HF, FILTER (band-pass 50 Hz–15 kHz), IN. Zdroj: oficiální stránka apiaudio.com/product/550a-discrete-3-band-eq/ (Specifications) + brožura br550a.pdf. Střed 0 dB odvozen z rozsahu (openQuestions); recall sheet API se nepodařilo přečíst (schválení nepotvrzeno).
  - Golden Age Project PRE-73 Premier (`goldenage.pre73premier`, 10 ovladačů): MIC/LINE, DI, 48 V, LOW-Z, PHASE, OUTPUT PAD (~14 dB), HIGH PASS (HP1 ~80 Hz / OFF / HP2 ~200 Hz, 6 dB/okt), AIR (3 / 6 dB na 30 kHz, střed OFF), GAIN 20–80 dB, OUTPUT. Zdroj: owner's manual (adorama.com/col/productManuals/GAPRE73PREMR.pdf). Kroky GAIN, rozsah OUTPUT a rozměr panelu manuál neuvádí → ukládá se poloha.
  - Nápovědy ke všem 20 novým ovladačům; buildery `Tools/build_gear_2026_12_28d.py` a `..._28e.py`; testy zápisu hodnot v Tests.cpp; počet profilů 28 → 30, předzesilovačů 3 → 4.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Celý běh testů: 4625 kontrol OK, 0 selhalo (před: 4356); nápověda 284/284 ovladačů.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: API 550A recall sheet (polohy), elysia mpressor, Lindell 7X-500, Portico II, patchbaye – podle toho, co půjde číst; ladění čtení, až bude Mac připojený.

## 2026-12-28 17:16 – naplánovaný běh
- **Nic nového nepřidáno:** čtení oficiálního manuálu Rupert Neve Portico II Master Buss (rupertneve.com) znovu zablokovalo schvalování (žádost o povolení nikdo nepotvrdil). Neobcházel jsem to; bez manuálu nic nevymýšlím.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Kód ani data se nezměnily → testy nespouštěny (poslední měření na stejném kódu: 4356 OK, 0 selhalo, běh 16:16).
- Další běh: má smysl až s povoleným čtením webu (manuály) nebo připojeným Macem.

## 2026-12-28 16:16 – naplánovaný běh
- **Nic nového nepřidáno:** čtení manuálů z webu (elysia mpressor 500 – manuals.online/manualshive, dbx PB48 – manualsdir) v tomto běhu zablokoval automatický režim. Neobcházel jsem to jinou cestou; bez manuálu nic nevymýšlím.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Fotky z internetu: fetch_open_photos 0 nových.
- Kontrola main (b76a4b9): celý běh testů 4356 kontrol OK, 0 selhalo; nápověda 264/264 ovladačů; umělá sada 761/910, 1 špatně → beze změny.
- Další běh: elysia mpressor 500, dbx PB48, Lindell 7X-500, Portico II – jen pokud půjde číst manuály; jinak ladění čtení, až bude Mac připojený.

## 2026-12-28 13:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - AMS Neve 1073LB EQ (`amsneve.1073lbeq`, 7 ovladačů): HPF 50/80/160/300 Hz (18 dB/okt), HF shelving ±16 dB pevně 12 kHz, MID 0,36–7,2 kHz ±18 dB, LF 35/60/110/220 Hz ±16 dB, EQ IN/OUT. Zdroj: 1073LB EQ User Manual Issue 3.1, s. 5 a 8. Soustředné ovladače jsou v kresbě rozložené pod sebe (openQuestions).
  - elysia xpressor 500 (`elysia.xpressor500`, 12 ovladačů): Threshold, Attack, Release, Ratio, SCF, GR Limit, Gain, Mix, Auto Fast, Log Rel, Warm, Hit It!. Zdroj: xpressor 500 manual v1.0, s. 4–11. Manuál neuvádí číselné rozsahy → ukládá se poloha.
  - Nápovědy ke všem 19 novým ovladačům; builder `Tools/build_gear_2026_12_28c.py`; testy zápisu hodnot v Tests.cpp; test hledání v knihovně („neve“, „1073“) upraven na nový počet.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 4356 kontrol OK, 0 selhalo (před: 4110); nápověda 264/264 ovladačů; profilů 28.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: elysia mpressor 500 a Lindell 7X-500 (manuály jinde než fullcompass/gear4music), patchbaye, Rupert Neve Portico II; ladění čtení, až bude Mac připojený.

## 2026-12-28 11:16 – naplánovaný běh
- **Nový přístroj (jen ruční zadání, z fotky se nečte – rozmístění neověřené):** Heritage Audio 73 EQ JR (`heritage.73eqjr`, 8 ovladačů): LINE INPUT GAIN (+6 až −20 dB), HIGH SHELF 10/12/16/20 kHz ±16 dB, MID PEAK 0,36/0,7/1,6/3,2/4,8/7,2 kHz ±18 dB, LOW SHELF 30/60/110/220 Hz ±16 dB, EQL. Zdroj: manuál Rev. 1.0 (2022), s. 4, 6, 7. HPF ani OFF polohy manuál neuvádí → nejsou v profilu. Builder `Tools/build_gear_2026_12_28b.py`, nápovědy ke všem 8 ovladačům, testy zápisu hodnot v Tests.cpp. Předzesilovač 73JR dál „plán“.
- **elysia mpressor 500 a Lindell 7X-500 nehotové:** čtení jejich manuálů (fullcompass.com, gear4music.com) zablokoval automatický režim – neobcházel jsem to jinou cestou.
- Mac: v této session nepřipojený → skutečné fotky neměřeny, algoritmus beze změny (rmcv-0.14.0).
- Fotky z internetu: fetch_open_photos 0 nových.
- Celý běh testů: 4110 kontrol OK, 0 selhalo (před: 4019); nápověda 245/245 ovladačů; profilů 26 (test počtu profilů upraven 25 → 26).
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: elysia mpressor / xpressor 500, Lindell 7X-500 (až půjde přečíst manuál), Neve 1073 500, patchbaye.

## 2026-12-28 10:54 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - elysia karacter 500 (`elysia.karacter.500`, 16 ovladačů): 2× Drive / Color / Gain / Mix, 2× FET Shred / Turbo Boost / On, M/S Mode, Stereo Link. Zdroj: elysia karacter 500 User Manual (EN s. 4–6). Manuál neuvádí potisk stupnic ani typ knobů → ukládá se poloha.
  - Manley Stereo Variable Mu (`manley.varimu`, 16 ovladačů): 2× IN/BYPASS, COMP/LIMIT, RECOVERY (0,2/0,4/0,6/4/8 s), THRESHOLD, OUTPUT, ATTACK (25–70 ms), INPUT (−8…+8 dB krokově), LINK, HP SC. Zdroj: Owner's Manual Rev 5.2, s. 5 a 13. Standardní verze (ne Mastering).
  - Nápovědy ke všem 32 novým ovladačům; builder `Tools/build_gear_2026_12_28.py`; testy zápisu hodnot v Tests.cpp; stav v `Data/hardware_db.json`.
- **Pultec EQP-1A odložen:** dostupné manuály (Manley EQP1-A, přepis originálu Pultec) neuvádějí polohy přepínačů CPS/KCS – nevymýšlím.
- Mac: složka ~/Downloads není v této session připojená → skutečné fotky nešly stáhnout, photoset neměřen (algoritmus beze změny, rmcv-0.14.0).
- Fotky z internetu: fetch_open_photos 0 nových (domény dál blokované).
- Celý běh testů: 4019 kontrol OK, 0 selhalo (main před: 3462 podle logu); nápověda 237/237 ovladačů; profilů 25.
- Čísla: umělá sada 761/910, 1 špatně → stejné. Skutečné fotky a rack: neměřeno (Mac), kód čtení nezměněn.
- Další běh: SSL bus comp / API 550A (najít oficiální hodnoty), Heritage 73JR, elysia mpressor; nebo ladění čtení, až bude Mac připojený.

## 2026-12-26 21:16 – naplánovaný běh
- **Nové přístroje (jen ruční zadání, z fotky se nečtou – rozmístění neověřené):**
  - AMS Neve 1084 (`amsneve.1084`, 12 ovladačů): zisk, HF 10/12/16 kHz ±16 dB, MID 0,36–7,2 kHz, Hi-Q, LF 35–220 Hz ±16 dB, HPF 45/70/160/360 Hz, LPF 6–18 kHz, EQL, Ø. Zdroj: AMS Neve 1073/1084 User Guide Issue 5.
  - API 550b (`api.550b`, 11 ovladačů): 4 pásma × kmitočet (7 poloh) + krokový zisk ±12 dB, peak/shelf u Low a High, IN. Zdroj: manuál API 550b.
  - Nápovědy pro všech 23 nových ovladačů v `Assets/control_help.json`; kresby a profily generuje `Tools/build_batch_1084_550b.py`; testy zápisu hodnot v Tests.cpp.
  - Otevřené: pořadí poloh přepínačů po otočení, počet kroků zisku 550b, čím se volí ±12/±18 dB u 1084 – v openQuestions profilů.
- Samson S-patch Plus: přepínače N/HN/T už jsou v profilu jako režimy patchbaye (24 kanálů) – další ovladače nepřidány, byly by zdvojené.
- Fotky z internetu: commons.wikimedia.org a api.openverse.org dál blokované proxy (403).
- Celý běh testů: 3462 kontrol OK, 0 selhalo (před: main 3131), nápověda 205/205 ovladačů.
- Čísla (před → po, beze změny algoritmu rmcv-0.14.0): umělá sada 761/910, 1 špatně → stejné; skutečné fotky 72/83, falešné 0, 385/672, 8 špatně → stejné; celý rack 5/5, 37/53, 1 špatně → stejné.
- Další běh: vzít další položky „plán“ z `Data/hardware_db.json` (Pultec EQP-1A, Manley Vari-Mu, Heritage 73JR…), nebo ladění čtení (xmax/xfilter čelo).

## 2026-12-26 22:20 – chat: nové přístroje
- **dbx 160A** (7 ovladačů) a **Tube-Tech CL 1B** (9 ovladačů): profily, vlastní kresby panelu a nápověda ke všem ovladačům, vše podle oficiálních manuálů. Rozmístění orientační = ruční zadání, z fotky se zatím nečtou. Builder: `Tools/build_gear_2026_12.py`.
- **SSL 500 Bus Compressor** a **API 550A** vráceny do „plán“: oficiální manuály neuvádějí hodnoty přepínačů (SSL ATTACK/RATIO/RELEASE/HPF, API kmitočty pásem) a obchody se rozcházejí podle verze. Nejdřív najít oficiální specifikaci.
- Testy: 3131 OK, 0 selhalo; nápověda 182/182 ovladačů; profilů 21.

## 2026-12-26 21:05 – chat (DusiX: „začni tvořit databázi a přidávat další hardware“)
- Založena databáze `Data/hardware_db.json`: 19 hotových profilů a ~35 přístrojů v plánu.
- Rozpracováno v chatu: dbx 160A a Tube-Tech CL 1B (hotové, viz výš). SSL a API 550A jsou zase volné.
- Naplánované běhy: vezměte si další položky se stavem „plán“ a stav v databázi přepište na „rozpracováno – běh <čas>“ hned v prvním pushi.
