# Vlastni kresba panelu + profil (beh 29. 12. 2026, 21:16 UTC): elysia alpha compressor (19", 3U, stereo / M/S)
# Hodnoty VYHRADNE podle anglickeho User Manual alpha compressor (zdroj v profilu). Co manual nerika (rozmisteni, smer stupnic,
# poradi zarazek, typ spinacu), se NEvymysli: verified=False + openQuestions; fotka kresby necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29l.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

AL_SRC = ('elysia alpha compressor – User Manual, anglicky (© 2006 elysia GmbH, CE prohlášení Nettetal 01.06.2006; číslo verze na s. 2 neuvedeno), '
          's. 6–7 (Controls), s. 9 (stupnice), s. 10–11 (M/S, Active, Link), s. 12–19 (Threshold, Auto Fast, Feed Forward, Transformer, SC filtr, '
          'Niveau filtr, Mix, Soft Clip), s. 26–33 (Reference), s. 35 (Technical Data, 3 U); kopie manualsdir.com/manuals/674349/elysia-alpha-compressor.html '
          '(čteny s. 2–30 a 35, čteno 29. 12. 2026)')

UN = ' Pořadí hodnot na stupnici a rozmístění neověřeny – ukládá se poloha.'
SW = ' Typ spínače a rozmístění neověřeny.'
MS = ' V režimu M/S ovládá levý panel kanál Mid, pravý Side (s. 10).'

# (klic, nazev, radek, sloupec, popis, min, max)
KNOBS = (
 ('thresh', 'Threshold', 0, 0, 'Pracovní bod kompresoru: komprese začne, když vstup překročí práh. Celý rozsah 33 dB; doprava méně, doleva více stažení (s. 6, 12, 26).', '', ''),
 ('attack', 'Attack', 0, 1, 'Náběh: čas do dosažení 10 dB stažení; stupnice 0,01–150 ms (s. 9, 27). Ve Feed Forward zhruba dvojnásobný (s. 14).', '0.01 ms', '150 ms'),
 ('release', 'Release', 0, 2, 'Doběh: čas od poklesu vstupu pod práh do návratu na jednotkový zisk; stupnice 60 ms – 1k8 (s. 9, 28).', '60 ms', '1k8'),
 ('ratio', 'Ratio', 0, 3, 'Poměr komprese 1:X; stupnice kalibrovaná při 6 dB stažení, při větším stažení je skutečný poměr vyšší (s. 9, 29). V režimu Feedback nejvýše asi 1:2,5, ve Feed Forward vyšší včetně limiteru a záporných poměrů (s. 14).', '', ''),
 ('eq_freq', 'EQ Freq', 1, 0, 'Středový kmitočet Niveau filtru, 20 Hz – 2 kHz; s x10 200 Hz – 20 kHz (s. 7, 17).', '20 Hz', '2 kHz'),
 ('eq_gain', 'EQ Gain', 1, 1, 'Niveau filtr (Lo ↔ Hi): naklápí zvuk kolem středového kmitočtu. Vpravo: nad středem +3 dB, pod ním útlum asi 5 dB; vlevo opačně (s. 17, 30).', 'Lo', 'Hi'),
 ('sc_freq', 'SC Freq', 1, 2, 'Mezní kmitočet sidechain filtru (podle SC Gain nejvyšší nebo nejnižší kmitočet) (s. 7, 16). Krajní hodnoty ze stupnice s. 9.', '30 Hz', '3k3'),
 ('sc_gain', 'SC Gain', 1, 3, 'Charakter sidechain filtru: LP = dolní propust 6 dB, HP = horní propust 6 dB, mezi tím prolnutí (s. 7, 16).', 'LP', 'HP'),
 ('mix', 'Mix', 2, 0, 'Paralelní komprese: prolíná Direct a Compressed, když jsou obě tlačítka zapnutá (s. 7, 18).', 'Dir', 'Com'),
 ('gain', 'Gain', 2, 1, 'Výstupní (make-up) zisk 0 až +12 dB (s. 7, 9).', '0 dB', '12 dB'),
 ('soft_clip', 'Soft Clip', 2, 2, 'Nastavení limiteru Soft Clip – přizpůsobení převodníku (s. 7, 19). Co přesně udává dB stupnice, manuál nedefinuje.', '', ''),
)
# (klic, nazev, radek, poradi, popis)
BTNS = (
 ('auto_fast_att', 'Auto Fast (Attack)', 0, 0, 'Auto Fast u Attack: na rychlých hlasitých špičkách zkrátí náběh, pak se vrátí na nastavenou hodnotu; působí od −3 dB stažení (s. 6, 13, 27).'),
 ('auto_fast_rel', 'Auto Fast (Release)', 0, 1, 'Auto Fast u Release: po špičce zkrátí doběh (např. 400 ms → asi 20 ms), pak se vrátí na nastavenou hodnotu (s. 6, 13, 28).'),
 ('feed_forward', 'Feed Forward', 0, 2, 'Feed Forward On: sidechain se bere před zesilovačem (jinak Feedback za ním) – jiný charakter a rozsah poměru (s. 6, 14).'),
 ('eq_on', 'EQ On', 1, 0, 'Zapne Niveau filtr; filtr je za kompresorem, kompresi neovlivní (s. 7, 17).'),
 ('x10', 'x10', 1, 1, 'Vynásobí rozsah EQ Freq deseti: 200 Hz – 20 kHz (s. 7, 17).'),
 ('sc_on', 'SC On', 1, 2, 'Zapne sidechain filtr – detekce závislá na kmitočtu (s. 7, 16).'),
 ('direct', 'Direct', 2, 0, 'Pustí na výstup signál před kompresorem; vypnuto = přímá cesta ztlumena (s. 7, 18).'),
 ('compressed', 'Compressed', 2, 1, 'Pustí na výstup komprimovaný/filtrovaný signál; vypnuto = ztlumen (s. 7, 18).'),
 ('transformer', 'Transformer', 2, 2, 'Zapne výstupní transformátor za mixem – „železné“ zabarvení (s. 7, 14).'),
 ('soft_clip_on', 'Soft Clip On', 2, 3, 'Zapne limiter Soft Clip; na obou kanálech má být stejně (limitery běží vždy stereo) (s. 7, 11, 19).'),
)

def alpha_rack():
    W, H = 2400, 660
    col, ink = (150, 152, 156), (20, 20, 22)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W / 2, 50), 'alpha compressor', font(30), ink)
    text_c(d, (W / 2, 90), 'elysia', font(20), ink)
    c = []
    rows = (150, 345, 540)
    for ch, x0, grp in (('l', 150, 'Left / Mid'), ('r', 1340, 'Right / Side')):
        for k, nm, row, colx, note, mn, mx in KNOBS:
            x, y = x0 + colx * 160, rows[row]
            knob_ticks(d, x, y, 44, 11, ink)
            text_c(d, (x, y + 64), nm, font(16), ink)
            kd = knob(f'{ch}_{k}', nm, x, y, 44, note + UN + MS, colour='#e8e8e8', minLabel=mn, maxLabel=mx, verified=False)
            kd['group'] = grp
            c.append(kd)
        for k, nm, row, i, note in BTNS:
            bx, by = x0 + 660 + (i % 2) * 120, rows[row] - 40 + (i // 2) * 90
            push(d, bx, by, '', ink, w=40, h=24)
            text_c(d, (bx, by - 24), nm.replace(' (Attack)', ' A').replace(' (Release)', ' R'), font(13), ink)
            bd = button(f'{ch}_{k}', nm, bx, by, note + SW + MS, colour='#ff3b2a', group=grp, w=40, h=24)
            bd['verified'] = False
            c.append(bd)
    for k, nm, y, note in (('ms', 'M/S', 330, 'M/S Mode: stisknuto = Mid/Side, jinak stereo L/R (s. 10).'),
                           ('active', 'Active', 420, 'Active: zapnuto = zpracování; vypnuto = hardwarový bypass, měřiče stažení dál ukazují (s. 7, 10).'),
                           ('link', 'Channel Link', 510, 'Channel Link: kompresor levého (Mid) kanálu řídí oba kanály; filtr, mix, gain a limiter se nelinkují (s. 10–11).')):
        x = 1200
        push(d, x, y, '', ink, w=40, h=24)
        text_c(d, (x, y - 24), nm, font(15), ink)
        bd = button(k, nm, x, y, note + SW, colour='#ff3b2a', group='Common', w=40, h=24)
        bd['verified'] = False
        c.append(bd)
    save(img, 'alpha_rack.jpg')
    return dict(id='elysia.alpha', name='elysia alpha compressor', manufacturer='elysia', formFactor='19" rack, 3U',
                kind='compressor', category='mastering', w=W, h=H, image='alpha_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia alpha compressor (2006), rozmístění orientační – z fotky se nečte.',
                sources=[AL_SRC],
                openQuestions=['Rozmístění na panelu manuál slovy neuvádí (levý a pravý panel jsou stejné, s. 6) – polohy orientační; pošli fotku zepředu.',
                               'Počet zarážek potenciometrů manuál neuvádí; čísla stupnic (s. 9) jsou z textové vrstvy a pořadí je nespolehlivé – ukládá se poloha. Krajní hodnoty Threshold, Ratio a Soft Clip neuvedeny.',
                               'Ratio 1:2,5 zmiňuje text (s. 14, 29), ve stupnici s. 9 není. SC Freq 500 a 800 Hz (s. 20–23) ve stupnici s. 9 nejsou.',
                               'Co udává stupnice Soft Clip (dB), manuál nedefinuje.',
                               'Typ spínačů (tlačítko / páčka) neuveden. LED Soft Clip a měřiče stažení se neukládají (jen indikace). Trimr THRESHOLD OFFSET uvnitř (s. 26) se neukládá.',
                               'Titulní stránka manuálu nepřečtena – revize manuálu neověřena.'],
                controls=c)

HELP = {'elysia.alpha': {'source': 'manuál elysia alpha compressor (© 2006, anglicky), s. 6–35 (kopie manualsdir.com/manuals/674349)', 'controls': {}}}
h = HELP['elysia.alpha']['controls']
TXT = {
 'thresh': 'Threshold – {nm}: práh komprese, rozsah 33 dB. Doleva = víc stažení, doprava = míň. Začni vpravo a pomalu ubírej, dokud měřič neukazuje pár dB.',
 'attack': 'Attack – {nm}: náběh 0,01–150 ms (čas do 10 dB stažení). Krátký chytá špičky, delší nechá projít transienty. Ve Feed Forward je asi 2× delší.',
 'release': 'Release – {nm}: doběh 60 ms – 1,8 s. Krátký = hustší, víc „pumpuje“; dlouhý = klidnější.',
 'ratio': 'Ratio – {nm}: poměr 1:X, stupnice platí při 6 dB stažení (při větším je skutečný poměr vyšší). Ve Feedback max. asi 1:2,5, ve Feed Forward až limiter i záporné poměry.',
 'eq_freq': 'EQ Freq – {nm}: středový kmitočet Niveau filtru 20 Hz – 2 kHz (s x10 200 Hz – 20 kHz).',
 'eq_gain': 'EQ Gain – {nm}: Niveau filtr naklápí barvu kolem středu: k Hi = výšky nahoru (+3 dB) a basy dolů, k Lo opačně. Střed = rovně.',
 'sc_freq': 'SC Freq – {nm}: mezní kmitočet sidechain filtru (co kompresor „slyší“). Ovlivní jen detekci, ne zvuk přímo.',
 'sc_gain': 'SC Gain – {nm}: LP = kompresor reaguje hlavně na basy, HP = na výšky (6 dB/okt), mezi tím prolnutí. Např. HP, aby basa nepumpovala celý mix.',
 'mix': 'Mix – {nm}: paralelní komprese, poměr Direct (Dir) a Compressed (Com). Funguje, když jsou zapnutá obě tlačítka Direct a Compressed.',
 'gain': 'Gain – {nm}: make-up zisk 0 až +12 dB – dorovná hlasitost po kompresi.',
 'soft_clip': 'Soft Clip – {nm}: nastavení limiteru Soft Clip podle převodníku (aby nepřebudil AD). LED Soft Clip má blikat jen krátce.',
 'auto_fast_att': 'Auto Fast (Attack) – {nm}: na rychlých hlasitých špičkách automaticky zkrátí náběh, pak se vrátí. Působí od −3 dB stažení.',
 'auto_fast_rel': 'Auto Fast (Release) – {nm}: po špičce automaticky zkrátí doběh (např. 400 ms → ~20 ms), pak se vrátí – méně „děr“ po ránách.',
 'feed_forward': 'Feed Forward – {nm}: přepne detekci před zesilovač (jinak Feedback za ním). Feed Forward = tvrdší, vyšší poměry; Feedback = měkčí, max. asi 1:2,5.',
 'eq_on': 'EQ On – {nm}: zapne Niveau filtr. Je za kompresorem, takže kompresi neovlivní.',
 'x10': 'x10 – {nm}: posune rozsah EQ Freq 10× nahoru (200 Hz – 20 kHz).',
 'sc_on': 'SC On – {nm}: zapne sidechain filtr (SC Freq / SC Gain).',
 'direct': 'Direct – {nm}: pustí na výstup nekomprimovaný signál. S Compressed a knobem Mix = paralelní komprese.',
 'compressed': 'Compressed – {nm}: pustí na výstup komprimovaný a filtrovaný signál. Vypnuto = jen Direct.',
 'transformer': 'Transformer – {nm}: zapne výstupní transformátor za mixem – „železné“ zabarvení.',
 'soft_clip_on': 'Soft Clip On – {nm}: zapne limiter Soft Clip. Nastav stejně na obou kanálech – limitery jedou vždy stereo.',
}
for ch, nm in (('l', 'levý kanál / Mid'), ('r', 'pravý kanál / Side')):
    for k, t in TXT.items():
        h[f'{ch}_{k}'] = t.format(nm=nm)
h['ms'] = 'M/S Mode: zapnuto = Mid/Side (levý panel = Mid, pravý = Side), vypnuto = stereo L/R.'
h['active'] = 'Active: zapnuto = zpracování, vypnuto = hardwarový bypass (měřiče stažení dál ukazují) – rychlé porovnání.'
h['link'] = 'Channel Link: levý (Mid) kompresor řídí oba kanály – stereo obraz se nehýbe. Filtr, Mix, Gain a limiter se nelinkují, ty nastav na obou.'

DB = {'id': 'elysia.alpha', 'manufacturer': 'elysia', 'model': 'alpha compressor', 'kind': 'compressor', 'format': '19" 3U',
      'status': 'profil hotový – běh 29. 12. 21:16 (elysia.alpha, jen ruční zadání, rozmístění neověřené)',
      'manual': 'anglický User Manual © 2006 elysia GmbH, kopie manualsdir.com/manuals/674349 (s. 2–30, 35)',
      'note': 'stereo / M/S, 3U (opraveno z 2U podle Technical Data s. 35); stupnice z textové vrstvy, pořadí nespolehlivé'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [alpha_rack()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    dbp = os.path.join(os.path.dirname(OUT.rstrip('/')) or '.', 'Data', 'hardware_db.json')
    if os.path.exists(dbp):
        db = json.load(open(dbp, encoding='utf-8'))
        if any(x['id'] == DB['id'] for x in db['devices']):
            db['devices'] = [DB if x['id'] == DB['id'] else x for x in db['devices']]
        else:
            db['devices'].append(DB)
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        hh = HELP[p['id']]['controls']
        print(p['id'], len(p['controls']), 'bez napovedy:', [x['id'] for x in p['controls'] if x['id'] not in hh])
