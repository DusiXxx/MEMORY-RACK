# Vlastni kresba panelu + profil (beh 30. 12. 2026, 02:16 Praha): Warm Audio BUS-COMP (2kanalovy stereo VCA bus kompresor)
# Hodnoty VYHRADNE podle anglicke casti manualu Warm Audio BUS-COMP (s. 4-7 a 10), kopie
# cf3.zzounds.com/media/Product_Manual-0192ef03ee9dc6c71b1223402192b3dd.pdf. Manual neuvadi verzi, datum, vysku v U,
# stupnovani knobu ani uplny seznam hodnot Ratio / Release -> uklada se poloha, verified=False + openQuestions;
# jediny overeny stupnovy volic je HPF (OFF, 30, 60, 105, 125, 185 Hz – s. 6 a specifikace s. 10).
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30a.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

BC_SRC = ('Warm Audio BUS-COMP – 2 Channel VCA Bus Compressor, uživatelský manuál (verze ani datum neuvedeny), EN s. 4 úvod, '
          's. 5–7 Front Panel, s. 7 Rear Panel, s. 10 Specifications; kopie cf3.zzounds.com/media/Product_Manual-0192ef03ee9dc6c71b1223402192b3dd.pdf '
          '(čteno 30. 12. 2026)')

UN = ' Úplný potisk stupnice a stupňování text manuálu nepřiřazuje – ukládá se poloha.'
HPF = ['OFF', '30 Hz', '60 Hz', '105 Hz', '125 Hz', '185 Hz']


def buscomp():
    W, H = 2400, 221
    col, ink = (30, 30, 32), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (190, 40), 'WARM AUDIO', font(22), ink)
    text_c(d, (190, 80), 'BUS-COMP', font(30), ink)
    # analogovy metr dB COMPRESSION (jen ukazatel, neuklada se)
    d.rectangle((330, 40, 560, 180), fill=(230, 220, 190), outline=ink, width=3)
    text_c(d, (445, 160), 'dB COMPRESSION', font(16), (30, 30, 30))
    c = []
    knobs1 = (('threshold', 'THRESHOLD', 'Úroveň, od které kompresor začne pracovat (manuál s. 5). Potisk stupnice −20 … +20.', '-20', '+20'),
              ('attack', 'ATTACK - mS', 'Náběh v milisekundách; text uvádí příklady 0,1 ms (okamžitě), 3–4 ms a 30 ms „a cokoli mezi tím“ (manuál s. 5).', '', ''),
              ('ratio', 'RATIO', 'Míra komprese signálů nad prahem, např. 3:1; 1:1 nekomprimuje (manuál s. 5).', '', ''),
              ('release', 'RELEASE - S', 'Doběh v sekundách – čas, za který kompresor přestane signál ovlivňovat; příklad 0,3 s; na stupnici je i Auto (manuál s. 6).', '', ''))
    for i, (k, nm, note, mn, mx) in enumerate(knobs1):
        x = 680 + i * 200
        knob_ticks(d, x, 105, 50, 11, ink)
        text_c(d, (x, 180), nm, font(18), ink)
        c.append(knob(k, nm, x, 105, 50, note + UN, colour='#1a1a1a', minLabel=mn, maxLabel=mx, verified=False))
    hx = 1480
    rotary_labels(d, hx, 105, 50, [o.replace(' Hz', '') for o in HPF], ink, size=16)
    text_c(d, (hx, 190), 'HPF-Hz', font(18), ink)
    r = rotary('hpf', 'HPF-Hz', hx, 105, 50, HPF,
               'Horní propust v cestě detektoru/signálu: zeslabí zvolenou nízkou frekvenci a vše pod ní; polohy OFF, 30, 60, 105, 125, 185 Hz (manuál s. 6 a 10). '
               'Úhly poloh na panelu neověřeny.', colour='#1a1a1a', verified=False)
    c.append(r)
    mx_ = 1680
    knob_ticks(d, mx_, 105, 50, 11, ink)
    text_c(d, (mx_, 180), 'MAKE-UP', font(18), ink)
    c.append(knob('makeup', 'MAKE-UP', mx_, 105, 50, 'Výstupní zisk – vrátí úroveň ztracenou kompresí (manuál s. 6). Potisk stupnice 0 … +20.' + UN,
                  colour='#1a1a1a', minLabel='0', maxLabel='+20', verified=False))
    sw = (('compressor', 'COMPRESSOR', 'ENGAGE: zapne kompresor; vypnuto = bypass, audio dál prochází (manuál s. 6).'),
          ('sidechain', 'EXT SIDE-CHAIN', 'OFF / EXTERNAL SIDE-CHAIN: detektor řídí externí sidechain (zadní vstup SIDE-CHAIN INPUT, např. přes EQ) místo vnitřního (manuál s. 6–7).'),
          ('transformers', 'ENGAGE TRANSFORMERS', 'Make-up stupeň přepne z IC výstupu na diskrétní operační zesilovače s transformátory CineMag (manuál s. 7).'))
    for j, (k, nm, note) in enumerate(sw):
        bx = 1880 + j * 150
        push(d, bx, 105, ('COMP', 'EXT SC', 'TRANSF')[j], ink)
        bd = button(k, nm, bx, 105, note + ' Typ spínače a rozmístění neověřeno.', colour='#ff3b2a', group='Switches')
        bd['verified'] = False
        c.append(bd)
    save(img, 'buscomp_rack.jpg')
    return dict(id='warmaudio.buscomp', name='Warm Audio BUS-COMP', manufacturer='Warm Audio', formFactor='19" rack (výšku manuál neuvádí)',
                kind='compressor', category='mixing', w=W, h=H, image='buscomp_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Warm Audio BUS-COMP, rozmístění orientační – z fotky se nečte.',
                sources=[BC_SRC],
                openQuestions=['Verzi, datum, výšku v U ani rozměry manuál neuvádí (specifikace s. 10) – kresba má 1U, neověřeno.',
                               'Úplné hodnoty stupnic Ratio a Release (vč. polohy Auto) jsou v textu manuálu jen v obrázku panelu, nečitelně – ukládá se poloha.',
                               'Attack: tištěné hodnoty asi .1/.3/.6/3/10/30 ms, ale přiřazení k ryskám a stupňování (text říká „anything in between“) neověřeno.',
                               'Zda jsou ovladače společné pro oba kanály, manuál výslovně neříká; panel má jednu sadu, link spínač manuál neuvádí.',
                               'POWER ON/OFF se neukládá. Metr dB COMPRESSION je jen ukazatel.'],
                controls=c)


HELP = {
 'warmaudio.buscomp': {'source': 'manuál Warm Audio BUS-COMP, EN s. 5–7 a 10 (kopie cf3.zzounds.com/media/Product_Manual-0192ef03ee9dc6c71b1223402192b3dd.pdf)', 'controls': {
    'threshold': 'THRESHOLD: práh – od jaké úrovně začne kompresor pracovat. Stupnice −20 … +20. Tip: níž = víc komprese.',
    'attack': 'ATTACK (ms): náběh. 0,1 ms = kompresor zasáhne okamžitě; manuál dává příklady 3–4 ms a 30 ms, nastavit jde cokoli mezi.',
    'ratio': 'RATIO: míra komprese signálu nad prahem, např. 3:1. Poměr 1:1 nekomprimuje vůbec.',
    'release': 'RELEASE (s): doběh – jak rychle kompresor přestane působit, např. 0,3 s. Na stupnici je i Auto.',
    'hpf': 'HPF (Hz): horní propust – zeslabí zvolenou nízkou frekvenci a vše pod ní. Polohy OFF, 30, 60, 105, 125, 185 Hz.',
    'makeup': 'MAKE-UP: výstupní zisk – dorovná hlasitost ztracenou kompresí. Stupnice 0 … +20.',
    'compressor': 'COMPRESSOR (ENGAGE): zapne kompresor. Vypnuto = bypass, zvuk prochází dál bez komprese.',
    'sidechain': 'EXTERNAL SIDE-CHAIN: detektor poslouchá zadní vstup SIDE-CHAIN (např. přes externí EQ) místo vlastního signálu.',
    'transformers': 'ENGAGE TRANSFORMERS: výstup přes diskrétní operační zesilovače a transformátory CineMag místo IC – jiná barva zvuku.',
 }},
}

DB = {'id': 'warmaudio.bus', 'manufacturer': 'Warm Audio', 'model': 'BUS-COMP', 'kind': 'compressor', 'format': '19" (výška v manuálu neuvedena)',
      'status': 'profil hotový – běh 30. 12. 02:16 (warmaudio.buscomp, jen ruční zadání, rozmístění neověřené)',
      'manual': 'Warm Audio BUS-COMP manual (bez verze), kopie cf3.zzounds.com/media/Product_Manual-0192ef03ee9dc6c71b1223402192b3dd.pdf',
      'note': 'hodnoty Ratio/Release/Attack, výška v U a typ spínačů neověřeny; HPF polohy ověřeny (s. 6, 10)'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [buscomp()]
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
        db['devices'] = [x for x in db['devices'] if x['id'] != DB['id']] + [DB]
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
