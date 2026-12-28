# Vlastni kresba panelu + profil (beh 28. 12. 2026, 19:16): API 550A Discrete 3 Band EQ (500 series)
# Hodnoty VYHRADNE podle oficialni stranky API (zdroj v profilu). Co stranka nerika (rozmisteni, poradi poloh,
# ktery krouzek je kmitocet), se NEvymysli: verified=False a je to v openQuestions.
# Rozmisteni orientacni -> layoutVerified = False (fotka tuto kresbu necte, jen rucni zadani).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import rotary, button, rotary_labels, push

API_SRC = 'API 550A – oficiální produktová stránka, Specifications (Controls, Toggle Switch, Push Button); apiaudio.com/product/550a-discrete-3-band-eq/ (čteno 28. 12. 2026)'
API_SRC2 = 'API 550A brožura; apiaudio.com/docs/brochures/br550a.pdf (max. ±12 dB, peak/shelf u LF a HF, band-pass filtr nezávislý na EQ)'
GAIN = ['-12 dB', '-9 dB', '-6 dB', '-4 dB', '-2 dB', '0 dB', '+2 dB', '+4 dB', '+6 dB', '+9 dB', '+12 dB']

def api550a():
    W, H = 450, 1576
    col, ink = (60, 62, 66), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(110, 110, 116), width=3)
    text_c(d, (W / 2, 60), 'API 550A', font(40), ink)
    text_c(d, (W / 2, H - 50), 'API', font(30), ink)
    c = []
    bands = (('hf', 'HF', ['2.5 kHz', '5 kHz', '7 kHz', '10 kHz', '12.5 kHz', '15 kHz', '20 kHz'], 250, True),
             ('mf', 'MF', ['200 Hz', '400 Hz', '600 Hz', '800 Hz', '1.5 kHz', '3 kHz', '5 kHz'], 620, False),
             ('lf', 'LF', ['30 Hz', '40 Hz', '50 Hz', '100 Hz', '200 Hz', '300 Hz', '400 Hz'], 990, True))
    for b, nm, opts, y, shape in bands:
        rotary_labels(d, 120, y, 42, [o.split(' ')[0] for o in opts], ink, size=15)
        text_c(d, (120, y + 105), nm + ' FREQ', font(20), ink)
        c.append(rotary(b + '_freq', nm + ' FREQ', 120, y, 42, opts,
                        f'Volič kmitočtu pásma {nm}, 7 poloh: {", ".join(opts)} (oficiální stránka API). Na panelu je to část soustředného '
                        'dvojitého ovladače spolu se ziskem; pořadí poloh po otočení a který kroužek je kmitočet, neověřeno.',
                        colour='#c8c8c8', verified=False))
        rotary_labels(d, 330, y, 42, [g.split(' ')[0] for g in GAIN], ink, size=13)
        text_c(d, (330, y + 105), nm + ' dB', font(20), ink)
        c.append(rotary(b + '_gain', nm + ' dB', 330, y, 42, GAIN,
                        'Krokový zdvih / útlum 2, 4, 6, 9 a 12 dB nahoru i dolů (oficiální stránka API), rozsah −12 až +12 dB. '
                        'Poloha 0 dB uprostřed je odvozená z rozsahu, potisk neověřen.', colour='#c8c8c8', a0=-150, a1=150, verified=False))
        if shape:
            sy = y + 170
            d.rounded_rectangle((W / 2 - 40, sy - 10, W / 2 + 40, sy + 10), 5, fill=(200, 200, 200))
            text_c(d, (W / 2, sy + 34), nm + ' PEAK/SHELF', font(18), ink)
            c.append(dict(id=b + '_shape', name=nm + ' PEAK/SHELF', group='', type='selector', options=['PEAK', 'SHELF'],
                          verified=False, note=f'Přepínač (na panelu tlačítko): pásmo {nm} jako peak, nebo shelf (oficiální stránka API). Která poloha tlačítka je která, neověřeno.',
                          x=W / 2, y=sy, r=30, draw=dict(kind='vlever', points=[[W / 2 - 30, sy], [W / 2 + 30, sy]], colour='#e0e0e0')))
    fy = 1330
    d.rounded_rectangle((W / 2 - 50 - 12, fy - 20, W / 2 - 50 + 12, fy + 20), 5, fill=(200, 200, 200))
    text_c(d, (W / 2 - 50, fy + 42), 'FILTER', font(20), ink)
    c.append(dict(id='filter', name='FILTER', group='', type='selector', options=['OUT', 'IN'], verified=False,
                  note='Páčka: vloží band-pass filtr 50 Hz – 15 kHz, nezávisle na ostatním nastavení EQ (oficiální stránka a brožura API). '
                       'Která poloha páčky je která, neověřeno.',
                  x=W / 2 - 50, y=fy, r=30, draw=dict(kind='vlever', points=[[W / 2 - 50, fy + 15], [W / 2 - 50, fy - 15]], colour='#e0e0e0')))
    push(d, W / 2 + 70, fy, 'IN', ink)
    bd = button('eq_in', 'IN', W / 2 + 70, fy, 'Tlačítko IN: zapne / vypne ekvalizaci (tiché zařazení do cesty); kontrolka svítí, když je EQ zapnutý (oficiální stránka API).',
                colour='#3dff6e')
    bd['verified'] = False
    c.append(bd)
    save(img, 'api550a.jpg')
    return dict(id='api.550a', name='API 550A', manufacturer='API', formFactor='500 series, 1 slot', slots500=1,
                kind='eq', category='mixing', w=W, h=H, image='api550a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Hodnoty podle oficiální stránky API, rozmístění orientační – z fotky se nečte. '
                          'Na skutečném panelu jsou kmitočet a zisk každého pásma jeden soustředný dvojitý ovladač; v kresbě jsou vedle sebe.',
                sources=[API_SRC, API_SRC2],
                openQuestions=['Soustředné ovladače (kmitočet + zisk) jsou v kresbě rozložené vedle sebe – skutečné rozmístění a který kroužek je kmitočet neověřeno, pošli fotku zepředu.',
                               'Pořadí poloh voličů kmitočtu po otočení neověřeno.',
                               'Poloha 0 dB na voliči zisku: stránka uvádí kroky 2/4/6/9/12 dB nahoru i dolů, střední 0 dB je odvozená.',
                               'Polohy páčky FILTER a tlačítek PEAK/SHELF (která je která) neověřeny; oficiální recall sheet (apiaudio.com, 550A_recall-sheet_2025.pdf) se v tomto běhu nepodařilo přečíst.'],
                controls=c)

HELP = {
 'api.550a': {'source': 'oficiální stránka API 550A (apiaudio.com/product/550a-discrete-3-band-eq/) a brožura br550a.pdf', 'controls': {
    'hf_freq': 'HF FREQ: kmitočet výškového pásma – 2,5 / 5 / 7 / 10 / 12,5 / 15 / 20 kHz. S tlačítkem PEAK/SHELF volíš tvar.',
    'hf_gain': 'HF dB: krokový zdvih/útlum výšek 2, 4, 6, 9 nebo 12 dB nahoru i dolů. API „proportional Q“: při velkém zdvihu se pásmo zužuje.',
    'hf_shape': 'HF PEAK/SHELF: výškové pásmo jako zvon (peak), nebo jako shelving (zvedne/ubere vše nad kmitočtem).',
    'mf_freq': 'MF FREQ: střed pásma – 200 / 400 / 600 / 800 Hz, 1,5 / 3 / 5 kHz. Středové pásmo je vždy peak.',
    'mf_gain': 'MF dB: krokový zdvih/útlum středů 2, 4, 6, 9 nebo 12 dB nahoru i dolů.',
    'lf_freq': 'LF FREQ: kmitočet basového pásma – 30 / 40 / 50 / 100 / 200 / 300 / 400 Hz. S tlačítkem PEAK/SHELF volíš tvar.',
    'lf_gain': 'LF dB: krokový zdvih/útlum basů 2, 4, 6, 9 nebo 12 dB nahoru i dolů.',
    'lf_shape': 'LF PEAK/SHELF: basové pásmo jako zvon (peak), nebo jako shelving (zvedne/ubere vše pod kmitočtem).',
    'filter': 'FILTER: páčka vloží pásmový filtr 50 Hz – 15 kHz (ořízne extrémní basy i výšky). Funguje nezávisle na EQ, i když je EQ vypnutý.',
    'eq_in': 'IN: tiše zařadí ekvalizér do cesty (kontrolka svítí). Tip: přepínej pro porovnání s/bez EQ.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [api550a()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        miss = [x['id'] for x in p['controls'] if x['id'] not in HELP[p['id']]['controls']]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
