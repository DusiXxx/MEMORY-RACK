# Vlastni kresby panelu + profily: dbx 160A, Tube-Tech CL 1B (prosinec 2026).
# Hodnoty (rozsahy, polohy prepinacu) VYHRADNE podle manualu vyrobce - zdroj je v kazdem profilu.
# Co manual nerika (presne rozmisteni, potisk mezi krajnimi hodnotami), se NEvymysli: rozmisteni je orientacni
# (layoutVerified = False), hodnota se uklada jako poloha a je to v openQuestions.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12.py   # nakresli obrazky a doplni / nahradi profily v Assets/profiles.json
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, rack_holes, vu, save, OUT
from build_pro_panels import knob, button, knob_ticks, push

def lever(cid, name, x, y, options, pts, note, labels, d, ink, verified=True, r=40):
    d.ellipse((x - 22, y - 22, x + 22, y + 22), fill=(150, 150, 154), outline=(70, 70, 74), width=2)
    for (px, py), lab in zip(pts, labels):
        if lab: text_c(d, (px + (px - x) * 0.9, py + (py - y) * 0.75), lab, font(22), ink)
    return dict(id=cid, name=name, group='', type='selector', options=options, verified=verified, note=note,
                x=x, y=y, r=r, draw=dict(kind='vlever', points=pts, colour='#e8e8e8'))

# ---------------------------------------------------------------------------------- dbx 160A (1U)
def dbx160a():
    W, H = 2400, 221
    img = Image.new('RGB', (W, H), (34, 34, 36)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 84), width=3)
    rack_holes(d, W, H, (10, 10, 10), (90, 90, 94))
    ink = (230, 230, 226)
    c = []
    text_c(d, (230, 60), 'dbx', font(64), ink); text_c(d, (230, 130), '160A', font(40), ink)
    text_c(d, (230, 180), 'COMPRESSOR / LIMITER', font(18), ink)
    for cid, name, x, note in (('bypass', 'BYPASS', 430, 'Hard-wire bypass: vstup jde beze změny na výstup i bez napájení; LED svítí v bypassu (manuál dbx 160A).'),
                               ('slave', 'SLAVE', 540, 'Stereo spojení dvou 160A (kabel STEREO STRAPPING vzadu); LED = tento kus řídí druhý (master) (manuál).')):
        push(d, x, 105, name, ink, w=56, h=40); c.append(button(cid, name, x, 105, note, colour='#ff3b2a', w=56, h=40))
    knob_ticks(d, 760, 105, 62, 13, ink, w=3, L=10)
    text_c(d, (760, 22), 'THRESHOLD', font(22), ink); text_c(d, (690, 195), '-40dBu', font(18), ink); text_c(d, (830, 195), '+20dBu', font(18), ink)
    c.append(knob('threshold', 'THRESHOLD', 760, 105, 62, 'Práh −40 dBu až +20 dBu (manuál dbx 160A). Mezilehlé značky potisku neověřeny – ukládá se poloha.',
                  colour='#2a2a2a', minLabel='-40 dBu', maxLabel='+20 dBu'))
    for i, (lab, col) in enumerate((('BELOW', (40, 200, 60)), ('OVEREASY', (240, 170, 30)), ('ABOVE', (230, 40, 30)))):
        y = 60 + i * 45
        d.ellipse((880, y - 8, 896, y + 8), fill=col); d.text((906, y - 10), lab, font=font(18), fill=ink)
    push(d, 1050, 105, 'OVEREASY', ink, w=56, h=40)
    c.append(button('overeasy', 'OVEREASY', 1050, 105, 'Stisknuto = OverEasy (měkké koleno), vymáčknuto = Hard Knee (manuál).', colour='#ffb020', w=56, h=40))
    knob_ticks(d, 1250, 105, 62, 13, ink, w=3, L=10)
    text_c(d, (1250, 22), 'COMPRESSION RATIO', font(22), ink); text_c(d, (1185, 195), '1:1', font(18), ink); text_c(d, (1315, 195), '-1:1', font(18), ink)
    c.append(knob('ratio', 'COMPRESSION RATIO', 1250, 105, 62, 'Poměr 1:1 (bez komprese) až ∞:1, dál doprava oblast INFINITY+ až −1:1 (obrací dynamiku) (manuál). Mezilehlé značky neověřeny – ukládá se poloha.',
                  colour='#2a2a2a', minLabel='1:1', maxLabel='-1:1'))
    knob_ticks(d, 1480, 105, 62, 13, ink, w=3, L=10)
    text_c(d, (1480, 22), 'OUTPUT GAIN', font(22), ink); text_c(d, (1415, 195), '-20dB', font(18), ink); text_c(d, (1545, 195), '+20dB', font(18), ink)
    c.append(knob('output', 'OUTPUT GAIN', 1480, 105, 62, 'Výstupní zisk −20 až +20 dB, práh neovlivňuje (manuál).', colour='#2a2a2a', minLabel='-20 dB', maxLabel='+20 dB', centreLabel='0'))
    push(d, 1660, 105, 'DISPLAY', ink, w=56, h=40)
    c.append(dict(id='display', name='DISPLAY', group='', type='selector', options=['OUTPUT', 'INPUT'], verified=True,
                  note='Horní měřák: stisknuto = vstup (INPUT), vymáčknuto = výstup (OUTPUT); 0 dB = +4 dBu (manuál).',
                  x=1660, y=105, r=30, draw=dict(kind='vbuttons', points=[[1660, 105]], w=56, h=40, colour='#ffb020', map=[-1, 0])))
    for row, (n, lab) in enumerate(((19, 'LEVEL'), (12, 'GAIN REDUCTION'))):
        y = 75 + row * 60
        for i in range(n):
            x = 1790 + i * 26
            col = (60, 180, 60) if row == 0 and i < 13 else (230, 160, 30) if row == 0 else (230, 60, 40)
            d.rectangle((x, y - 8, x + 18, y + 8), fill=tuple(int(v * 0.35) for v in col))
        d.text((1790, y + 12), lab, font=font(16), fill=ink)
    save(img, 'dbx160a.jpg')
    return dict(id='dbx.160a', name='dbx 160A', manufacturer='dbx', formFactor='19" 1U', category='mixing', kind='compressor',
                w=W, h=H, image='dbx160a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu dbx 160A, rozmístění orientační.',
                sources=['dbx 160A Compressor/Limiter manual – Operating Controls (r2.gear4music.com/media/22/221629/download_221629.pdf)'],
                openQuestions=['Manuál uvádí jen krajní hodnoty knobů – mezilehlé značky potisku neověřeny, ukládá se poloha.',
                               'Rozmístění ovladačů orientační – pošli fotku zepředu.'],
                controls=c)

# ---------------------------------------------------------------------------------- Tube-Tech CL 1B (2U)
def cl1b():
    W, H = 2400, 442
    img = Image.new('RGB', (W, H), (58, 62, 70)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(110, 110, 116), width=3)
    rack_holes(d, W, H, (20, 20, 22), (120, 120, 126))
    ink = (236, 236, 232)
    c = []
    vu(d, 150, 90, 520, 300, (240, 232, 206), (30, 30, 30), 'VU')
    text_c(d, (335, 390), 'TUBE-TECH  CL 1B', font(34), ink)
    K = (('threshold', 'THRESHOLD', 700, 'off', '-40 dBu', 'Práh (= 1 dB zeslabení) zhruba od +20 dBu („off“) po −40 dBu (manuál CL 1B). Mezilehlé značky neověřeny – ukládá se poloha.'),
         ('ratio', 'RATIO', 980, '2:1', '10:1', 'Poměr plynule 2:1 až 10:1 (manuál CL 1B).'),
         ('attack', 'ATTACK', 1260, '0.5 ms', '300 ms', 'Náběh 0,5 – 300 ms v režimu MAN.; ve FIX./MAN. funguje jako zpoždění releasu (manuál).'),
         ('release', 'RELEASE', 1540, '0.05 s', '10 s', 'Návrat 0,05 – 10 s (manuál).'),
         ('gain', 'GAIN', 1820, '0', '+30 dB', 'Make-up zisk od „off“ do +30 dB, za kompresí – práh neovlivňuje (manuál).'))
    for cid, name, x, mn, mx, note in K:
        knob_ticks(d, x, 170, 95, 11, ink, w=4, L=14)
        text_c(d, (x, 40), name, font(32), ink)
        text_c(d, (x - 85, 285), mn, font(20), ink); text_c(d, (x + 85, 285), mx, font(20), ink)
        c.append(knob(cid, name, x, 170, 95, note, colour='#1c1c1c', minLabel=mn, maxLabel=mx))
    y = 400
    for tx, tl in ((660, 'ATT/REL'), (1080, 'METER'), (1520, 'BUS')):
        text_c(d, (tx, y), tl, font(22), ink)
    c.append(lever('ar_select', 'ATTACK/RELEASE', 840, y, ['FIX.', 'MAN.', 'FIX./MAN.'], [[800, y], [840, y - 40], [880, y]],
                   'FIX. = pevný attack 1 ms a release 50 ms; MAN. = podle knobů; FIX./MAN. = pevný rychlý attack, release podle délky špiček (manuál).',
                   ['FIX', 'MAN', 'F/M'], d, ink, verified=False))
    c.append(lever('meter', 'METER', 1260, y, ['INPUT', 'COMPRESSION', 'OUTPUT'], [[1220, y], [1260, y - 40], [1300, y]],
                   'Měřák: INPUT = vstup, COMPRESSION = zeslabení (klid 0 VU), OUTPUT = výstup (0 VU = +4 dBu). Manuál doporučuje nechat na COMPRESSION.',
                   ['IN', 'COMP', 'OUT'], d, ink, verified=False))
    c.append(lever('bus', 'BUS SELECT', 1680, y, ['1', 'OFF', '2'], [[1640, y], [1680, y - 40], [1720, y]],
                   'Propojení více CL 1B přes zadní side-chain: bus 1, bus 2, nebo OFF = samostatně (manuál).', ['1', 'OFF', '2'], d, ink, verified=False))
    c.append(lever('in', 'IN / OUT', 2100, 200, ['OUT', 'IN'], [[2100, 250], [2100, 150]],
                   'IN = kompresor v cestě, OUT = úplně vyřazený (manuál).', ['OUT', 'IN'], d, ink, verified=False))
    text_c(d, (2100, 40), 'IN / OUT', font(28), ink)
    save(img, 'cl1b.jpg')
    return dict(id='tubetech.cl1b', name='Tube-Tech CL 1B', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', category='mixing', kind='compressor',
                w=W, h=H, image='cl1b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu Tube-Tech CL 1B, rozmístění orientační.',
                sources=['Tube-Tech CL 1B manual (Lydkraft) – Controls (im.static-thomann.de/pics/atg/atgdata/document/manual/manual_cl_1b_101115w.pdf)'],
                openQuestions=['Manuál uvádí jen krajní hodnoty knobů – mezilehlé značky potisku neověřeny, ukládá se poloha.',
                               'THRESHOLD: text manuálu říká +20 až −40 dBu, specifikace „off“ až −40 dBu.',
                               'Pořadí poloh přepínačů a rozmístění orientační – pošli fotku zepředu.'],
                controls=c)

HELP = {
 'dbx.160a': {'source': 'manuál dbx 160A', 'controls': {
   'bypass': 'Tvrdý bypass: signál jde beze změny ze vstupu na výstup, i když přístroj není v síti. LED svítí v bypassu. Hodí se na porovnání s kompresí a bez ní.',
   'slave': 'Spojí dva 160A do sterea (kabel STEREO STRAPPING vzadu). Na tomhle kusu se ovladače (kromě BYPASS a měřáku) zablokují a řídí ho druhý. Když je SLAVE stisknutý na obou, oba jdou do bypassu.',
   'threshold': 'Práh −40 až +20 dBu: od jaké úrovně začne komprimovat. LED pod ním: zelená BELOW = pod prahem, červená ABOVE = nad prahem, žlutá = v oblasti OverEasy. Tip: na vokál ať ubírá 6–10 dB.',
   'overeasy': 'Charakter nástupu komprese: stisknuto = OverEasy (měkké koleno, plynulý nástup), vymáčknuto = Hard Knee (tvrdý). Na vokál podle manuálu OverEasy, na ochranu reproduktorů Hard Knee.',
   'ratio': 'Poměr komprese od 1:1 (nic) přes ∞:1 (limiter) až do oblasti INFINITY+ (−1:1), kde se dynamika obrací – hlasitější místa ztiší víc, než přesáhnou. Tip: vokál kolem 4:1.',
   'output': 'Výstupní zisk −20 až +20 dB. Práh neovlivňuje – vrací hlasitost ubranou kompresí.',
   'display': 'Co ukazuje horní měřák: stisknuto = vstupní úroveň, vymáčknuto = výstupní. 0 dB = +4 dBu. Spodní měřák vždy ukazuje zeslabení (až 40 dB).'}},
 'tubetech.cl1b': {'source': 'manuál Tube-Tech CL 1B', 'controls': {
   'threshold': 'Práh: od jaké úrovně začne komprimovat (počítá se od 1 dB zeslabení), zhruba +20 dBu („off“) až −40 dBu.',
   'ratio': 'Poměr komprese plynule 2:1 až 10:1.',
   'attack': 'Náběh 0,5 – 300 ms (režim MAN.). V režimu FIX./MAN. funguje jako zpoždění releasu.',
   'release': 'Návrat 0,05 – 10 s.',
   'gain': 'Make-up zisk 0 až +30 dB. Je až za kompresí, takže práh neovlivňuje.',
   'ar_select': 'FIX. = pevný attack 1 ms a release 50 ms. MAN. = attack a release podle knobů. FIX./MAN. = pevný rychlý attack, krátké špičky se pustí rychle a delší podle knobu RELEASE. Tip z manuálu na celý mix: FIX./MAN., 3–4 dB komprese.',
   'meter': 'Co ukazuje měřák: INPUT = vstup, COMPRESSION = zeslabení (v klidu 0 VU), OUTPUT = výstup (0 VU = +4 dBu). Manuál doporučuje nechat na COMPRESSION.',
   'bus': 'Propojení více CL 1B přes zadní side-chain: bus 1, bus 2, nebo OFF = samostatně.',
   'in': 'IN = kompresor v cestě, OUT = úplně vyřazený (bypass).'}},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [dbx160a(), cl1b()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    h = json.load(open(hp, encoding='utf-8'))
    h['profiles'].update(HELP)
    json.dump(h, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new: print(p['id'], len(p['controls']))
