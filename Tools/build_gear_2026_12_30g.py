# Vlastni kresba panelu + profil (beh 30. 12. 2026, 13:16 Praha): Focusrite ISA Two (2kanalovy mikrofonni predzesilovac)
# Hodnoty VYHRADNE podle textu "ISA Two User Guide" Version 2.0 (Focusrite Audio Engineering Ltd),
# Front Panel s. 4, Channel Controls s. 4-6, Channel Meters s. 6, Physical s. 8, Specifications s. 13;
# fael-downloads-prod.focusrite.com/customer/prod/downloads/isa_two_user_guide_v2_en.pdf
# + userguides.focusrite.com/hc/en-gb/articles/17525769795474-ISA-Two-controls-and-features.
# Typ voliciho prvku u Gain / Z In / Input (otocny / tlacitko) text uvadi jen castecne -> verified=False.
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL = 'fael-downloads-prod.focusrite.com/customer/prod/downloads/isa_two_user_guide_v2_en.pdf'
SRC = ('Focusrite ISA Two User Guide, Version 2.0 (Focusrite Audio Engineering Ltd), Front Panel s. 4, Channel Controls s. 4–6, '
       'Channel Meters s. 6, Physical s. 8, Specifications s. 13; ' + URL +
       ' a userguides.focusrite.com/hc/en-gb/articles/17525769795474-ISA-Two-controls-and-features (čteno 30. 12. 2026)')


def isatwo():
    W, H = 2400, 442
    col, ink = (38, 52, 92), (235, 235, 240)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 24, 40), (120, 126, 150))
    text_c(d, (W // 2, 30), 'FOCUSRITE  ISA TWO  –  DUAL MIC PRE', font(22), ink)
    c = []
    # Instrument vstupy (jen jack, neuklada se) vlevo
    for i, y in enumerate((170, 300)):
        d.ellipse((140, y - 20, 180, y + 20), fill=(20, 20, 20), outline=(180, 180, 180), width=3)
        text_c(d, (160, y + 38), f'INST {i + 1}', font(13), ink)
    # Power (neuklada se) vpravo
    d.rectangle((2210, 200, 2250, 240), fill=(20, 20, 20), outline=(200, 200, 200), width=2)
    text_c(d, (2230, 265), 'POWER', font(14), ink)
    for ch, x0 in (('c1', 260), ('c2', 1220)):
        n = 'kanál 1' if ch == 'c1' else 'kanál 2'; grp = 'Channel 1' if ch == 'c1' else 'Channel 2'
        text_c(d, (x0 + 440, 70), grp.upper(), font(16), ink)
        # LED metr (jen kresba)
        d.rectangle((x0 + 830, 110, x0 + 860, 330), fill=(20, 20, 20), outline=(150, 150, 150), width=2)
        text_c(d, (x0 + 845, 350), 'dBFS', font(12), ink)
        c.append(dict(rotary(f'{ch}_input', 'Input', x0 + 40, 220, 18, ['Mic', 'Line', 'Instrument'],
                             f'Input: volba zdroje Mic / Line / Instrument (s. 4; {n}). Zda tlačítko přepíná dokola, text neuvádí.',
                             a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 40, 260), 'INPUT', font(12), ink)
        c.append(dict(rotary(f'{ch}_z_in', 'Z In', x0 + 130, 220, 18, ['Low 600 Ω', 'ISA 110 1.4 kΩ', 'Med 2.4 kΩ', 'High 6.8 kΩ'],
                             f'Z In: vstupní impedance mikrofonního vstupu, tlačítko krokuje Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ (Table 1, s. 5; {n}). Line vstup má pevně 10 kΩ.',
                             a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 130, 260), 'Z IN', font(12), ink)
        push(d, x0 + 230, 220, '', ink, w=40, h=30); text_c(d, (x0 + 230, 260), '30-60', font(12), ink)
        c.append(button(f'{ch}_range', '30–60', x0 + 230, 220,
                        f'30–60: přepne rozsah zisku mikrofonu z 0–30 dB na 30–60 dB (s. 5; {n}). Před stiskem dát Gain na minimum.',
                        colour='#d8d8d8', group=grp, w=40, h=30))
        knob_ticks(d, x0 + 350, 220, 38, 4, ink, a0=-90, a1=90)
        text_c(d, (x0 + 350, 290), 'GAIN', font(12), ink)
        c.append(dict(rotary(f'{ch}_gain', 'Gain', x0 + 350, 220, 38, ['0 / 30 dB', '10 / 40 dB', '20 / 50 dB', '30 / 60 dB'],
                             f'Gain: stupňový zisk po 10 dB – Mic 0–30 dB, se stisknutým 30–60 pak 30–60 dB; Line −20 až +10 dB (s. 4–5, s. 13; {n}). Text neuvádí, že jde o otočný přepínač.',
                             a0=-90, a1=90, verified=False), group=grp))
        knob_ticks(d, x0 + 480, 220, 30, 11, ink)
        text_c(d, (x0 + 480, 280), 'TRIM', font(12), ink)
        c.append(dict(knob(f'{ch}_trim', 'Input Trim', x0 + 480, 220, 30,
                           f'Input Trim: plynulé doladění zisku – Mic/Line 0 až +20 dB, Instrument +10 až +40 dB (s. 4–5, s. 13; {n}).',
                           minLabel='0 dB', maxLabel='+20 dB', colour='#303030', verified=True), group=grp))
        knob_ticks(d, x0 + 600, 220, 30, 11, ink)
        text_c(d, (x0 + 600, 280), 'FILTER Hz', font(12), ink)
        c.append(dict(knob(f'{ch}_hpf_freq', 'Filter Frequency', x0 + 600, 220, 30,
                           f'Filter (High Pass Filter): kmitočet zlomu horní propusti 16 Hz až 420 Hz, 18 dB/okt (s. 5, s. 13; {n}).',
                           minLabel='16 Hz', maxLabel='420 Hz', colour='#303030', verified=True), group=grp))
        for k, nm, x, y, note in (
                ('filter', 'Filter', x0 + 600, 340, 'Filter: zařadí horní propust 18 dB/okt do cesty, platí pro zvolený vstup (s. 5)'),
                ('insert', 'Insert', x0 + 720, 340, 'Insert: vloží signál z Insert Return do cesty před výstup (s. 6)'),
                ('p48', '+48V', x0 + 40, 340, '+48V: fantomové napájení na mikrofonní XLR; Line ani Instrument neovlivní (s. 5)'),
                ('phase', 'Phase', x0 + 130, 340, 'Phase: otočí polaritu zvoleného vstupu (s. 4)')):
            push(d, x, y, '', ink, w=40, h=30); text_c(d, (x, y + 32), nm.upper(), font(12), ink)
            c.append(button(f'{ch}_{k}', nm, x, y, f'{note}; {n}.', colour='#d8d8d8', group=grp, w=40, h=30))
    save(img, 'isatwo_rack.jpg')
    return dict(id='focusrite.isatwo', name='Focusrite ISA Two', manufacturer='Focusrite', formFactor='19" 2U', kind='preamp', category='mixing',
                w=W, h=H, image='isatwo_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle ISA Two User Guide v2.0, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výška: text s. 8 píše „requires 1U of vertical rack space“, ale Specifications s. 13 uvádí výšku 88 mm (≈ 2U) – v profilu 2U podle rozměru, ověřit.',
                               'Typ prvků Input (tlačítko / přepínač) a Gain (stupňový, „turned to minimum“) text neupřesňuje; Z In je tlačítko krokující 4 impedance.',
                               'Rozmístění ovladačů na panelu (číslování v obrázku „clockwise“) z textu nelze odměřit – kresba orientační.',
                               'Power, Instrument jacky a LED metry (dBFS, 0 = 22 dBu, kalibrace vzadu) se neukládají.'],
                controls=c)


HELP_C = {}
for ch in ('c1', 'c2'):
    n = 'kanál 1' if ch == 'c1' else 'kanál 2'
    HELP_C.update({
        f'{ch}_input': f'Input ({n}): volba zdroje – Mic (XLR vzadu), Line (jack vzadu, pevně 10 kΩ) nebo Instrument (jack vpředu, DI, > 2 MΩ).',
        f'{ch}_z_in': f'Z In ({n}): vstupní impedance mikrofonu – Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ. Mění barvu a charakter mikrofonu; Line ani Instrument neovlivní.',
        f'{ch}_range': f'30–60 ({n}): přepne mikrofonní zisk z rozsahu 0–30 dB na 30–60 dB. Tip: před přepnutím stáhni Gain na minimum, ať nedostaneš ránu.',
        f'{ch}_gain': f'Gain ({n}): hrubý zisk po 10 dB. Mic: 0–30 dB, se 30–60 pak 30–60 dB. Line: −20 až +10 dB. Jemně se dorovná knobem Trim.',
        f'{ch}_trim': f'Input Trim ({n}): plynulé doladění zisku – Mic a Line 0 až +20 dB navíc k Gain, Instrument +10 až +40 dB (u nástroje se zisk nastavuje jen tímto knobem).',
        f'{ch}_hpf_freq': f'Filter ({n}): kmitočet horní propusti 16 Hz až 420 Hz (18 dB/okt). Účinkuje jen se zapnutým tlačítkem Filter. Tip: ořízne hukot a dunění pod zvoleným kmitočtem.',
        f'{ch}_filter': f'Filter ({n}): zapne horní propust 18 dB/okt (kmitočet knobem Filter) pro zvolený vstup.',
        f'{ch}_insert': f'Insert ({n}): zařadí signál z Insert Return (jack vzadu) do cesty před výstup. Insert Send je k dispozici vždy (za ziskem a filtrem).',
        f'{ch}_p48': f'+48V ({n}): fantomové napájení pro kondenzátorové mikrofony na XLR vstupu. Line ani Instrument neovlivní.',
        f'{ch}_phase': f'Phase ({n}): otočí polaritu zvoleného vstupu – např. při dvou mikrofonech na jednom zdroji.',
    })
HELP = {'focusrite.isatwo': {'source': 'Focusrite ISA Two User Guide, Version 2.0, s. 4–6 a 13 (' + URL + ')',
                             'controls': HELP_C}}

DB_PATCH = {'status': 'ISA Two: profil focusrite.isatwo hotový – běh 30. 12. 13:16 (jen ruční zadání, rozmístění neověřené); ISA One / ISA 428 plán',
            'manual': 'Focusrite ISA Two User Guide v2.0, ' + URL,
            'note': '20 ovladačů; rozpor výšky 1U (s. 8) × 88 mm (s. 13) v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [isatwo()]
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
        for x in db['devices']:
            if x['id'] == 'focusrite.isa':
                x.update(DB_PATCH)
            if x['id'] == 'chandler.tg1':
                x['note'] = ('Běh 30. 12. 13:16: samostatný manuál TG1 Limiter nenalezen (gear4music PDF = TG Microphone Cassette, '
                             'B&H 790219 = TG2) → nebráno.')
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
