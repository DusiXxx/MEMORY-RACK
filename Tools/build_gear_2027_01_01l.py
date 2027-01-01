# Vlastni kresba panelu + profil (beh 1. 1. 2027, 18:16 UTC = 19:16 Praha): Drawmer 1969 a Drawmer 1970.
# Hodnoty VYHRADNE podle Operator's Manual (Drawmer Electronics Ltd.):
#  - 1969 Dual Vacuum Tube Compressor, (c) 2008, Control Description s. 5-8,
#    kopie u prodejce r2.gear4music.com/media/18/182890/download_182890.pdf
#  - 1970 Dual FET Compressor & Pre-Amplifier, (c) 2019, schema "1970 ver 01 A 08/01/20", s. 6-9,
#    kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1970-manual.pdf
# Oba 19" 2U, dva kanaly. Rozmisteni ani typ vetsiny ovladacu manualy neuvadeji
# -> layoutVerified=False, verified=False, fotka kresbu necte. Cisla stran odvozena z textu PDF (+-1).
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01l.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, vu
from build_pro_panels import knob, rotary, knob_ticks
from build_gear_2027_01_01j import toggle

URL_69 = 'r2.gear4music.com/media/18/182890/download_182890.pdf'
URL_70 = 'vintageking.com/cdn/shop/files/drawmer-1970-manual.pdf'
SRC_69 = ('Drawmer 1969 – „Dual Vacuum Tube Compressor Operators Manual“ (© 2008 Drawmer Electronics Ltd.), Control Description s. 5–8 (±1), Quick Set Up s. 8, oficiální manuál, kopie u prodejce ' +
          URL_69 + ' (čteno 1. 1. 2027)')
SRC_70 = ('Drawmer 1970 – „Dual FET Compressor & Pre-Amplifier Operator\'s Manual“ (© 2019 Drawmer Electronics Ltd., schéma „1970 ver 01 A 08/01/20“), Control Description s. 6–8, Tips s. 9 (±1), oficiální manuál, kopie u prodejce ' +
          URL_70 + ' (čteno 1. 1. 2027)')
ATT_69 = ['2 ms', '8 ms', '15 ms', '25 ms', '30 ms', '50 ms']
REL_69 = ['100 ms', '500 ms', '1 s', '200 ms-2 s', '500 ms-5 s', '1-10 s']
GAIN12 = ['%d dB' % (6 * i) for i in range(12)]
SRC_SEL_69 = ['Line', 'Mic', 'Mic +48V', 'Aux']
SEL_70 = ['Mic +48V', 'Mic 200 Ω', 'Mic 600 Ω', 'Mic 2.4 kΩ', 'Line', 'Instrument']


class Panel2U:
    ROWS = (140, 330)

    def __init__(self, title, col=(30, 30, 34), ink=(235, 235, 235)):
        self.W, self.H = 2400, 442
        self.ink = ink
        self.img = Image.new('RGB', (self.W, self.H), col); self.d = ImageDraw.Draw(self.img)
        rack_holes(self.d, self.W, self.H, (10, 10, 10), (110, 110, 110))
        text_c(self.d, (170, 40), title, font(22), ink)
        self.c = []

    def kn(self, cid, name, grp, x, y, note, mn, mx, ce=''):
        d, ink, r = self.d, self.ink, 24
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        text_c(d, (x - 28, y + r + 16), mn, font(9), ink); text_c(d, (x + 28, y + r + 16), mx, font(9), ink)
        self.c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False), group=grp))

    def st(self, cid, name, grp, x, y, opts, note):
        d, ink, r = self.d, self.ink, 20
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        self.c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=False), group=grp))

    def sw(self, cid, name, grp, x, y, opts, note):
        d, ink = self.d, self.ink
        d.rectangle((x - 8, y - 30, x + 8, y + 30), outline=ink, width=1); text_c(d, (x, y - 48), name.upper(), font(9), ink)
        for i, o in enumerate(opts):
            text_c(d, (x + 34, y - 26 + i * (52 // (len(opts) - 1))), o.upper(), font(8), ink)
        self.c.append(toggle(cid, name, grp, x, y, opts, note))


def d1969():
    p = Panel2U('DRAWMER 1969')
    g = 'Aux'
    y = p.ROWS[0]
    p.kn('aux_bass', 'Aux Bass', g, 300, y, 'BASS (Aux): pasivní EQ, až 15 dB zdvihu basů na 40 Hz (s. 8).', '0', 'max')
    p.kn('aux_treble', 'Aux Treble', g, 390, y, 'TREBLE (Aux): pasivní EQ, až 18 dB zdvihu výšek na 16 kHz (s. 8).', '0', 'max')
    p.kn('aux_gain', 'Aux Gain', g, 480, y, 'GAIN (Aux): až 30 dB zisku v poloze Low, 40 dB v poloze High (s. 8).', '0', 'max')
    y = p.ROWS[1]
    p.sw('aux_sens', 'Low/High', g, 300, y, ['Low', 'High'], 'LOW / HIGH (Aux): citlivost, High přidá 10 dB (s. 8).')
    p.sw('aux_eq', 'Flat/EQ', g, 390, y, ['Flat', 'EQ'], 'FLAT / EQ (Aux): Flat vyřadí Bass a Treble – rovná odezva nebo porovnání A/B (s. 8).')
    p.sw('aux_bright', 'Norm/Bright', g, 480, y, ['Norm', 'Bright'], 'NORM / BRIGHT (Aux): Bright přidá 10 dB na 2 kHz, je-li zapnuté EQ (s. 8).')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch; x = 600
        text_c(p.d, (560, y + 60), 'CH %d' % ch, font(12), p.ink)
        p.st(k + 'source', 'Source', g, x, y, SRC_SEL_69, 'SOURCE SELECT: volba vstupu Line / Mic / Mic +48V / Aux, při +48V svítí červená LED (s. 5). Počet a pořadí poloh manuál nevypisuje.')
        p.st(k + 'mic_gain', 'Mic Gain', g, x + 100, y, GAIN12, 'MIC INPUT GAIN: 0 až 66 dB po 6 dB (s. 7); počet poloh (12) odvozen z kroku.')
        p.sw(k + 'phase', 'Phase', g, x + 190, y, ['Off', 'On'], 'PHASE REVERSE: otočí fázi zvoleného vstupu (s. 5).')
        p.sw(k + 'hpf', 'High Pass', g, x + 270, y, ['Off', '50 Hz', '100 Hz'], 'HIGH PASS: Off / 50 Hz / 100 Hz, potlačí hukot a rumble (s. 5).')
        p.kn(k + 'threshold', 'Threshold', g, x + 380, y, 'THRESHOLD: −20 dB až „infinity“; nad prahem začíná redukce zisku. Ratio nemá – kompresor má měkké koleno (s. 5). Směr stupnice neuveden.', '-20 dB', '∞')
        p.st(k + 'attack', 'Attack', g, x + 480, y, ATT_69, 'ATTACK: 6 poloh 2 / 8 / 15 / 25 / 30 / 50 ms; skutečný čas mění i Release (s. 6).')
        p.st(k + 'release', 'Release', g, x + 570, y, REL_69, 'RELEASE: 1–3 pevně 100 ms / 500 ms / 1 s, 4–5 semi-auto 200 ms–2 s a 500 ms–5 s, 6 automatic 1–10 s (s. 6).')
        p.kn(k + 'output', 'Output', g, x + 670, y, 'OUTPUT (Gain): zesílení nebo zeslabení až o 20 dB – vyrovná kompresi (s. 6).', '-20 dB', '+20 dB', '0')
        vu(p.d, x + 760, y - 55, x + 920, y + 45, (235, 205, 80), (20, 20, 20), 'VU %d' % ch)
        p.sw(k + 'meter', 'VU/GR', g, x + 990, y, ['VU', 'GR'], 'VU / GR: měřidlo ukazuje výstupní úroveň (−10 až +10 dB vůči +4 dBu) nebo redukci zisku (s. 6).')
        p.sw(k + 'mode', 'Norm/Bypass', g, x + 1080, y, ['Norm', 'Bypass'], 'NORM / BYPASS: Bypass vyřadí kompresor i elektronky, výstup se bere z insert return (s. 6).')
        p.sw(k + 'sc_listen', 'S/C Listen', g, x + 1170, y, ['Off', 'On'], 'S/C LISTEN: na výstup pustí signál postranního řetězce – kontrola EQ v side chain (s. 6).')
    p.sw('stereo_link', 'Stereo Link', 'Stereo', 2150, p.ROWS[0], ['Off', 'On'], 'STEREO LINK: kanál 1 se stane masterem, kompresor kanálu 2 se vypne (s. 7).')
    p.sw('big_link', 'Big Link', 'Stereo', 2150, p.ROWS[1], ['Off', 'On'], 'BIG LINK: postranní řetězec méně citlivý na hluboké basy – basy méně „dusí“ (s. 7). Počet a popisky poloh neuvedeny.')
    save(p.img, 'drawmer_1969.jpg')
    return dict(id='drawmer.1969', name='Drawmer 1969', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='drawmer_1969.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operators Manual Drawmer 1969 (2008), rozmístění a pořadí orientační – z fotky se nečte. VU měřidla, LED +48V a Clip se neukládají.',
                sources=[SRC_69],
                openQuestions=['Rozmístění a pořadí manuál neuvádí. Pošli fotku zepředu.',
                               'Source Select: manuál jmenuje Line, Mic, Mic s/bez +48V a Aux, ale nevypisuje počet ani pořadí poloh.',
                               'Aux předzesilovač je podle manuálu jen u jednoho kanálu (ostatní je u obou stejné) – uloženo jednou; zda má Aux i Source kanálu 2, ověř.',
                               'Stupnice Aux Bass/Treble/Gain neuvedeny (uloženo 0 – max).',
                               'Big Link: zda je jeden pro přístroj, nebo na kanál, a jeho polohy manuál neuvádí.',
                               'Typy ovladačů Threshold, Output, Phase, Stereo Link neuvedeny; směr stupnice Threshold neuveden.'],
                controls=p.c)


def d1970():
    p = Panel2U('DRAWMER 1970')
    g = 'Instrument'
    y = p.ROWS[0]
    p.kn('inst_gain', 'Inst Gain', g, 300, y, 'GAIN (Instrument): 0–10 (bez jednotky), až 25 dB zisku, s Boost 45 dB (s. 6).', '0', '10')
    p.kn('inst_bass', 'Inst Bass', g, 390, y, 'BASS (Instrument): pasivní EQ 0–10, ubírá i přidává kolem 50–100 Hz, 5 = rovně (s. 6).', '0', '10', '5')
    p.kn('inst_treble', 'Inst Treble', g, 480, y, 'TREBLE (Instrument): pasivní EQ 1–10, ubírá i přidává kolem 5 kHz, 5 = rovně (s. 6).', '1', '10', '5')
    y = p.ROWS[1]
    p.sw('inst_boost', 'Boost', g, 300, y, ['Off', 'On'], 'BOOST (Instrument): přidá 20 dB zisku (s. 6).')
    p.sw('inst_eq', 'E.Q', g, 390, y, ['Off', 'On'], 'E.Q (Instrument): Off vyřadí Bass a Treble – rovná odezva nebo A/B (s. 6).')
    p.sw('inst_bright', 'Bright', g, 480, y, ['Off', 'On'], 'BRIGHT (Instrument): přidá 12 dB kolem 2–8 kHz, napodobí kytarový zesilovač (s. 6).')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch; x = 600
        text_c(p.d, (560, y + 60), 'CH %d' % ch, font(12), p.ink)
        p.st(k + 'mic_gain', 'Mic Gain', g, x, y, GAIN12, 'MIC GAIN: 12polohový přepínač 0 až +66 dB po 6 dB (s. 6).')
        p.st(k + 'select', 'Select', g, x + 95, y, SEL_70, 'SOURCE SELECT: Mic +48V / Mic 200 Ω / Mic 600 Ω / Mic 2,4 kΩ / Line / Instrument – vstup a zátěž mikrofonu; při +48V svítí LED (s. 6).')
        p.sw(k + 'phase', 'Phase', g, x + 180, y, ['Off', 'On'], 'PHASE REVERSE: Off – On, otočí fázi (s. 7).')
        p.sw(k + 'hpf', 'High Pass', g, x + 250, y, ['Off', 'On'], 'HIGH PASS FILTER: Off – On, 70 Hz, 12 dB/okt. (s. 7).')
        p.kn(k + 'threshold', 'Threshold', g, x + 350, y, 'THRESHOLD: −40 dB až +20 dB, práh komprese (s. 7).', '-40 dB', '+20 dB')
        p.kn(k + 'ratio', 'Ratio', g, x + 440, y, 'RATIO: 1:1 až 10:1 (s. 7).', '1:1', '10:1')
        p.kn(k + 'attack', 'Attack', g, x + 530, y, 'ATTACK: 0,2 ms až 100 ms (s. 7).', '0.2 ms', '100 ms')
        p.kn(k + 'release', 'Release', g, x + 620, y, 'RELEASE: 0,05 s až 3,5 s (s. 7).', '0.05 s', '3.5 s')
        p.sw(k + 'pgm', 'PGM', g, x + 700, y, ['Off', 'On'], 'PGM: release se přizpůsobuje signálu (s. 7).')
        p.sw(k + 'big', 'Big', g, x + 770, y, ['Off', 'On'], 'BIG: postranní řetězec méně citlivý na basy – basy zní větší (s. 7).')
        p.sw(k + 'air', 'Air', g, x + 840, y, ['Off', 'On'], 'AIR: vrátí výšky ztracené silnou kompresí (s. 7).')
        p.kn(k + 'mix', 'Mix', g, x + 940, y, 'MIX WET/DRY: paralelní komprese, míchá suchý a komprimovaný signál (s. 8). Stupnice neuvedena.', 'Dry', 'Wet')
        p.kn(k + 'gain', 'Gain', g, x + 1030, y, 'GAIN (Output): výstupní úroveň; rozsah manuál uvádí jen „Off – On“ (s. 8).', '', '')
        p.sw(k + 'bypass', 'Bypass', g, x + 1110, y, ['Off', 'On'], 'BYPASS: hard-wire bypass ze vstupu na výstup, mimo FET, Mix a Gain (s. 8).')
        vu(p.d, x + 1180, y - 55, x + 1340, y + 45, (235, 205, 80), (20, 20, 20), 'VU %d' % ch)
    p.sw('comp_link', 'Comp Link', 'Link', 2150, p.ROWS[0], ['Off', 'On'], 'LINK (Compressor): oba kanály sdílí řídicí napětí, kanál 1 je master, ovladače kompresoru kanálu 2 se neuplatní (s. 7).')
    p.sw('output_link', 'Output Link', 'Link', 2150, p.ROWS[1], ['Off', 'On'], 'LINK (Output): spojí Mix, Gain a Bypass obou kanálů (s. 8).')
    p.sw('vu_pad', '+10dB Pad', 'Link', 2260, p.ROWS[0], ['VU', '+10 dB'], '+10dB PAD: posune VU měřidla, 0 dB na stupnici = +10 dB (s. 8).')
    save(p.img, 'drawmer_1970.jpg')
    return dict(id='drawmer.1970', name='Drawmer 1970', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='drawmer_1970.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1970 (2019), rozmístění a pořadí orientační – z fotky se nečte. VU měřidla, 8-LED GR měřidla a LED +48V se neukládají.',
                sources=[SRC_70],
                openQuestions=['Rozmístění a pořadí manuál neuvádí. Pošli fotku zepředu.',
                               'Výstupní Gain: manuál uvádí jen „Off – On“, rozsah v dB chybí (uloženo bez popisků).',
                               'Mix Wet/Dry: stupnice neuvedena (tip manuálu mluví o poloze „3 nebo 4“).',
                               'Instrument Bass 0–10 × Treble 1–10 podle textu – ověř na panelu.',
                               '+10dB Pad: zda je jeden pro obě měřidla, nebo na kanál, neuvedeno (uloženo jednou).',
                               'Typy ovladačů Threshold/Ratio/Attack/Release/Mix/Gain neuvedeny (uloženo jako plynulé knoby).'],
                controls=p.c)


H69 = {
    'aux_bass': 'Aux Bass: pasivní zdvih basů až o 15 dB na 40 Hz (jen s Flat/EQ v poloze EQ).',
    'aux_treble': 'Aux Treble: pasivní zdvih výšek až o 18 dB na 16 kHz (jen s EQ).',
    'aux_gain': 'Aux Gain: zisk nástrojového vstupu až 30 dB (Low), 40 dB (High). Víc Gain může vstup přebudit – manuál to bere jako možnost zkreslení.',
    'aux_sens': 'Low / High: citlivost Aux vstupu, High = o 10 dB víc.',
    'aux_eq': 'Flat / EQ: Flat vyřadí Bass a Treble – rovná odezva nebo porovnání A/B.',
    'aux_bright': 'Norm / Bright: Bright přidá 10 dB na 2 kHz (s EQ). Tip z manuálu: Bright, Attack 3, Release 6 a Threshold na ~5 dB redukce ve špičkách.',
    'stereo_link': 'Stereo Link: kanál 1 řídí oba kanály, kompresor kanálu 2 se vypne. Manuál: na stereo zapni.',
    'big_link': 'Big Link: postranní řetězec méně reaguje na hluboké basy – basy se při kompresi tolik nestahují.',
}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H69.update({
        k + 'source': 'Source' + s + ': vstup Line, Mic, Mic +48V nebo Aux. +48V zapínej jen pro mikrofony, které ho potřebují. Při Aux i Mic zároveň manuál radí mikrofon do horního kanálu a Aux do dolního (menší přeslech).',
        k + 'mic_gain': 'Mic Gain' + s + ': zisk mikrofonního předzesilovače 0–66 dB po 6 dB. Když svítí Clip, uber.',
        k + 'phase': 'Phase' + s + ': otočí fázi zvoleného vstupu.',
        k + 'hpf': 'High Pass' + s + ': Off / 50 Hz / 100 Hz – odřízne hukot a rumble.',
        k + 'threshold': 'Threshold' + s + ': −20 dB až „nekonečno“ (bez komprese). Ratio nemá, kompresor má měkké koleno. Manuál: nastav podle požadované redukce na měřidle v GR.',
        k + 'attack': 'Attack' + s + ': 6 poloh 2, 8, 15, 25, 30, 50 ms; skutečný čas ovlivňuje i Release. Manuál: začni na 3 (střed).',
        k + 'release': 'Release' + s + ': 1–3 pevně 100 ms / 500 ms / 1 s, 4–5 poloautomatika 200 ms–2 s a 500 ms–5 s, 6 automatika 1–10 s. Manuál: začni na 6.',
        k + 'output': 'Output' + s + ': výstupní zisk ±20 dB – po nastavení Threshold jím vrať úroveň.',
        k + 'meter': 'VU / GR' + s + ': VU = výstupní úroveň (−10 až +10 dB vůči +4 dBu), GR = redukce zisku. Při nastavování manuál doporučuje GR.',
        k + 'mode': 'Norm / Bypass' + s + ': Norm = přes kompresor, Bypass = kompresor i elektronky mimo cestu.',
        k + 'sc_listen': 'S/C Listen' + s + ': poslech postranního řetězce – kontrola EQ zasunutého do side chain.',
    })
H70 = {
    'inst_gain': 'Instrument Gain: 0–10, až 25 dB zisku (s Boost 45 dB). Nástrojový vstup je jeden 1/4" jack pro přístroj.',
    'inst_bass': 'Instrument Bass: pasivní EQ kolem 50–100 Hz, 5 = rovně. Bass a Treble se navzájem ovlivňují.',
    'inst_treble': 'Instrument Treble: pasivní EQ kolem 5 kHz, 5 = rovně.',
    'inst_boost': 'Boost: přidá 20 dB zisku nástrojovému vstupu.',
    'inst_eq': 'E.Q: Off vyřadí Bass a Treble – rovná odezva nebo porovnání A/B.',
    'inst_bright': 'Bright: +12 dB kolem 2–8 kHz, zvuk jako z kytarového zesilovače.',
    'comp_link': 'Comp Link: oba kanály sdílí řízení komprese, kanál 1 je master a ovladače kompresoru kanálu 2 se neuplatní. Výstupní ovladače to nespojí.',
    'output_link': 'Output Link: spojí Mix, Gain a Bypass obou kanálů (ovládá je kanál 1).',
    'vu_pad': '+10dB Pad: posune stupnici VU – 0 dB na měřidle znamená +10 dB. Pro hlasité signály.',
}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H70.update({
        k + 'mic_gain': 'Mic Gain' + s + ': 0 až +66 dB po 6 dB. Mikrofonní stupeň je čistý – barvu manuál radí přidat až později.',
        k + 'select': 'Select' + s + ': Mic +48V / Mic 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument. Zátěž mikrofonu mění barvu – zkus všechny tři. +48V zapínej jen pro mikrofon, který ho potřebuje.',
        k + 'phase': 'Phase' + s + ': otočí fázi. Hodí se u dvou mikrofonů na jednom kabinetu, když se ruší – ověř v mono.',
        k + 'hpf': 'High Pass' + s + ': dolní propust 70 Hz, 12 dB/okt.',
        k + 'threshold': 'Threshold' + s + ': −40 až +20 dB, práh komprese.',
        k + 'ratio': 'Ratio' + s + ': 1:1 až 10:1, síla komprese nad prahem.',
        k + 'attack': 'Attack' + s + ': 0,2–100 ms, jak rychle kompresor chytí signál nad prahem.',
        k + 'release': 'Release' + s + ': 0,05–3,5 s, jak rychle se zisk vrací.',
        k + 'pgm': 'PGM' + s + ': release se přizpůsobuje signálu (programově závislý).',
        k + 'big': 'Big' + s + ': postranní řetězec méně reaguje na basy – basy zůstanou větší.',
        k + 'air': 'Air' + s + ': vrátí výšky, které silná komprese utlumí.',
        k + 'mix': 'Mix Wet/Dry' + s + ': paralelní komprese. Manuál: nejdřív dej Mix na 3–4, nastav kompresor a pak otáčením doprava přimíchávej.',
        k + 'gain': 'Gain' + s + ': výstupní úroveň kanálu (rozsah v dB manuál neuvádí).',
        k + 'bypass': 'Bypass' + s + ': hard-wire bypass – signál obejde FET, Mix i Gain. Porovnání s/bez.',
    })
HELP = {
    'drawmer.1969': {'source': 'Drawmer 1969 Operators Manual (© 2008), s. 5–8 (' + URL_69 + ')', 'controls': H69},
    'drawmer.1970': {'source': 'Drawmer 1970 Operator\'s Manual (© 2019), s. 6–9 (' + URL_70 + ')', 'controls': H70},
}
DB_NEW = [
    {'id': 'drawmer.1969', 'manufacturer': 'Drawmer', 'model': '1969', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil drawmer.1969 hotový – běh 1. 1. 2027 19:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1969 Operators Manual (© 2008), kopie u prodejce ' + URL_69,
     'note': 'dvoukanálový elektronkový kompresor s mic a Aux předzesilovačem, 30 ovladačů; Source polohy a Aux kanál odvozené (openQuestions).'},
    {'id': 'drawmer.1970', 'manufacturer': 'Drawmer', 'model': '1970', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil drawmer.1970 hotový – běh 1. 1. 2027 19:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1970 Operator\'s Manual (© 2019), kopie u prodejce ' + URL_70,
     'note': 'dvoukanálový FET kompresor + předzesilovač + nástrojový vstup, 37 ovladačů; rozsah výstupního Gain neuveden.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1969(), d1970()]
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
        nid = {x['id'] for x in DB_NEW}
        db['devices'] = [x for x in db['devices'] if x['id'] not in nid] + DB_NEW
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        ids_c = [x['id'] for x in p['controls']]
        miss = [x for x in ids_c if x not in h]
        extra = [x for x in h if x not in ids_c]
        dup = len(ids_c) - len(set(ids_c))
        print(p['id'], len(ids_c), 'bez napovedy:', miss, 'navic:', extra, 'dup:', dup)
