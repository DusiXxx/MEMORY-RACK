# Vlastni kresba panelu + profil (beh 1. 1. 2027, 14:16 UTC = 15:16 Praha): Drawmer 1978 a Drawmer 1979.
# Hodnoty VYHRADNE podle oficialnich Operator's Manual:
#  - 1978 Stereo Tone Shaping FET Compressor, (c) 2015, schema "1978 ver 01 B 22/03/16", s. 6-8,
#    kopie u distributora www.avc-group.com/assets/products/Drawmer/pdf/drawmer-um-1978.pdf
#  - 1979 Channel Strip, (c) 2025, schema "1979 ver 01 A 27/10/25", s. 6-9,
#    www.drawmer.com/uploads/manuals/1979_operators_manual.pdf
# Manualy nepopisuji rozmisteni ani typ vetsiny potenciometru -> layoutVerified=False, verified=False,
# fotka kresbu necte. Cisla stran odvozena z textu PDF (+-1).
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01j.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, vu
from build_pro_panels import knob, rotary, knob_ticks

URL_78 = 'www.avc-group.com/assets/products/Drawmer/pdf/drawmer-um-1978.pdf'
URL_79 = 'www.drawmer.com/uploads/manuals/1979_operators_manual.pdf'
SRC_78 = ('Drawmer 1978 – „Stereo Tone Shaping FET Compressor Operator\'s Manual“ (© 2015 Drawmer Electronics Ltd., schéma „1978 ver 01 B 22/03/16“), Control Description s. 6–8, oficiální manuál, kopie u distributora ' +
          URL_78 + ' (čteno 1. 1. 2027)')
SRC_79 = ('Drawmer 1979 – „Channel Strip Operator\'s Manual“ (© 2025 Drawmer Electronics Ltd., schéma „1979 ver 01 A 27/10/25“), Control Description s. 6–9, oficiální PDF ' +
          URL_79 + ' (čteno 1. 1. 2027)')

LF_78 = ['Shelf 60', 'Shelf 125', 'Shelf 250', 'Shelf 500', 'Bell 200 Hz', 'Bell 400 Hz']
HF_78 = ['Bell 3', 'Bell 6', 'Shelf 2 kHz', 'Shelf 4 kHz', 'Shelf 8 kHz', 'Shelf 16 kHz']
SEL_79 = ['+48V', 'Mic 200 Ω', 'Mic 600 Ω', 'Mic 2.4 kΩ', 'Line', 'Instrument']
GAIN_79 = ['%d dB' % (6 * i) for i in range(12)]
LOWCUT_79 = ['Off', '30 Hz', '80 Hz', '110 Hz']


def toggle(cid, name, grp, x, y, opts, note):
    n = len(opts)
    pts = [[x, y - 26 + i * (52 // (n - 1))] for i in range(n)]
    return dict(id=cid, name=name, group=grp, type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=pts, colour='#d8d8d8'))


class Panel:
    def __init__(self, title, col=(30, 30, 34), ink=(235, 235, 235)):
        self.W, self.H = 2400, 221
        self.ink = ink
        self.img = Image.new('RGB', (self.W, self.H), col); self.d = ImageDraw.Draw(self.img)
        rack_holes(self.d, self.W, self.H, (10, 10, 10), (110, 110, 110))
        text_c(self.d, (150, 40), title, font(20), ink)
        self.c = []

    def kn(self, cid, name, grp, x, note, mn, mx, ce=''):
        d, ink, y, r = self.d, self.ink, 125, 20
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        text_c(d, (x - 24, y + r + 16), mn, font(9), ink); text_c(d, (x + 24, y + r + 16), mx, font(9), ink)
        self.c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False), group=grp))

    def st(self, cid, name, grp, x, opts, note):
        d, ink, y, r = self.d, self.ink, 125, 18
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        self.c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=False), group=grp))

    def sw(self, cid, name, grp, x, opts, note):
        d, ink = self.d, self.ink
        d.rectangle((x - 8, 95, x + 8, 155), outline=ink, width=1); text_c(d, (x, 72), name.upper(), font(9), ink)
        for i, o in enumerate(opts):
            text_c(d, (x + 34, 99 + i * (52 // (len(opts) - 1))), o.upper(), font(8), ink)
        self.c.append(toggle(cid, name, grp, x, 125, opts, note))


def d1978():
    p = Panel('DRAWMER 1978')
    g = 'Compressor'
    p.kn('threshold', 'Threshold', g, 300, 'THRESHOLD: úroveň, nad kterou se uplatní redukce zisku; rozsah v textu PDF „40.0dB – +20dB“ (znaménko dolní meze nečitelné), s. 6.', '', '+20 dB')
    p.kn('ratio', 'Ratio', g, 390, 'RATIO: 1:1 až 10:1, míra komprese po překročení oblasti „soft knee“ (s. 6).', '1:1', '10:1')
    p.kn('attack', 'Attack', g, 480, 'ATTACK: 0,2 ms až 100 ms, jak rychle kompresor reaguje na signál nad prahem (s. 6).', '0.2 ms', '100 ms')
    p.kn('release', 'Release', g, 570, 'RELEASE: 0,05 s až 3,5 s, jak rychle se zisk po poklesu pod práh vrací (s. 6).', '0.05 s', '3.5 s')
    g = 'Character'
    p.sw('release_curve', 'Release Curve', g, 680, ['Log', 'Linear'], 'RELEASE CURVE: v poloze ven klasický logaritmický release, zapnuto lineární (s. 7).')
    p.sw('channel_link', 'Channel Link', g, 760, ['Normal', 'Wide'], 'CHANNEL LINK: Wide = před postranním řetězcem se L a P sečtou jen částečně – širší stereo (s. 7).')
    p.sw('pgm', 'PGM', g, 840, ['Off', 'PGM'], 'PGM: omezí „pumpování“ při silné kompresi (s. 7).')
    p.sw('smooth', 'Smooth', g, 920, ['Off', 'Smooth'], 'SMOOTH: přidá obvod, který zpomalí počátek release (s. 7).')
    p.kn('saturation', 'Saturation', 'Saturation', 1020, 'SATURATION LEVEL: 0 až 10, přidává 2. a 3. harmonickou (s. 7).', '0', '10')
    g = 'Shaping'
    p.st('lf_freq', 'L.F. Frequency', g, 1120, LF_78, 'L.F. FREQUENCY: Shelf 60 / 125 / 250 / 500, Bell 200 / 400 Hz – kmitočet, na kterém působí L.F. Level (s. 7). Jednotky u Shelf v manuálu neuvedeny.')
    p.kn('lf_level', 'L.F. Level', g, 1210, 'L.F. LEVEL: 0 až 10; čím víc, tím méně postranní řetězec reaguje na basy (s. 7).', '0', '10')
    p.st('hf_freq', 'H.F. Frequency', g, 1300, HF_78, 'H.F. FREQUENCY: Bell 3 / 6, Shelf 2 / 4 / 8 / 16 kHz (s. 7–8). Jednotky u Bell v manuálu neuvedeny.')
    p.kn('hf_level', 'H.F. Level', g, 1390, 'H.F. LEVEL: 0 až 10; čím víc, tím méně postranní řetězec reaguje na výšky (s. 8).', '0', '10')
    p.sw('shaping_in', 'Shaping In', g, 1470, ['Off', 'On'], 'IN: zapíná/vypíná tvarování (obchází postranní řetězec) pro porovnání A/B (s. 8).')
    g = 'Output'
    p.kn('mix', 'Mix', g, 1570, 'MIX: plynule mísí nekomprimovaný (Dry) a komprimovaný (Wet) signál – paralelní komprese (s. 8).', 'Dry', 'Wet')
    p.kn('gain', 'Gain', g, 1660, 'GAIN: výstupní zisk −20 až +10 dB (s. 8).', '-20 dB', '+10 dB')
    p.sw('bypass', 'Bypass', g, 1740, ['Off', 'On'], 'BYPASS: plně symetrický „hard-wire“ bypass, vstup přímo na výstup (s. 8).')
    vu(p.d, 1800, 70, 1960, 165, (235, 205, 80), (20, 20, 20), 'L')
    vu(p.d, 1980, 70, 2140, 165, (235, 205, 80), (20, 20, 20), 'R')
    p.sw('meter_pad', '+10dB Pad', 'Meters', 2210, ['VU', '+10 dB'], '+10dB PAD: VU měřidla ukazují normální výstupní úroveň, nebo posunutou o 10 dB (s. 8).')
    save(p.img, 'drawmer_1978.jpg')
    return dict(id='drawmer.1978', name='Drawmer 1978', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='drawmer_1978.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1978, rozmístění a pořadí orientační – z fotky se nečte. VU měřidla a LED GR se neukládají.',
                sources=[SRC_78],
                openQuestions=['Rozmístění a pořadí manuál neuvádí. Pošli fotku zepředu.',
                               'Threshold: dolní mez v PDF čtena jako „40.0dB“ bez jasného znaménka – ověř na panelu.',
                               'L.F./H.F. Frequency: nejasné, zda Shelf/Bell je jeden přepínač se 6 polohami, nebo zvlášť; jednotky u Shelf 60–500 a Bell 3/6 neuvedeny.',
                               'Typy potenciometrů a směr stupnic manuál neuvádí (uloženo vlevo = min).'],
                controls=p.c)


def d1979():
    p = Panel('DRAWMER 1979')
    g = 'Preamp'
    p.st('select', 'Select', g, 300, SEL_79, 'SELECT: šestipolohový přepínač zdroje +48V / Mic 200 Ω / Mic 600 Ω / Mic 2,4 kΩ / Line / Instrument; u mikrofonu nastavuje zatěžovací impedanci (s. 6). +48V rozsvítí červenou LED.')
    p.sw('phase', 'Phase Reverse', g, 390, ['Off', 'On'], 'PHASE REVERSE: otočí polaritu signálu (s. 6).')
    p.st('gain', 'Gain', g, 480, GAIN_79, 'GAIN: dvanáctipolohový přepínač po 6 dB, 0 až +66 dB (Mic); Instrument/Line má automatický pad 24 dB, tj. −24 až +42 dB (s. 6).')
    p.st('low_cut', 'Low Cut', g, 570, LOWCUT_79, 'LOW CUT: dva spínače nastaví Off / 30 / 80 / 110 Hz, 6 dB/okt.; oba zapnuté = 110 Hz (s. 7).')
    p.sw('lift', 'Lift', g, 650, ['Off', 'On'], 'LIFT: přidá zisk tichým signálům (do 10 dB mezi 0 a −30 dB, pod −30 dB 10 dB), nad 0 dB bez vlivu; pevné parametry (s. 7).')
    g = 'EQ'
    p.kn('low_freq', 'Low Freq', g, 750, 'LOW BAND FREQUENCY: 50 Hz–700 Hz, plynule; střed pásma zdvihu/potlačení (s. 7).', '50 Hz', '700 Hz')
    p.kn('low_gain', 'Low Cut/Boost', g, 840, 'LOW BAND CUT/BOOST: −12 až +12 dB (s. 7).', '-12 dB', '+12 dB', '0')
    p.kn('mid_freq', 'Mid Freq', g, 930, 'MID BAND FREQUENCY: 75 Hz–10 kHz (s. 7).', '75 Hz', '10 kHz')
    p.sw('mid_bw', 'Mid Bandwidth', g, 1010, ['Narrow', 'Wide'], 'MID BAND BANDWIDTH: spínač neaktivní = velmi úzké, aktivní = široké (s. 7–8).')
    p.kn('mid_gain', 'Mid Cut/Boost', g, 1090, 'MID BAND CUT/BOOST: −12 až +12 dB (s. 8).', '-12 dB', '+12 dB', '0')
    p.kn('high_freq', 'High Freq', g, 1180, 'HIGH BAND FREQUENCY: 1,25 kHz–12 kHz (s. 8).', '1.25 kHz', '12 kHz')
    p.kn('high_gain', 'High Cut/Boost', g, 1270, 'HIGH BAND CUT/BOOST: −12 až +12 dB (s. 8).', '-12 dB', '+12 dB', '0')
    p.sw('eq_in', 'EQ', g, 1350, ['Off', 'On'], 'EQ: hard-wire bypass sekce EQ (s. 8).')
    p.sw('swap', 'Swap', g, 1420, ['Off', 'On'], 'SWAP: pořadí Gain–EQ–Comp–Output, nebo kompresor před EQ (s. 8).')
    g = 'Compressor'
    p.kn('threshold', 'Threshold', g, 1510, 'THRESHOLD: −30 dB až +20 dB, úroveň, nad kterou se uplatní redukce zisku (s. 8).', '-30 dB', '+20 dB')
    p.kn('ratio', 'Ratio', g, 1600, 'RATIO: 1:1 až 20:1 (s. 8).', '1:1', '20:1')
    p.kn('attack', 'Attack', g, 1690, 'ATTACK: 0,2 ms až 200 ms (s. 8).', '0.2 ms', '200 ms')
    p.kn('release', 'Release', g, 1780, 'RELEASE: 0,01 s až 2,5 s (s. 8–9).', '0.01 s', '2.5 s')
    p.sw('comp_in', 'Comp', g, 1860, ['Off', 'On'], 'COMP: hard-wire bypass sekce kompresoru (s. 9).')
    g = 'Output'
    p.kn('mix', 'Mix', g, 1950, 'MIX: plynule mísí nekomprimovaný (Dry) a komprimovaný (Wet) signál (s. 9).', 'Dry', 'Wet')
    p.kn('out_gain', 'Gain', g, 2040, 'GAIN (Output): −10 dB až +20 dB (s. 9).', '-10 dB', '+20 dB')
    p.sw('bypass', 'Bypass', g, 2120, ['Off', 'On'], 'BYPASS: plně symetrický hard-wire bypass, předzesilovač přímo na výstup (s. 9).')
    p.sw('meter_pad', '+10dB Pad', 'Meter', 2200, ['VU', 'VU +10 dB'], '+10dB PAD: při VU +10 dB znamená 0 na měřidle skutečnou úroveň +10 dB (s. 9).')
    save(p.img, 'drawmer_1979.jpg')
    return dict(id='drawmer.1979', name='Drawmer 1979 Channel Strip', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='preamp', category='mixing',
                w=p.W, h=p.H, image='drawmer_1979.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1979 (2025), rozmístění a pořadí orientační – z fotky se nečte. VU měřidlo, LED GR a +48V se neukládají.',
                sources=[SRC_79],
                openQuestions=['Rozmístění a pořadí manuál neuvádí (jen čísla popisků bez obrázku). Pošli fotku zepředu.',
                               'Low Cut: manuál popisuje dva spínače, jejichž kombinace dá Off/30/80/110 Hz; uloženo jako jeden výběr se 4 polohami.',
                               'Gain: popisky poloh uloženy v režimu Mic (0–66 dB); v Instrument/Line je o 24 dB méně.',
                               'Typy potenciometrů Threshold/Ratio/Attack/Release/Gain a směr stupnic manuál neuvádí (uloženo vlevo = min).'],
                controls=p.c)


HELP = {
    'drawmer.1978': {'source': 'Drawmer 1978 Operator\'s Manual (© 2015), s. 6–8 (' + URL_78 + ')', 'controls': {
        'threshold': 'Threshold: práh, nad kterým kompresor začne stlačovat; horní mez +20 dB. Nižší práh = víc komprese.',
        'ratio': 'Ratio: 1:1 (bez komprese) až 10:1. Kompresor má „soft knee“, takže přechod do komprese je plynulý.',
        'attack': 'Attack: 0,2–100 ms. Rychlý attack chytí špičky, pomalejší nechá projít transienty.',
        'release': 'Release: 0,05–3,5 s, návrat zisku po poklesu pod práh.',
        'release_curve': 'Release Curve: vypnuto = klasický logaritmický release, zapnuto = lineární.',
        'channel_link': 'Channel Link: Normal = plné spojení kanálů; Wide = L a P se před postranním řetězcem sčítají jen částečně, stereo obraz zůstane širší.',
        'pgm': 'PGM: režim pro celý mix, omezí „pumpování“ při silné kompresi.',
        'smooth': 'Smooth: zpomalí počátek release – hladší, méně slyšitelná komprese.',
        'saturation': 'Saturation: 0–10, přidává 2. a 3. harmonickou (barva, „teplo“). Při přebuzení se podsvícení VU mění ze žluté na červenou.',
        'lf_freq': 'L.F. Frequency: kmitočet, na který míří L.F. Level – Shelf 60/125/250/500 nebo Bell 200/400 Hz.',
        'lf_level': 'L.F. Level: 0–10; čím víc, tím méně kompresor reaguje na basy (kopák ho tolik nestáhne).',
        'hf_freq': 'H.F. Frequency: kmitočet, na který míří H.F. Level – Bell 3/6 nebo Shelf 2/4/8/16 kHz.',
        'hf_level': 'H.F. Level: 0–10; čím víc, tím méně kompresor reaguje na výšky.',
        'shaping_in': 'Shaping In: zapne tvarování postranního řetězce; vypnutím porovnáš A/B.',
        'mix': 'Mix: poměr suchého (nekomprimovaného) a komprimovaného signálu – paralelní komprese.',
        'gain': 'Gain: výstupní zisk −20 až +10 dB, vrátí úroveň ztracenou kompresí.',
        'bypass': 'Bypass: hard-wire bypass, vstup jde rovnou na výstup. VU pak ukazují vstupní úroveň.',
        'meter_pad': '+10dB Pad: VU ukazují normální výstupní úroveň, nebo posunutou o 10 dB (pro horké signály).'}},
    'drawmer.1979': {'source': 'Drawmer 1979 Operator\'s Manual (© 2025), s. 6–9 (' + URL_79 + ')', 'controls': {
        'select': 'Select: zdroj +48V / Mic 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument (nástrojový jack vpředu). U mikrofonu mění zatěžovací impedanci = barvu. +48V zapínej jen u mikrofonu, který fantom potřebuje.',
        'phase': 'Phase Reverse: otočí polaritu signálu.',
        'gain': 'Gain: zesílení po 6 dB, 0 až +66 dB pro mikrofon; u Instrument/Line je automatický pad 24 dB (−24 až +42 dB).',
        'low_cut': 'Low Cut: dolní propust Off / 30 / 80 / 110 Hz, 6 dB/okt. (dva spínače; oba = 110 Hz).',
        'lift': 'Lift: zdvihne tiché pasáže až o 10 dB, signál nad 0 dB nechá být. Parametry jsou pevné.',
        'low_freq': 'Low Freq: 50–700 Hz, střed dolního pásma EQ.',
        'low_gain': 'Low Cut/Boost: ±12 dB v dolním pásmu; jemně pro mastering i výrazně.',
        'mid_freq': 'Mid Freq: 75 Hz–10 kHz, střed středního pásma.',
        'mid_bw': 'Mid Bandwidth: vypnuto = velmi úzké pásmo (chirurgické zásahy), zapnuto = široké.',
        'mid_gain': 'Mid Cut/Boost: ±12 dB ve středním pásmu.',
        'high_freq': 'High Freq: 1,25–12 kHz, střed horního pásma.',
        'high_gain': 'High Cut/Boost: ±12 dB v horním pásmu.',
        'eq_in': 'EQ: hard-wire zapnutí/vyřazení celé sekce EQ.',
        'swap': 'Swap: vypnuto = Gain → EQ → Comp → Output; zapnuto = kompresor před EQ.',
        'threshold': 'Threshold: −30 až +20 dB, práh, nad kterým kompresor stlačuje.',
        'ratio': 'Ratio: 1:1 až 20:1 (manuál: 4:1 mírná, 8:1 silná, 10:1 blízko limiteru).',
        'attack': 'Attack: 0,2–200 ms, rychlost reakce na signál nad prahem.',
        'release': 'Release: 0,01–2,5 s, návrat zisku po poklesu pod práh.',
        'comp_in': 'Comp: hard-wire zapnutí/vyřazení kompresoru.',
        'mix': 'Mix: poměr suchého a komprimovaného signálu (paralelní komprese).',
        'out_gain': 'Gain (výstup): −10 až +20 dB; manuál: nastav, aby se výstup požadované úrovni blížil jen ve špičkách.',
        'bypass': 'Bypass: hard-wire bypass – předzesilovač jde rovnou na výstup (bez EQ a kompresoru).',
        'meter_pad': '+10dB Pad: ve VU +10 dB znamená 0 na měřidle skutečnou úroveň +10 dB.'}},
}

DB_NEW = [
    {'id': 'drawmer.1978', 'manufacturer': 'Drawmer', 'model': '1978', 'kind': 'compressor', 'format': '19" 1U',
     'status': 'profil drawmer.1978 hotový – běh 1. 1. 2027 15:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1978 Operator\'s Manual (© 2015), ' + URL_78,
     'note': 'stereo FET kompresor s tvarováním side chain, 18 ovladačů; Threshold dolní mez a Shelf/Bell nejasné (openQuestions).'},
    {'id': 'drawmer.1979', 'manufacturer': 'Drawmer', 'model': '1979 Channel Strip', 'kind': 'preamp', 'format': '19" 1U',
     'status': 'profil drawmer.1979 hotový – běh 1. 1. 2027 15:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1979 Operator\'s Manual (© 2025), oficiální PDF ' + URL_79,
     'note': 'předzesilovač + 3pásmový EQ + kompresor, 23 ovladačů; Low Cut = 2 spínače uložené jako jeden výběr.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1978(), d1979()]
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
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
