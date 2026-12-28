# Vlastni kresba panelu + profil (beh 28. 12. 2026, 19:16): Golden Age Project PRE-73 Premier
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (kroky gainu, rozsah OUTPUT,
# rozmisteni, ktera krajni poloha prepinace je ktera, rozmer), se NEvymysli: verified=False + openQuestions.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, button, knob_ticks, push

GAP_SRC = 'Golden Age Project PRE-73 PREMIER – Vintage Style Preamplifier, owner\'s manual (s. I–II; revize neuvedena); adorama.com/col/productManuals/GAPRE73PREMR.pdf (čteno 28. 12. 2026)'

def lever3(cid, name, x, y, options, note):
    return dict(id=cid, name=name, group='', type='selector', options=options, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=[[x, y + 22], [x, y], [x, y - 22]], colour='#e0e0e0'))

def lever2(cid, name, x, y, options, note):
    return dict(id=cid, name=name, group='', type='selector', options=options, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=[[x, y + 18], [x, y - 18]], colour='#e0e0e0'))

def gap73():
    W, H = 1200, 221
    col, ink = (150, 30, 32), (240, 235, 225)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(90, 20, 20), width=3)
    text_c(d, (110, 40), 'PRE-73 PREMIER', font(22), ink)
    text_c(d, (110, 190), 'GOLDEN AGE PROJECT', font(16), ink)
    c = []
    # paky / tlacitka vlevo
    sws = (('mic_line', 'MIC/LINE', 2, ['MIC', 'LINE'], 'Přepíná režim mikrofon / linka; v režimu LINE je zisk o 30 dB nižší a vstupní impedance 10 kΩ (manuál).'),
           ('di', 'DI', 0, None, 'Zapne přední nástrojový vstup TS (Hi-Z, cca 100 kΩ) (manuál).'),
           ('phantom', '48 V', 0, None, 'Zapne fantomové napájení 48 V pro mikrofony, které ho potřebují (manuál).'),
           ('lowz', 'LOW-Z', 0, None, 'Sníží vstupní impedanci v režimu MIC z 1200 Ω na 300 Ω (manuál).'),
           ('phase', 'PHASE', 0, None, 'Otočí fázi (prohozením vývodů sekundáru výstupního trafa) (manuál).'),
           ('pad', 'OUTPUT PAD', 0, None, 'Sníží úroveň za výstupním trafem asi o 14 dB; účinek závisí na propojce JP1 (manuál).'))
    x = 260
    for cid, nm, kind, opts, note in sws:
        if kind == 2:
            d.rounded_rectangle((x - 9, 85, x + 9, 135), 4, fill=(220, 220, 220))
            c.append(lever2(cid, nm, x, 110, opts, note + ' Která poloha páčky je která, neověřeno.'))
        else:
            push(d, x, 110, '', ink, w=50, h=38)
            bd = button(cid, nm, x, 110, note, colour='#ffb020', w=50, h=38); bd['verified'] = False
            c.append(bd)
        text_c(d, (x, 165), nm, font(16), ink)
        x += 85
    # HPF a AIR – tripolohove paky se stredem OFF
    for cid, nm, xx, opts, note in (('hpf', 'HIGH PASS', 790, ['HP1 80 Hz', 'OFF', 'HP2 200 Hz'],
                                      'Horní propust 6 dB/okt: HP1 asi 80 Hz, HP2 asi 200 Hz, střední poloha = filtr vypnutý (manuál).'),
                                     ('air', 'AIR', 870, ['3 dB', 'OFF', '6 dB'],
                                      'AIR: zdvih výšek 3 nebo 6 dB na 30 kHz, střední poloha = vypnuto (manuál).')):
        d.rounded_rectangle((xx - 9, 80, xx + 9, 140), 4, fill=(220, 220, 220))
        text_c(d, (xx, 165), nm, font(16), ink)
        c.append(lever3(cid, nm, xx, 110, opts, note + ' Která krajní poloha je která, neověřeno.'))
    knob_ticks(d, 950, 105, 42, 11, ink)
    text_c(d, (950, 180), 'GAIN', font(18), ink)
    c.append(knob('gain', 'GAIN', 950, 105, 42, 'Krokový přepínač zisku, v režimu MIC 20–80 dB (v LINE o 30 dB méně) (manuál). Počet a hodnoty kroků manuál neuvádí – ukládá se poloha.',
                  colour='#c03028', minLabel='20', maxLabel='80', verified=False))
    knob_ticks(d, 1125, 105, 36, 11, ink)
    text_c(d, (1125, 180), 'OUTPUT', font(18), ink)
    c.append(knob('output', 'OUTPUT', 1125, 105, 36, 'Potenciometr výstupní úrovně: jemné dorovnání zisku a možnost přebudit zesilovací stupeň (manuál). Číselný rozsah manuál neuvádí – ukládá se poloha.',
                  colour='#202020', verified=False))
    save(img, 'gap73premier.jpg')
    return dict(id='goldenage.pre73premier', name='Golden Age Project PRE-73 Premier', manufacturer='Golden Age Project',
                formFactor='UNITE PREMIER rack kit (rozměr manuál neuvádí)', kind='preamp', category='mixing',
                w=W, h=H, image='gap73premier.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Golden Age Project, rozmístění i rozměr orientační – z fotky se nečte.',
                sources=[GAP_SRC],
                openQuestions=['Manuál neuvádí rozměr panelu ani rozmístění ovladačů – kresba orientační, pošli fotku zepředu.',
                               'GAIN: manuál uvádí jen rozsah 20–80 dB, ne jednotlivé kroky – ukládá se poloha.',
                               'OUTPUT: číselný rozsah manuál neuvádí – ukládá se poloha.',
                               'HIGH PASS a AIR: střed = vypnuto (manuál); která krajní poloha je HP1/HP2 a 3/6 dB, neověřeno.',
                               'Typ ovladačů DI, 48 V, LOW-Z, PHASE, OUTPUT PAD (tlačítko / páčka) manuál neuvádí – v profilu jako tlačítka.',
                               'Spínač POWER a 4stupňový LED měřák výstupu se neukládají.'],
                controls=c)

HELP = {
 'goldenage.pre73premier': {'source': 'manuál Golden Age Project PRE-73 PREMIER (adorama.com/col/productManuals/GAPRE73PREMR.pdf)', 'controls': {
    'mic_line': 'MIC/LINE: volba vstupu – mikrofon (impedance 1200 Ω, s LOW-Z 300 Ω), nebo linka (10 kΩ, zisk o 30 dB nižší).',
    'di': 'DI: zapne přední nástrojový vstup (jack TS, cca 100 kΩ) – kytara, baskytara, klávesy.',
    'phantom': '48 V: fantomové napájení pro mikrofony, které ho potřebují (kondenzátorové). Páskové mikrofony opatrně.',
    'lowz': 'LOW-Z: sníží vstupní impedanci v režimu MIC z 1200 na 300 Ω – mění barvu a reakci některých mikrofonů.',
    'phase': 'PHASE: otočí fázi signálu. Tip: použij při snímání více mikrofony, když zvuk „řídne“.',
    'pad': 'OUTPUT PAD: ztlumí výstup asi o 14 dB za výstupním trafem – můžeš víc vybudit předzesilovač bez přetížení dalšího zařízení.',
    'hpf': 'HIGH PASS: ořezání basů 6 dB/okt – HP1 asi 80 Hz, HP2 asi 200 Hz, střední poloha = vypnuto.',
    'air': 'AIR: jemný zdvih „vzduchu“ o 3 nebo 6 dB na 30 kHz; střední poloha = vypnuto.',
    'gain': 'GAIN: krokový zisk 20–80 dB v režimu MIC (v LINE o 30 dB méně). Hlavní nastavení úrovně a barvy.',
    'output': 'OUTPUT: výstupní úroveň. Pro nejčistší zvuk nech blízko maxima a úroveň nastav GAINem; níž stažený OUTPUT + vyšší GAIN = víc přebuzení.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [gap73()]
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
