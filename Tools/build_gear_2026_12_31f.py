# Vlastni kresba panelu + profil (beh 31. 12. 2026, 12:16 UTC = 13:16 Praha): Tube-Tech MEC 1A Recording Channel
# (elektronkovy kanalovy pas: mikrofonni predzesilovac MP 1A + EQ + opto kompresor, 19" 2U).
# Hodnoty VYHRADNE podle manualu MEC 1A (Lydkraft ApS, kod v zapati 980112, s. 5 980810), s. 1-4,
# kopie manualsdir.com/manuals/742807/tube-tech-mec-1a-recording-channel.html a
# soundland.de/media/pdf/49/c7/ed/a_269608_tubetechmec1a.pdf (+ spec sheet), ověřeno proti www.tube-tech.com/mec1a-recording-channel/.
# Rozmisteni na panelu manual neuvadi -> kresba orientacni (poradi jako v textu manualu), layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742807/tube-tech-mec-1a-recording-channel.html'
URL_S = 'soundland.de/media/pdf/49/c7/ed/a_269608_tubetechmec1a.pdf'
SRC = ('TUBE-TECH MEC 1A Recording Channel – manuál (Lydkraft ApS, kód v zápatí 980112), s. 1–4, kopie ' + URL_M +
       ' a ' + URL_S + ' (vč. Tech Spec Sheet); ověřeno proti www.tube-tech.com/mec1a-recording-channel/ (čteno 31. 12. 2026)')

COARSE = ['+20 dB', '+30 dB', '+40 dB', '+50 dB', '+60 dB']          # s. 2
FINE = ['%d dB' % g if g == 0 else '+%d dB' % g for g in range(0, 11)]   # s. 2, po 1 dB
LOWCUT = ['Off', '20 Hz', '40 Hz']                                    # s. 2
LSF = ['20 Hz', '30 Hz', '50 Hz', '70 Hz', '100 Hz', '160 Hz']        # s. 3
MIDF = ['40 Hz', '60 Hz', '80 Hz', '130 Hz', '250 Hz', '500 Hz', '1 kHz', '1.6 kHz', '2.5 kHz', '4 kHz', '7 kHz', '10 kHz']   # s. 3
HSF = ['4 kHz', '6 kHz', '8 kHz', '12 kHz', '18 kHz', '26 kHz']       # s. 3
BC = ['Boost', 'Cut']


def mec1a():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (200, 40), 'TUBE-TECH  MEC 1A', font(22), ink)
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-135, a1=135); text_c(d, (x, y - r - 28), name.upper(), font(14), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note), group=grp))

    def kn(cid, name, grp, x, y, r, note, mn='', mx=''):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 28), name.upper(), font(14), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx), group=grp))

    def tg(cid, name, grp, x, y, note):
        push(d, x, y, '', ink, w=30, h=54); text_c(d, (x, y + 46), name.upper(), font(13), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=30, h=54))

    P, E, K, O = 'Mic Preamp', 'Equalizer', 'Compressor', 'Output'
    sw('gain_coarse', 'Gain', P, 150, 180, 46, COARSE, 'Hrubý zisk +20 až +60 dB po 10 dB (s. 2).')
    sw('gain_fine', 'Fine Gain', P, 300, 180, 36, FINE, 'Jemný zisk 0 až +10 dB po 1 dB (s. 2).')
    sw('low_cut', 'Low Cut', P, 150, 340, 30, LOWCUT, 'Off, 20 Hz (12 dB/okt), 40 Hz (6 dB/okt) (s. 2).')
    tg('phantom', 'Phantom', P, 260, 330, '+48 V pro mikrofon přes dva odpory 6,81 kΩ (s. 2).')
    tg('pad', 'Pad', P, 330, 330, '0 dB nebo −20 dB před mikrofonním transformátorem (s. 2).')
    tg('phase', 'Phase', P, 400, 330, 'Otočení fáze – manuál jen uvádí „switchable phase reverse“ (s. 1), typ prvku neuvádí.')
    sw('ls_freq', 'Low Shelf Hz', E, 520, 180, 34, LSF, 'Kmitočet dolního shelfu 20–160 Hz, 6 poloh (s. 3).')
    kn('ls_gain', 'Low Gain', E, 520, 340, 34, 'Zisk dolního shelfu plynule 0 až 15 dB, směr volí Boost/Cut (s. 2).', mn='0 dB', mx='15 dB')
    sw('ls_bc', 'Boost/Cut', E, 640, 340, 22, BC, 'Zda Low Gain zesiluje, nebo zeslabuje (s. 3).')
    sw('mid_freq', 'Mid Hz', E, 780, 180, 40, MIDF, 'Kmitočet středového pásma 40 Hz – 10 kHz, 12 poloh (s. 3).')
    kn('mid_gain', 'Mid Gain', E, 780, 340, 34, 'Zisk středů plynule 0 až 20 dB, směr volí Boost/Cut (s. 3).', mn='0 dB', mx='20 dB')
    kn('mid_bw', 'BW', E, 920, 180, 30, 'Šířka pásma středů plynule od Sharp po Broad (s. 3).', mn='Sharp', mx='Broad')
    sw('mid_bc', 'Boost/Cut', E, 920, 340, 22, BC, 'Zda Mid Gain zesiluje, nebo zeslabuje (s. 3).')
    sw('hs_freq', 'High Shelf kHz', E, 1060, 180, 34, HSF, 'Kmitočet horního shelfu 4–26 kHz, 6 poloh (s. 3).')
    kn('hs_gain', 'High Gain', E, 1060, 340, 34, 'Zisk horního shelfu plynule 0 až 15 dB, směr volí Boost/Cut (s. 3).', mn='0 dB', mx='15 dB')
    sw('hs_bc', 'Boost/Cut', E, 1180, 340, 22, BC, 'Zda High Gain zesiluje, nebo zeslabuje (s. 3).')
    tg('eq_in', 'EQ In', E, 1180, 180, 'Zapíná a vypíná kmitočtovou síť ekvalizéru (s. 3).')
    kn('ratio', 'Ratio', K, 1320, 180, 34, 'Poměr komprese plynule 1,5:1 až 10:1 (s. 3).', mn='1.5:1', mx='10:1')
    kn('threshold', 'Threshold', K, 1320, 340, 34, 'Práh plynule off až −20 dBu (s. 3, spec sheet).', mn='Off', mx='-20 dBu')
    kn('attack', 'Attack', K, 1460, 180, 30, 'Náběh plynule 1–100 ms (platí v poloze Manual) (s. 3–4).', mn='1 ms', mx='100 ms')
    kn('release', 'Release', K, 1460, 340, 30, 'Uvolnění plynule 0,07–2,5 s (s. 4; spec sheet uvádí 60 ms – 2 s).', mn='0.07 s', mx='2.5 s')
    sw('att_rel', 'Att/Rel', K, 1580, 180, 22, ['Fixed', 'Manual'], 'Fixed = attack 1 ms / release 50 ms, Manual = podle knobů (s. 4).')
    sw('link', 'Link', K, 1580, 340, 24, ['Link 1', 'Off', 'Link 2'], 'Propojení více kompresorů na sběrnici 1 nebo 2, střed = samostatně (s. 4).')
    tg('comp_in', 'Comp In', K, 1690, 180, 'Vypíná postranní řetězec kompresoru (s. 3).')
    kn('output_gain', 'Output Gain', O, 1830, 260, 44, 'Výstupní úroveň plynule off až +10 dB, dorovnání po kompresi (s. 2, 4).', mn='Off', mx='+10 dB')
    sw('meter', 'Meter', O, 1960, 340, 22, ['Compression', 'Output'], 'VU ukazuje stažení (Compression) nebo výstup, 0 VU = +4 dBm (Output) (s. 4).')
    sw('routing', 'EQ-Comp', O, 1960, 180, 22, ['EQ-COMP', 'COMP-EQ'], 'Pořadí: EQ → kompresor, nebo kompresor → EQ (s. 4).')
    d.rectangle((2060, 120, 2300, 300), fill=(225, 205, 150), outline=ink, width=2); text_c(d, (2180, 210), 'VU', font(28), (40, 40, 40))
    save(img, 'mec1a.jpg')
    return dict(id='tubetech.mec1a', name='Tube-Tech MEC 1A', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', kind='preamp', category='mixing',
                w=W, h=H, image='mec1a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu MEC 1A, rozmístění orientační (pořadí podle textu manuálu) – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Release: manuál s. 4 „0,07 až 2,5 s“ (uloženo) × Tech Spec Sheet „60 ms až 2 s“.',
                               'Threshold: manuál s. 3 „off to −20 dBm“ × spec sheet „off to −20 dBu“ (uloženo dBu). Mid gain: s. 3 „0 až 20 dB“ (uloženo) × soundland „±12 dB nebo ±20 dB“.',
                               'Typ prvku Phase, Low Cut, Boost/Cut a EQ-COMP manuál neuvádí (jen „switch“/„position“); DI vstup (+10 až +60 dB) – umístění neuvedeno, neukládá se. Rozmístění na panelu a síťový vypínač neuvedeny.'],
                controls=c)


HELP_C = {
    'gain_coarse': 'Gain: hrubý zisk mikrofonního předzesilovače +20 až +60 dB po 10 dB. Spolu s Fine Gain dává +20 až +70 dB (DI vstup +10 až +60 dB).',
    'gain_fine': 'Fine Gain: jemné doladění zisku 0 až +10 dB po 1 dB, přičítá se k hrubému Gain.',
    'low_cut': 'Low Cut: odřízne basy – Off, 20 Hz (12 dB/okt) nebo 40 Hz (6 dB/okt). Platí pro mikrofon i DI.',
    'phantom': 'Phantom: zapíná fantomové napájení +48 V pro kondenzátorové mikrofony (přes dva odpory 6,81 kΩ).',
    'pad': 'Pad: útlum −20 dB před mikrofonním transformátorem, na hlasité zdroje. Jinak 0 dB.',
    'phase': 'Phase: otočení fáze (manuál uvádí přepínatelné otočení fáze).',
    'ls_freq': 'Low Shelf Hz: kmitočet dolního shelfu – 20, 30, 50, 70, 100 nebo 160 Hz (bod 3 dB od maxima/minima).',
    'ls_gain': 'Low Gain: zisk dolního shelfu plynule 0 až 15 dB. Zda zesiluje, nebo zeslabuje, určuje přepínač Boost/Cut.',
    'ls_bc': 'Boost/Cut (Low): určuje, zda Low Gain basy zesiluje (Boost), nebo zeslabuje (Cut).',
    'mid_freq': 'Mid Hz: kmitočet středového pásma – 40, 60, 80, 130, 250, 500 Hz, 1, 1.6, 2.5, 4, 7 nebo 10 kHz.',
    'mid_gain': 'Mid Gain: zisk středového pásma plynule 0 až 20 dB, směr určuje Boost/Cut.',
    'mid_bw': 'BW: šířka středového pásma plynule od úzké (Sharp) po širokou (Broad).',
    'mid_bc': 'Boost/Cut (Mid): určuje, zda Mid Gain středy zesiluje, nebo zeslabuje.',
    'hs_freq': 'High Shelf kHz: kmitočet horního shelfu – 4, 6, 8, 12, 18 nebo 26 kHz.',
    'hs_gain': 'High Gain: zisk horního shelfu plynule 0 až 15 dB, směr určuje Boost/Cut.',
    'hs_bc': 'Boost/Cut (High): určuje, zda High Gain výšky zesiluje, nebo zeslabuje.',
    'eq_in': 'EQ In: zapíná a vypíná kmitočtovou síť ekvalizéru (porovnání s EQ a bez EQ).',
    'ratio': 'Ratio: poměr komprese plynule od 1,5:1 do 10:1.',
    'threshold': 'Threshold: práh komprese plynule od off do −20 dBu. Prahem se rozumí bod, kde se zisk sníží o 1 dB.',
    'attack': 'Attack: náběh 1–100 ms. Působí jen v poloze Att/Rel = Manual.',
    'release': 'Release: uvolnění 0,07–2,5 s (spec sheet uvádí 60 ms – 2 s). Působí jen v poloze Att/Rel = Manual.',
    'att_rel': 'Att/Rel: Fixed = pevný attack 1 ms a release 50 ms; Manual = attack a release podle knobů.',
    'link': 'Link: propojí více kompresorů na sběrnici 1 nebo 2 (mezi sběrnicemi není rozdíl). Střední poloha Off = kompresor pracuje samostatně.',
    'comp_in': 'Comp In: zapíná a vypíná kompresor (vypíná jeho postranní řetězec).',
    'output_gain': 'Output Gain: výstupní úroveň plynule off až +10 dB, slouží k dorovnání hlasitosti ztracené kompresí.',
    'meter': 'Meter: Compression = VU ukazuje stažení (v klidu 0 VU), Output = úroveň na výstupu (0 VU = +4 dBm). Manuál radí nechávat na Compression – v poloze Output může vznikat zkreslení.',
    'routing': 'EQ-Comp: pořadí bloků – EQ-COMP = předzesilovač → EQ → kompresor, COMP-EQ = předzesilovač → kompresor → EQ.',
}
HELP = {'tubetech.mec1a': {'source': 'Manuál TUBE-TECH MEC 1A (Lydkraft ApS, 980112), s. 1–4 (' + URL_M + '; ' + URL_S + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.mec1a', 'manufacturer': 'Tube-Tech', 'model': 'MEC 1A', 'kind': 'preamp', 'format': '19" 2U',
          'status': 'profil tubetech.mec1a hotový – běh 31. 12. 13:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál MEC 1A (Lydkraft ApS, 980112), kopie ' + URL_M + ' a ' + URL_S,
          'note': '26 ovladačů (předzesilovač, EQ, kompresor, výstup); rozpory Release/Threshold/Mid gain a DI v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [mec1a()]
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
        db['devices'] = [x for x in db['devices'] if x['id'] != DB_NEW['id']] + [DB_NEW]
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
