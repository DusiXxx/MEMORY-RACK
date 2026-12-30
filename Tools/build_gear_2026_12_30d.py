# Vlastni kresba panelu + profil (beh 30. 12. 2026, 08:16 Praha): SPL Iron (Model 1520 / 1524, stereo elektronkovy mastering kompresor)
# Hodnoty VYHRADNE podle textu manualu "IRON Mastering Compressor – Manual", Version 1.2 – 11/2015 (SPL electronics GmbH),
# Control Elements s. 12-18, Time Values s. 19, Specifications s. 20 (4U); kopie r2.gear4music.com/media/26/263670/download_263670.pdf.
# Popisky stupnic jsou v manualu jen v obrazku -> kde text hodnoty neuvadi, uklada se poloha (verified=False + openQuestions).
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

SRC = ('SPL IRON Mastering Compressor – Manual, Version 1.2 – 11/2015 (SPL electronics GmbH; Black = Model 1520, Red = Model 1524), '
       'Control Elements s. 12–18, Time Values s. 19, Specifications s. 20 (19" 4U); kopie r2.gear4music.com/media/26/263670/download_263670.pdf '
       '(čteno 30. 12. 2026)')

POS = ' Popisky stupnice jsou v manuálu jen v obrázku panelu – ukládá se poloha.'
RECT = ['GE 1mF', 'GE 2mF', 'LED 3.3mF', 'Si 330nF', 'Ge 220nF', 'Ge/Si 100nF']
SCEQ = ['Off', '1', '2', '3', '4', 'EXT']
SIX = ['1 (Fast)', '2', '3', '4', '5', '6 (Slow)']
TRIM = ['−', '0', '+']


def iron():
    W, H = 2400, 884
    col, ink = (28, 28, 30), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W // 2, 50), 'SPL  IRON  –  MASTERING COMPRESSOR', font(26), ink)
    c = []
    for ch, y0 in (('l', 230), ('r', 650)):
        grp = 'Left' if ch == 'l' else 'Right'; cz = 'levý kanál' if ch == 'l' else 'pravý kanál'
        text_c(d, (110, y0), grp.upper(), font(20), ink)
        # Input (6 kroku po 2 dB) + prepinac -/0/+
        x = 260
        rotary_labels(d, x, y0, 44, ['1', '2', '3', '4', '5', '6'], ink, size=14)
        text_c(d, (x, y0 + 95), 'INPUT', font(16), ink)
        c.append(dict(rotary(f'{ch}_input', 'Input', x, y0, 44, ['1', '2', '3', '4', '5', '6'],
                             f'Input: šestikrokový otočný ovladač, mění vstupní úroveň v krocích po 2 dB; směr (zesílení / zeslabení) volí přepínač −/0/+ (s. 13; {cz}).' + POS,
                             verified=False), group=grp))
        c.append(dict(rotary(f'{ch}_input_sw', 'Input −/0/+', x + 120, y0, 22, TRIM,
                             f'Třípolohový přepínač vstupu: − zeslabí, střed = neaktivní (výchozí), + zesílí o hodnotu knobu Input (s. 13; {cz}). Typ přepínače (páčka) neověřen.',
                             a0=-45, a1=45, verified=False), group=grp))
        # Threshold 41 kroku
        x = 560
        knob_ticks(d, x, y0, 62, 41, ink, L=6, w=2)
        text_c(d, (x, y0 + 100), 'THRESHOLD', font(16), ink)
        c.append(dict(knob(f'{ch}_threshold', 'Threshold', x, y0, 62,
                           f'Threshold: potenciometr s aretací, 41 kroků (s. 13; {cz}). Při Link se použije Threshold levého kanálu i pro pravý (s. 18).' + POS,
                           colour='#1a1a1a', verified=False), group=grp))
        # Tube Bias
        x = 780
        rotary_labels(d, x, y0, 30, ['Low', 'Mid', 'High'], ink, a0=-60, a1=60, size=14)
        text_c(d, (x, y0 + 80), 'TUBE BIAS', font(15), ink)
        c.append(dict(rotary(f'{ch}_bias', 'Tube Bias', x, y0, 30, ['Low', 'Mid', 'High'],
                             f'Tube Bias: tři nastavení předpětí elektronek Low, Mid, High; vyšší Bias = víc gain reduction (s. 14; {cz}). Typ přepínače neověřen.',
                             a0=-60, a1=60, verified=False), group=grp))
        # Attack, Release
        for j, (k, nm, cs) in enumerate((('attack', 'Attack', 'Attack: šest kroků od Fast po Slow (s. 14'),
                                         ('release', 'Release', 'Release: šest kroků od Fast po Slow (s. 15'))):
            x = 960 + j * 190
            rotary_labels(d, x, y0, 40, ['F', '2', '3', '4', '5', 'S'], ink, size=14)
            text_c(d, (x, y0 + 90), nm.upper(), font(16), ink)
            c.append(dict(rotary(f'{ch}_{k}', nm, x, y0, 40, SIX,
                                 cs + f'; {cz}). Skutečný čas závisí na voliči Rectifier – tabulka Time Values s. 19, hodnoty „nejsou absolutní“.',
                                 verified=False), group=grp))
        # Rectifier
        x = 1340
        rotary_labels(d, x, y0, 44, RECT, ink, size=12)
        text_c(d, (x, y0 + 95), 'RECTIFIER', font(16), ink)
        c.append(dict(rotary(f'{ch}_rectifier', 'Rectifier', x, y0, 44, RECT,
                             f'Rectifier: šest charakteristik usměrňovače v sidechainu (germanium, křemík, LED) – mění časy Attack/Release (s. 15 a 19; {cz}).',
                             verified=False), group=grp))
        # Side Chain EQ
        x = 1580
        rotary_labels(d, x, y0, 40, SCEQ, ink, size=13)
        text_c(d, (x, y0 + 90), 'SIDE CHAIN EQ', font(15), ink)
        c.append(dict(rotary(f'{ch}_sceq', 'Side Chain EQ', x, y0, 40, SCEQ,
                             f'Side Chain EQ: Off, čtyři předvolby filtru v sidechainu, EXT = externí sidechain ze zadního konektoru (s. 16; {cz}). Text uvádí jednou „Position 3-5“ – přiřazení předvoleb ke křivkám neověřeno.',
                             verified=False), group=grp))
        # Output (knob) + prepinac -/0/+
        x = 1800
        knob_ticks(d, x, y0, 44, 6, ink)
        text_c(d, (x, y0 + 90), 'OUTPUT', font(16), ink)
        c.append(dict(knob(f'{ch}_output', 'Output', x, y0, 44,
                           f'Output: výstupní úroveň, ovládá se stejně jako vstup (s. 13; {cz}). Počet kroků a hodnoty text neuvádí (jen diagram s. 8).' + POS,
                           colour='#1a1a1a', verified=False), group=grp))
        c.append(dict(rotary(f'{ch}_output_sw', 'Output −/0/+', x + 110, y0, 22, TRIM,
                             f'Třípolohový přepínač výstupu: − zeslabí, střed = neaktivní (výchozí), + zesílí (s. 13; {cz}). Typ přepínače neověřen.',
                             a0=-45, a1=45, verified=False), group=grp))
        # VU switch
        x = 2060
        c.append(dict(rotary(f'{ch}_vu', 'VU Switch', x, y0, 24, ['GR', 'VU 0 dB', 'VU +10 dB'],
                             f'VU Switch: třípolohový, přepne VU-metr mezi Gain Reduction a výstupní úrovní (0 dB / +10 dB); pro každý metr zvlášť (s. 18; {cz}).',
                             a0=-45, a1=45, verified=False), group=grp))
        text_c(d, (x, y0 + 70), 'VU', font(15), ink)
        # Channel on (oranzove podsvicene)
        x = 2230
        push(d, x, y0, grp.upper() + ' ON', ink, w=56, h=40)
        bd = button(f'{ch}_on', 'Channel ' + grp, x, y0, f'Oranžově podsvícený spínač, zapne/vypne {cz} (s. 18). Umístění „uprostřed panelu“ – v kresbě neověřeno.',
                    colour='#ff9a1a', group=grp, w=56, h=40)
        bd['verified'] = False
        c.append(bd)
    # spolecne
    yc = 440
    text_c(d, (300, yc), 'COMMON', font(18), ink)
    x = 900
    knob_ticks(d, x, yc, 34, 11, ink)
    text_c(d, (x, yc + 70), 'INTERVAL', font(15), ink)
    c.append(dict(knob('interval', 'Auto Bypass Interval', x, yc, 34,
                       'Interval automatického bypassu (porovnání se zpracovaným signálem): úplně vlevo nejkratší, po směru hodin delší (s. 17). Zda je společný pro oba kanály, text neuvádí.' + POS,
                       colour='#1a1a1a', verified=False), group='Common'))
    x = 1200
    opts = ['Bypass', 'AirBass', 'Tape Roll-Off']
    rotary_labels(d, x, yc, 28, opts, ink, a0=-60, a1=60, size=13)
    c.append(dict(rotary('airbass', 'AirBass / Bypass / Tape Roll-Off', x, yc, 28, opts,
                         'Přepínač dvou pasivních filtrů: Bypass, AirBass nebo Tape Roll-Off (s. 17). Pořadí poloh a typ přepínače text neuvádí; zda je společný, neověřeno.',
                         a0=-60, a1=60, verified=False), group='Common'))
    x = 1500
    push(d, x, yc, 'LINK', ink, w=56, h=40)
    bd = button('link', 'Link', x, yc, 'Link: nastavení levého kanálu (Threshold, Attack, Release, Bias, Side Chain EQ, Rectifier) se použije i pro pravý (s. 18). Typ spínače neověřen.',
                colour='#ff9a1a', group='Common', w=56, h=40)
    bd['verified'] = False
    c.append(bd)
    save(img, 'iron_rack.jpg')
    return dict(id='spl.iron', name='SPL Iron', manufacturer='SPL', formFactor='19" 4U', kind='compressor', category='mastering',
                w=W, h=H, image='iron_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu SPL IRON Version 1.2, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Popisky stupnic (Input 2–12, Threshold, Output 1–12, Interval, VU) jsou v manuálu jen v obrázku panelu – ukládá se poloha.',
                               'Počet kroků knobu Output text neuvádí (jen „stejně jako vstup“); v profilu spojitý knob.',
                               'Side Chain EQ: text říká „Off, four presets, EXT“, ale i „Position 3-5“ – přiřazení křivek neověřeno.',
                               'Zda jsou Interval a přepínač AirBass / Tape Roll-Off společné pro oba kanály, text neuvádí (panel v obrázku má jeden Interval).',
                               'Typ přepínačů −/0/+, Tube Bias, VU a Link (páčka / tlačítko) text neuvádí.',
                               'Trimr CAL (kalibrace GR metru) se neukládá. Zadní On/Off, GND LIFT a volič napětí se neukládají.'],
                controls=c)


HELP_C = {}
for ch in ('l', 'r'):
    n = 'levý' if ch == 'l' else 'pravý'
    HELP_C.update({
        f'{ch}_input': f'Input ({n}): mění vstupní úroveň v 6 krocích po 2 dB. Jestli přidává, nebo ubírá, určuje přepínač −/0/+ vedle. Tip: vstupem nastavíš, jak tvrdě signál narazí na elektronky.',
        f'{ch}_input_sw': f'Input −/0/+ ({n}): − = zeslabit, 0 = vstupní knob neaktivní (výchozí), + = zesílit o hodnotu knobu Input.',
        f'{ch}_threshold': f'Threshold ({n}): práh komprese, potenciometr s aretací ve 41 krocích – přesný recall. Iron nemá pevný Ratio, poměr roste s hloubkou komprese.',
        f'{ch}_bias': f'Tube Bias ({n}): předpětí elektronek Low / Mid / High. Vyšší Bias = víc gain reduction při stejném prahu.',
        f'{ch}_attack': f'Attack ({n}): 6 kroků od Fast po Slow. Skutečný čas v ms závisí na voliči Rectifier (tabulka v manuálu s. 19, orientační hodnoty).',
        f'{ch}_release': f'Release ({n}): 6 kroků od Fast po Slow; skutečný čas závisí na voliči Rectifier (s. 19).',
        f'{ch}_rectifier': f'Rectifier ({n}): 6 typů usměrňovače v sidechainu (GE 1mF, GE 2mF, LED 3.3mF, Si 330nF, Ge 220nF, Ge/Si 100nF). Mění charakter i rozsah časů Attack/Release – např. LED 3.3mF je nejpomalejší.',
        f'{ch}_sceq': f'Side Chain EQ ({n}): Off, 4 předvolby filtru v sidechainu nebo EXT (externí sidechain ze zadního jacku). Filtr mění, na co kompresor reaguje (např. méně na basy).',
        f'{ch}_output': f'Output ({n}): výstupní úroveň (make-up), ovládá se stejně jako vstup spolu s přepínačem −/0/+.',
        f'{ch}_output_sw': f'Output −/0/+ ({n}): − = zeslabit, 0 = výstupní knob neaktivní (výchozí), + = zesílit.',
        f'{ch}_vu': f'VU Switch ({n}): co ukazuje VU-metr – GR (gain reduction), nebo výstupní úroveň s referencí 0 dB či +10 dB.',
        f'{ch}_on': f'Channel ({n}): oranžově podsvícený spínač – zapne nebo vypne zpracování kanálu.',
    })
HELP_C.update({
    'interval': 'Auto Bypass Interval: jak dlouho se střídá zpracovaný a nezpracovaný signál při automatickém bypassu (pro porovnání). Úplně vlevo nejkratší.',
    'airbass': 'AirBass / Bypass / Tape Roll-Off: dva pasivní filtry na výstupu – AirBass, nebo Tape Roll-Off (útlum výšek jako u pásku); Bypass = bez filtru.',
    'link': 'Link: pravý kanál převezme nastavení levého (Threshold, Attack, Release, Bias, Side Chain EQ, Rectifier) – pro stereo bus.',
})
HELP = {'spl.iron': {'source': 'manuál SPL IRON Mastering Compressor, Version 1.2 – 11/2015, s. 12–19 (kopie r2.gear4music.com/media/26/263670/download_263670.pdf)',
                     'controls': HELP_C}}

DB = {'id': 'spl.iron', 'manufacturer': 'SPL', 'model': 'Iron', 'kind': 'compressor', 'format': '19" 4U',
      'status': 'profil hotový – běh 30. 12. 08:16 (spl.iron, jen ruční zadání, rozmístění neověřené)',
      'manual': 'SPL IRON Manual Version 1.2 – 11/2015, kopie r2.gear4music.com/media/26/263670/download_263670.pdf',
      'note': '2 × 12 ovladačů + 3 společné; opraveno: 4U (Specifications s. 20), ne 2U. Popisky stupnic jen v obrázku.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [iron()]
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
