# Vlastni kresba panelu + profil (beh 29. 12. 2026, 03:16 UTC): AMS Neve 1073SPX (1U rack, predzesilovac + EQ)
# Hodnoty VYHRADNE podle User Manual Issue 1.2 (AMS Neve). Co manual nerika (rozmisteni, poradi poloh,
# poloha druheho OFF, potisk stupnic), se NEvymysli: verified=False + openQuestions; fotka kresbu necte.
# Dale: SSL XLogic G Series Stereo Compressor (Owner's Manual 82S6XL051A, Rev. 0A, 2005).
# Navic: Neutrik NYS-SPP-L1 – doplnen oficialni zdroj (neutrik.com), rezim po otoceni desky dal neznamy.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

SPX_SRC = ('AMS Neve 1073SPX Single Microphone Preamplifier & EQ – User Manual Issue 1.2 (© 2026), s. 6–11 ovladače, s. 14 rozměry, s. 15 specifikace; '
           'ams-neve.com/wp-content/uploads/2026/06/1073SPX_1.2_User_Manual.pdf (čteno 29. 12. 2026)')
NEU_SRC = 'Neutrik NYS-SPP-L1 – produktový list, neutrik.com/en/product/nys-spp-l1.pdf (čteno 29. 12. 2026): „Standard configuration, when delivered, is Half Normalled bottom row“, mění se otočením desky.'

LINE = ['LINE %+d' % g if g else 'LINE 0' for g in range(-20, 11, 5)]          # 7 poloh (s. 8)
MIC = ['MIC %d' % g for g in range(-20, -81, -5)]                               # 13 poloh (s. 8)
GAIN = LINE + ['OFF'] + MIC[:7] + ['OFF 2'] + MIC[7:]                           # 22 poloh, druhe OFF neovereno


def spx():
    W, H = 2400, 221
    img = Image.new('RGB', (W, H), (88, 96, 104)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(60, 66, 72), width=3)
    rack_holes(d, W, H, (20, 20, 22), (110, 114, 118))
    ink = (235, 235, 235)
    d.text((80, 20), 'AMS NEVE  1073SPX', font=font(22), fill=ink)
    c = []
    y = 120
    # vstupni cast
    for cid, nm, x, col, note in (
            ('front', 'FRONT', 120, '#ff3b2a', 'Zapne přední combo vstup (mic XLR / line jack) a odpojí zadní XLR (manuál s. 7).'),
            ('phantom', '+48V', 200, '#ff3b2a', 'Fantomové napájení +48 V pro přední i zadní mic vstup, svítí červená LED (manuál s. 8).'),
            ('loz', 'Lo-Z', 280, '#ffd21a', 'Impedance mic vstupu: výchozí 1,2 kΩ, stisknuto 300 Ω (manuál s. 9).'),
            ('di_pad', '-20', 360, '#ffd21a', 'Útlum 20 dB na DI vstupu; impedance DI ~1 MΩ, stisknuto ~10 kΩ (manuál s. 9).'),
            ('lift', 'LIFT', 440, '#ffd21a', 'Zemní lift DI vstupu (manuál s. 9).')):
        push(d, x, y, nm, ink, w=48, h=36)
        b = button(cid, nm, x, y, note + ' Rozmístění neověřeno.', colour=col, w=48, h=36); b['verified'] = False
        c.append(b)
    gx = 620
    text_c(d, (gx, y + 80), 'GAIN', font(18), ink)
    g = rotary('gain', 'GAIN', gx, y, 48, GAIN,
               'Volič zisku po 5 dB: LINE −20 až +10 (7 poloh), OFF, MIC −20 až −80 (13 poloh); manuál uvádí dvě polohy OFF (s. 8). '
               'Kde přesně leží druhé OFF, manuál neříká – v profilu orientačně mezi MIC −50 a −55.', colour='#c0272d', a0=-150, a1=150, verified=False)
    c.append(g)
    # EQ
    x = 820
    push(d, x, y, 'EQ', ink, w=48, h=36)
    b = button('eq', 'EQ', x, y, 'Zapne EQ a HPF; bez něj jsou EQ i HPF úplně mimo cestu (manuál s. 10).', colour='#36c24a', w=48, h=36); b['verified'] = False
    c.append(b)
    knob_ticks(d, 950, y, 44, 11, ink, w=2, L=7)
    text_c(d, (950, y + 80), 'HF 12k', font(18), ink)
    c.append(knob('hf_gain', 'HIGH FREQ', 950, y, 44, 'Výškový šelf s pevným kmitočtem 12 kHz, plynule ±16 dB (manuál s. 10). Potisk stupnice manuál neuvádí – ukládá se poloha.',
                  colour='#5a5f66', minLabel='-16', maxLabel='+16', verified=False))
    for cid, nm, x, opts, note in (
            ('mid_freq', 'MID FREQ', 1100, ['OFF', '0.36 kHz', '0.7 kHz', '1.6 kHz', '3.2 kHz', '4.8 kHz', '7.2 kHz'],
             'Volič kmitočtu středů (druhý prstenec soustředného ovladače): 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz, v poloze OFF je pásmo mimo (manuál s. 10).'),
            ('lf_freq', 'LOW FREQ', 1400, ['OFF', '35 Hz', '60 Hz', '110 Hz', '220 Hz'],
             'Volič kmitočtu basů (druhý prstenec soustředného ovladače): 35 / 60 / 110 / 220 Hz, v poloze OFF je pásmo mimo (manuál s. 10).'),
            ('hpf', 'HPF', 1650, ['OFF', '50 Hz', '80 Hz', '160 Hz', '300 Hz'],
             'Horní propust 18 dB/okt: 50 / 80 / 160 / 300 Hz, v poloze OFF mimo (manuál s. 10).')):
        text_c(d, (x, y + 80), nm, font(18), ink)
        c.append(rotary(cid, nm, x, y, 40, opts, note + ' Pořadí poloh a místo OFF na panelu neověřeno.', colour='#2a5db0', verified=False))
    for cid, nm, x, rng, note in (
            ('mid_gain', 'MID GAIN', 1230, 18, 'Středy – peak s pevným Q, plynule ±18 dB (manuál s. 10). Na panelu soustředně s voličem MID FREQ (kresba rozkládá vedle sebe).'),
            ('lf_gain', 'LOW GAIN', 1520, 16, 'Basy – šelf, plynule ±16 dB (manuál s. 10). Na panelu soustředně s voličem LOW FREQ (kresba rozkládá vedle sebe).')):
        knob_ticks(d, x, y, 40, 11, ink, w=2, L=7)
        text_c(d, (x, y + 80), nm, font(18), ink)
        c.append(knob(cid, nm, x, y, 40, note + ' Potisk stupnice manuál neuvádí – ukládá se poloha.', colour='#5a5f66',
                      minLabel='-%d' % rng, maxLabel='+%d' % rng, verified=False))
    for cid, nm, x, col, note in (
            ('phase', 'Ø', 1780, '#ff3b2a', 'Otočí polaritu výstupu o 180°; výchozí = fáze zachována (manuál s. 11).'),
            ('pre', 'PRE', 1860, '#ffd21a', 'Insert před EQ (pre-EQ); výchozí je za EQ (manuál s. 11).'),
            ('ins', 'INS', 1940, '#ffd21a', 'Zapne zadní insert (TRS send/return, +4 dBu) (manuál s. 11).')):
        push(d, x, y, nm, ink, w=48, h=36)
        b = button(cid, nm, x, y, note + ' Rozmístění neověřeno.', colour=col, w=48, h=36); b['verified'] = False
        c.append(b)
    knob_ticks(d, 2130, y, 46, 11, ink, w=2, L=7)
    text_c(d, (2130, y + 80), 'O/P LEVEL', font(18), ink)
    c.append(knob('output', 'O/P LEVEL', 2130, y, 46,
                  'Výstupní úroveň −∞ až +5 dB, silná čára na stupnici = jednotkový zisk (manuál s. 11). Stisk knobu přepíná zdroj LED metru (I/P, EQ, O/P) – to se neukládá.',
                  colour='#202020', minLabel='-inf', maxLabel='+5', verified=False))
    save(img, 'amsneve_1073spx.jpg')
    return dict(id='amsneve.1073spx', name='AMS Neve 1073SPX', manufacturer='AMS Neve', formFactor='19" 1U', category='mixing', kind='preamp',
                w=W, h=H, image='amsneve_1073spx.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle User Manual Issue 1.2, rozmístění orientační – z fotky se nečte.',
                sources=[SPX_SRC],
                openQuestions=['Volič zisku: manuál uvádí 7 poloh LINE, 13 poloh MIC a dvě polohy OFF, ale ne jejich přesné pořadí – druhé OFF je v profilu orientačně mezi MIC −50 a −55.',
                               'Manuál si odporuje v rozsahu zisku (s. 8: line −20…+10, mic −20…−80; s. 15: mic 20–80 dB, line −10…+20 dB) – v profilu potisk podle s. 8.',
                               'Soustředné ovladače MID a LOW (volič kmitočtu + knob zisku): manuál neříká, který je vnitřní a který vnější; kresba je rozkládá vedle sebe.',
                               'Pořadí poloh voličů a místo polohy OFF neověřeno; rozmístění na panelu neověřeno – pošli fotku zepředu.',
                               'POWER, LED metr (−30 až +24 dBu) a výběr zdroje metru (stiskem O/P LEVEL) se neukládají. DIGI a LED vzorkovací frekvence 1073SPX nepoužívá (manuál s. 9, 11).'],
                controls=c)


SSL_SRC = ("Solid State Logic – XLogic Stereo Compressor Owner's Manual, 82S6XL051A, Initial Release Rev. 0A (June 2005), s. 3 a 8 (panel, oddíl 4.1–4.3); "
           'solidstatelogic.com/assets/uploads/downloads/g-series-stereo-compressor/XLogic_G-Comp.pdf (čteno 29. 12. 2026)')


def xlogic_g():
    W, H = 2400, 221
    img = Image.new('RGB', (W, H), (58, 60, 66)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(40, 40, 44), width=3)
    rack_holes(d, W, H, (12, 12, 14), (90, 92, 96))
    ink = (230, 230, 230)
    d.rectangle((150, 40, 470, 180), fill=(220, 205, 160), outline=(20, 20, 20), width=3)
    text_c(d, (310, 160), 'dB COMPRESSION', font(16), (20, 20, 20))
    d.text((520, 20), 'SOLID STATE LOGIC  G SERIES COMPRESSOR', font=font(20), fill=ink)
    c = []
    y = 120
    for cid, nm, x, mn, mx, note in (
            ('threshold', 'THRESHOLD', 650, '-15', '+15', 'Práh – plynulý potenciometr, potisk −15 … 0 … +15 (manuál s. 3, 8; jednotku manuál slovy neuvádí).'),
            ('makeup', 'MAKE-UP', 1250, '-5', '+15', 'Dorovnání zisku – plynulý potenciometr, potisk −5, 0, 5, 10, +15 (manuál s. 3, 8; v dB podle přílohy C).')):
        knob_ticks(d, x, y, 46, 11, ink, w=2, L=7)
        text_c(d, (x, y + 80), nm, font(18), ink)
        c.append(knob(cid, nm, x, y, 46, note + ' Ukládá se poloha.', colour='#202020', minLabel=mn, maxLabel=mx, verified=False))
    for cid, nm, x, opts, note in (
            ('attack', 'ATTACK mS', 850, ['0.1 ms', '0.3 ms', '1 ms', '3 ms', '10 ms', '30 ms'], 'Náběh – vícepolohový přepínač: .1 / .3 / 1 / 3 / 10 / 30 ms (manuál s. 3, 8).'),
            ('ratio', 'RATIO', 1050, ['2:1', '4:1', '10:1'], 'Poměr – vícepolohový přepínač: 2 / 4 / 10 (manuál s. 3, 8).'),
            ('release', 'RELEASE S', 1450, ['0.1 s', '0.3 s', '0.6 s', '1.2 s', 'AUTO'], 'Doběh – vícepolohový přepínač: .1 / .3 / .6 / 1.2 s / Auto (manuál s. 3, 8; Auto manuál nevysvětluje).'),
            ('fade_rate', 'RATE S', 1900, ['1 s', '3 s', '6 s', '10 s', '20 s', '40 s', '60 s'], 'Délka automatického stažení/vytažení (AUTOFADE) 1 až 60 s; polohy 1 / 3 / 6 / 10 / 20 / 40 / 60 z potisku (manuál s. 3, 8, oddíl 4.3).')):
        text_c(d, (x, y + 80), nm, font(18), ink)
        c.append(rotary(cid, nm, x, y, 40, opts, note + ' Pořadí poloh na panelu z textu manuálu nejde ověřit – v profilu vzestupně.', colour='#202020', verified=False))
    for cid, nm, x, col, note in (
            ('comp_in', 'IN', 1650, '#ff3b2a', 'Zapne kompresor („Compressor IN switch“, manuál přílohy A a D).'),
            ('ext_sc', 'EXT S/C', 1760, '#ffd21a', 'Kompresor řídí externí signál ze zadního XLR KEY místo vlastního vstupu (manuál oddíl 4.2).'),
            ('autofade', 'AUTO FADE', 2120, '#ffd21a', 'Stisk spustí plynulé stažení signálu za dobu RATE (manuál: „fade down or up“); během stahování svítí (manuál oddíl 4.3).')):
        push(d, x, y, nm, ink, w=48, h=36)
        b = button(cid, nm, x, y, note + ' Rozmístění neověřeno.', colour=col, w=48, h=36); b['verified'] = False
        c.append(b)
    save(img, 'ssl_xlogic_gcomp.jpg')
    return dict(id='ssl.xlogic.gcomp', name='SSL XLogic G Series Compressor', manufacturer='Solid State Logic', formFactor='19" 1U', category='mixing', kind='compressor',
                w=W, h=H, image='ssl_xlogic_gcomp.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual SSL 82S6XL051A, rozmístění orientační – z fotky se nečte.',
                sources=[SSL_SRC],
                openQuestions=['Pořadí poloh ATTACK, RATIO, RELEASE a RATE na panelu z manuálu (jen text potisku) nejde ověřit – v profilu vzestupně; pošli fotku zepředu.',
                               'Jednotku THRESHOLD manuál slovy neuvádí (potisk −15 … +15). Co dělá RELEASE Auto, manuál nevysvětluje.',
                               'Horní propust v sidechainu ani vypínač na předním panelu manuál XLogic (2005) nepopisuje – v profilu chybí. Novější verze (MkII, 500 G Comp) mohou mít jiné ovladače.',
                               'Měřák „dB COMPRESSION“ (0–20 dB) se neukládá – jen ukazatel.'],
                controls=c)


HELP = {
 'amsneve.1073spx': {'source': 'AMS Neve 1073SPX User Manual Issue 1.2, s. 7–11 (ams-neve.com/wp-content/uploads/2026/06/1073SPX_1.2_User_Manual.pdf)', 'controls': {
    'front': 'FRONT: přepne na přední combo vstup (mikrofon XLR / linka jack 6,35 mm) a odpojí zadní XLR vstupy.',
    'phantom': '+48V: fantomové napájení pro přední i zadní mic vstup (svítí červeně). Jen pro kondenzátorové mikrofony; před zapnutím stáhni odposlech (manuál).',
    'loz': 'Lo-Z: sníží vstupní impedanci mikrofonu z 1,2 kΩ na 300 Ω – mění barvu a citlivost podle mikrofonu.',
    'di_pad': '-20: útlum 20 dB na DI vstupu (přední jack); s ním je impedance DI asi 10 kΩ místo 1 MΩ.',
    'lift': 'LIFT: odpojí zem DI vstupu – zkus, když z nástroje do DI brumí.',
    'gain': 'GAIN: zisk po 5 dB. Linka −20 až +10 dB (7 poloh), pak OFF, mikrofon −20 až −80 dB (13 poloh); manuál uvádí dvě polohy OFF. Tip: nastav zisk a hlasitost doladíš O/P LEVEL.',
    'eq': 'EQ: zapne tříbandový EQ i horní propust. Bez něj jsou EQ a HPF úplně mimo cestu signálu.',
    'hf_gain': 'HIGH FREQ: výškový šelf na pevných 12 kHz, plynule ±16 dB.',
    'mid_freq': 'MID FREQ: kmitočet středů 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz; v poloze OFF je pásmo vypnuté.',
    'mid_gain': 'MID GAIN: zdvih/útlum středů (peak s pevným Q), plynule ±18 dB na zvoleném kmitočtu.',
    'lf_freq': 'LOW FREQ: kmitočet basového šelfu 35 / 60 / 110 / 220 Hz; v poloze OFF je pásmo vypnuté.',
    'lf_gain': 'LOW GAIN: zdvih/útlum basů (šelf), plynule ±16 dB.',
    'hpf': 'HPF: horní propust 18 dB/okt na 50 / 80 / 160 / 300 Hz; v poloze OFF vypnutá. Funguje jen se zapnutým EQ.',
    'phase': 'Ø: otočí polaritu výstupu o 180°. Hodí se při více mikrofonech na jednom zdroji.',
    'pre': 'PRE: přesune insert před EQ (pre-EQ). Bez něj je insert za EQ.',
    'ins': 'INS: zapne zadní insert (send/return TRS, +4 dBu) – např. kompresor do cesty.',
    'output': 'O/P LEVEL: výstupní úroveň −∞ až +5 dB; silná čára na stupnici = jednotkový zisk. Stiskem se přepíná, co ukazuje LED metr (I/P, EQ, O/P).',
 }},
 'ssl.xlogic.gcomp': {'source': "SSL XLogic Stereo Compressor Owner's Manual 82S6XL051A Rev. 0A (2005), s. 3 a 8 (solidstatelogic.com/assets/uploads/downloads/g-series-stereo-compressor/XLogic_G-Comp.pdf)", 'controls': {
    'threshold': 'THRESHOLD: práh komprese, plynule −15 až +15 (potisk). Čím níž, tím víc komprese – sleduj měřák dB COMPRESSION.',
    'attack': 'ATTACK: náběh 0,1 / 0,3 / 1 / 3 / 10 / 30 ms. Delší náběh nechá projít údery (transienty).',
    'ratio': 'RATIO: poměr komprese 2:1 / 4:1 / 10:1.',
    'release': 'RELEASE: doběh 0,1 / 0,3 / 0,6 / 1,2 s nebo Auto.',
    'makeup': 'MAKE-UP: dorovnání hlasitosti po kompresi, potisk −5 až +15 (dB).',
    'comp_in': 'IN: zapne kompresor do cesty signálu; vypnuto = obejito.',
    'ext_sc': 'EXTERNAL SIDE-CHAIN: kompresor reaguje na signál ze zadního vstupu KEY (např. kopák) místo na vlastní vstup.',
    'fade_rate': 'RATE: doba automatického stažení / vytažení (AUTOFADE) 1 až 60 s.',
    'autofade': 'AUTO FADE: stiskem se signál plynule stáhne za dobu RATE (manuál uvádí stažení i vytažení); při stahování tlačítko svítí.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [spx(), xlogic_g()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    for p in data['profiles']:
        if p['id'] == 'neutrik.nysspp.l1':
            if NEU_SRC not in p['sources']:
                p['sources'].append(NEU_SRC)
            p['openQuestions'] = ['Produktový list Neutrik uvádí výrobní nastavení „Half Normalled bottom row“ a otočení desky (obrázky „Standard“ / „Turned“), ale slovy neříká, jaký režim po otočení vznikne – ověřit na kusu.',
                                  'Neutrik: „Inserting a plug into the grey jack will always isolate the top against the bottom row“ – šedé jacky jsou normalizační; kresba je dává do dolní řady (neověřeno).']
            p['patchbay']['modeNames'] = ['Half-normal, dolní řada (výrobní nastavení)', 'Deska otočená – „Turned“ (režim neověřen)']
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
