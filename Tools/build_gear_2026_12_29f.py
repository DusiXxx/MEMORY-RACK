# Vlastni kresba panelu + profil (beh 29. 12. 2026, 09:16 UTC):
#   Warm Audio WA-1B (tube-opto kompresor, 19") – WA-1B User Manual (Warm Audio LLC, (c) 2023) + warmaudio.com/wa-1b
# Hodnoty VYHRADNE podle manualu a stranky vyrobce. Co manual nerika (rozmisteni, vyska v U, typ prepinacu,
# smer stupnic), se NEvymysli: verified=False + openQuestions; fotka kresbu necte.
# Odlozeno: RND Portico 543 (text manualu Rev B2 bez citelnych cisel), Portico 5043 (oficialni PDF nedostupne).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, vu, ticks
from build_pro_panels import knob, rotary, rotary_labels

WA_SRC = ('Warm Audio WA-1B Tube-Optical Compressor – User Manual (Warm Audio LLC, © 2023), anglická část s. 4–7 '
          '(vlastnosti, popis panelu 1–11, specifikace); kopie dokumentu Warm Audio na cf3.zzounds.com/media/WA-1B-Manual-2023_Web-1-…pdf (čteno 29. 12. 2026)')
WA_WEB = 'warmaudio.com/wa-1b – stránka výrobce (Sidechain Bus: Off, Bus 1, Bus 2; přední ovladač Meter Cal) (čteno 29. 12. 2026)'


def lever(cid, name, x, y, opts, note):
    return dict(id=cid, name=name, group='Switches', type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=34, draw=dict(kind='vlever', points=[[x, y - 34], [x, y + 34]], colour='#e8e8e8'))


def wa1b():
    W, H = 2400, 442
    img = Image.new('RGB', (W, H), (28, 30, 34)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(70, 72, 76), width=3)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    ink = (232, 232, 232)
    text_c(d, (190, 70), 'WARM', font(52), (210, 70, 40)); text_c(d, (190, 110), 'AUDIO', font(24), (210, 70, 40))
    text_c(d, (190, 395), 'WA-1B', font(36), ink)
    c = []
    P = ' Typ potenciometru (plynulý/krokový) a potisk stupnice manuál neuvádí – ukládá se poloha.'
    kn = (('threshold', 'THRESHOLD', 'OFF', '-40', 560, 'Práh komprese: Off až −40 dBu (manuál s. 5, 7). Směr stupnice manuál neuvádí.'),
          ('ratio', 'RATIO', '2:1', '10:1', 820, 'Poměr komprese plynule 2:1 až 10:1 (manuál s. 4–5).'),
          ('attack', 'ATTACK', '.5 ms', '300 ms', 1500, 'Náběh 0,5–300 ms v režimu MANUAL; platí i v COMBINED (manuál s. 5, 7).'),
          ('release', 'RELEASE', '.05 s', '10 s', 1780, 'Doběh 0,05–10 s v režimu MANUAL; platí i v COMBINED (manuál s. 5, 7).'),
          ('gain', 'GAIN', 'OFF', '+30', 2060, 'Make-up zisk po kompresi: Off až +30 dBu (manuál s. 5, 7).'))
    for cid, nm, mn, mx, x, note in kn:
        ticks(d, x, 200, 80, 11, -150, 150, ink, 3, 12)
        text_c(d, (x, 330), nm, font(30), ink)
        c.append(knob(cid, nm, x, 200, 80, note + P, colour='#1a1a1a', minLabel=mn, maxLabel=mx, verified=False))
    vu(d, 960, 70, 1340, 300, (246, 236, 210), (30, 30, 30), 'VU')
    # volice
    for cid, nm, opts, x, y, note in (
            ('ar_mode', 'ATTACK/RELEASE', ['FIXED', 'MANUAL', 'COMBINED'], 1640, 375,
             'Režim časových konstant: FIXED (attack 1 ms, release 50 ms), MANUAL (knoby ATTACK/RELEASE), COMBINED (manuál s. 4–5, 7).'),
            ('meter', 'METER', ['INPUT', 'COMPRESSION', 'OUTPUT'], 1040, 380,
             'Co ukazuje VU metr: INPUT = úroveň na vstupním konektoru, COMPRESSION = stažení (klid na 0), OUTPUT = výstup (manuál s. 4–5).'),
            ('sidechain', 'SIDECHAIN BUS', ['OFF', 'BUS 1', 'BUS 2'], 2280, 200,
             'Která sběrnice sidechainu je připojená (manuál s. 5); polohy Off / Bus 1 / Bus 2 podle stránky výrobce.')):
        rotary_labels(d, x, y, 26, opts, ink, -60, 60, size=16)
        text_c(d, (x, y + 42), nm, font(18), ink)
        c.append(rotary(cid, nm, x, y, 26, opts, note + ' Typ ovladače a pořadí poloh manuál neuvádí (orientační). Rozmístění neověřeno.',
                        a0=-60, a1=60, verified=False))
    ticks(d, 1260, 380, 22, 7, -150, 150, ink, 2, 6)
    text_c(d, (1260, 425), 'METER CAL', font(16), ink)
    c.append(knob('meter_cal', 'METER CAL', 1260, 380, 22,
                  'Kalibrace ručky VU metru: v režimu METER = COMPRESSION nastaví klidovou polohu na 0 dB (manuál s. 5). Rozsah manuál neuvádí – ukládá se poloha.',
                  colour='#1a1a1a', verified=False))
    text_c(d, (380, 120), 'ON / BYPASS', font(20), ink)
    c.append(lever('bypass', 'ON / BYPASS', 380, 210, ['ON', 'BYPASS'],
                   'ON = signál jde přes kompresor, BYPASS = true bypass (manuál s. 4–5). Typ přepínače a která poloha je nahoře, manuál neuvádí.'))
    # vypinac POWER (neni ukladany ovladac)
    d.rounded_rectangle((350, 300, 410, 360), 8, fill=(140, 140, 144), outline=(80, 80, 84), width=2)
    text_c(d, (380, 385), 'POWER', font(18), ink)
    save(img, 'wa1b.jpg')
    return dict(id='warmaudio.wa1b', name='Warm Audio WA-1B', manufacturer='Warm Audio', formFactor='19" rack (výšku manuál neuvádí)',
                category='mixing', kind='compressor', w=W, h=H, image='wa1b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle WA-1B User Manual (Warm Audio, 2023) a warmaudio.com, rozmístění orientační – z fotky se nečte.',
                sources=[WA_SRC, WA_WEB],
                openQuestions=['Rozmístění ovladačů manuál v textu neuvádí (jen číslovaný obrázek) – kresba je orientační; pošli fotku zepředu.',
                               'Výšku v U manuál ani stránka výrobce neuvádí – kresba má výšku 2U, neověřeno.',
                               'Typ ovladačů (plynulý/krokový, otočný volič/páčka) manuál neuvádí; pořadí poloh voličů je orientační.',
                               'Směr stupnice THRESHOLD (Off … −40 dBu) a GAIN (Off … +30 dBu) manuál neuvádí.',
                               'Na stránce výrobce je novější manuál (Update June 2025), který se nepodařilo přečíst – hodnoty jsou z verze 2023.',
                               'Vypínač napájení a VU metr se neukládají.'],
                controls=c)


HELP = {
 'warmaudio.wa1b': {'source': 'Warm Audio WA-1B User Manual (© 2023), s. 4–7; warmaudio.com/wa-1b', 'controls': {
    'threshold': 'THRESHOLD: úroveň, od které začne kompresor stahovat; Off až −40 dBu. Čím níž práh, tím víc komprese.',
    'ratio': 'RATIO: jak silně se stahuje signál nad prahem, plynule 2:1 až 10:1.',
    'attack': 'ATTACK: jak rychle kompresor zareaguje, 0,5–300 ms. Platí v režimu MANUAL a COMBINED, ve FIXED je pevně 1 ms.',
    'release': 'RELEASE: jak rychle se kompresor vrátí po poklesu signálu pod práh, 0,05–10 s. Platí v MANUAL a COMBINED, ve FIXED je pevně 50 ms.',
    'gain': 'GAIN: make-up zisk – dorovná hlasitost po kompresi, Off až +30 dBu.',
    'ar_mode': 'ATTACK/RELEASE: FIXED = pevný náběh 1 ms a doběh 50 ms, MANUAL = podle knobů ATTACK a RELEASE, COMBINED = kombinovaný režim.',
    'meter': 'METER: co ukazuje VU metr – INPUT (úroveň na vstupu), COMPRESSION (stažení, v klidu 0) nebo OUTPUT (výstup).',
    'sidechain': 'SIDECHAIN BUS: připojí sidechain na sběrnici Bus 1 nebo Bus 2 (např. pro propojení dvou kusů), Off = vypnuto.',
    'meter_cal': 'METER CAL: kalibrace ručky – v režimu METER = COMPRESSION jí nastavíš klidovou polohu přesně na 0 dB.',
    'bypass': 'ON / BYPASS: ON = signál jde přes kompresor, BYPASS = true bypass (signál jde mimo obvod). Dobré pro porovnání A/B.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [wa1b()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
