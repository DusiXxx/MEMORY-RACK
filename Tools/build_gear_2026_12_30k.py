# Vlastni kresba panelu + profil (beh 30. 12. 2026, 21:16 Praha): Focusrite ISA 428 MkII (4kanalovy mikrofonni predzesilovac)
# Hodnoty VYHRADNE podle textu "ISA 428 MkII User Guide" 1.1 English (Focusrite, FA0438-03),
# Introduction s. 4, Front Panel / Channel Controls s. 5-7, Physical Characteristics s. 10, Specifications s. 17;
# fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/downloads/ISA%20428%20MkII%20User%20Guide%201.1%20English%20-%20EN.pdf
# Typ voliciho prvku u Gain / Input text uvadi jen castecne -> verified=False.
# Volitelna karta A-D (Clock select, Ext, Lock LED) se neuklada - typ ovladacu manual neuvadi.
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30k.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL = 'fael-downloads-prod.focusrite.com/customer/prod/s3fs-public/downloads/ISA%20428%20MkII%20User%20Guide%201.1%20English%20-%20EN.pdf'
SRC = ('Focusrite ISA 428 MkII User Guide 1.1 (English, FA0438-03), Introduction s. 4, Channel Controls s. 5–7, '
       'Physical Characteristics s. 10, Specifications s. 17; ' + URL + ' (čteno 30. 12. 2026)')


def isa428():
    W, H = 2400, 442
    col, ink = (38, 52, 92), (235, 235, 240)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 24, 40), (120, 126, 150))
    text_c(d, (W // 2, 30), 'FOCUSRITE  ISA 428 MkII  –  FOUR CHANNEL MIC PRE', font(22), ink)
    c = []
    # Power (neuklada se) vpravo
    d.rectangle((2270, 200, 2310, 240), fill=(20, 20, 20), outline=(200, 200, 200), width=2)
    text_c(d, (2290, 265), 'POWER', font(14), ink)
    for i in range(4):
        ch = f'c{i + 1}'; x0 = 150 + i * 520
        n = f'kanál {i + 1}'; grp = f'Channel {i + 1}'
        text_c(d, (x0 + 240, 70), grp.upper(), font(16), ink)
        # Instrument jack (neuklada se)
        d.ellipse((x0 + 470, 100, x0 + 500, 130), fill=(20, 20, 20), outline=(180, 180, 180), width=3)
        text_c(d, (x0 + 485, 145), 'INST', font(11), ink)
        c.append(dict(rotary(f'{ch}_input', 'Input', x0 + 40, 200, 18, ['Mic', 'Line', 'Instrument'],
                             f'Input: tlačítko krokuje zdroj Mic / Line / Instrument (s. 5; {n}).',
                             a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 40, 240), 'INPUT', font(12), ink)
        c.append(dict(rotary(f'{ch}_z_in', 'Z In', x0 + 120, 200, 18, ['Low 600 Ω', 'ISA 110 1.4 kΩ', 'Med 2.4 kΩ', 'High 6.8 kΩ'],
                             f'Z In: u mikrofonu tlačítko krokuje Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ; u Instrument přepíná High 2.4 MΩ / Low 470 kΩ; Line pevně 10 kΩ (s. 6; {n}).',
                             a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 120, 240), 'Z IN', font(12), ink)
        push(d, x0 + 200, 200, '', ink, w=40, h=30); text_c(d, (x0 + 200, 240), '30-60', font(12), ink)
        c.append(button(f'{ch}_range', '30–60', x0 + 200, 200,
                        f'30–60: přepne rozsah zisku mikrofonu z 0–30 dB na 30–60 dB (s. 5–6; {n}). Před stiskem dát Gain na minimum.',
                        colour='#d8d8d8', group=grp, w=40, h=30))
        knob_ticks(d, x0 + 320, 200, 38, 4, ink, a0=-90, a1=90)
        text_c(d, (x0 + 320, 268), 'GAIN', font(12), ink)
        c.append(dict(rotary(f'{ch}_gain', 'Gain', x0 + 320, 200, 38, ['0 / 30 dB', '10 / 40 dB', '20 / 50 dB', '30 / 60 dB'],
                             f'Gain: stupňový zisk po 10 dB – Mic 0–30 dB, se stisknutým 30–60 pak 30–60 dB; Line −20 až +10 dB (s. 5; {n}). Text neuvádí výslovně, že jde o otočný přepínač.',
                             a0=-90, a1=90, verified=False), group=grp))
        knob_ticks(d, x0 + 440, 210, 28, 11, ink)
        text_c(d, (x0 + 440, 268), 'TRIM', font(12), ink)
        c.append(dict(knob(f'{ch}_trim', 'Input Trim', x0 + 440, 210, 28,
                           f'Input Trim: plynulé doladění zisku – Mic 0 až +20 dB, Line až 20 dB, Instrument +10 až +40 dB (s. 5–6; {n}).',
                           minLabel='0 dB', maxLabel='+20 dB', colour='#303030', verified=True), group=grp))
        knob_ticks(d, x0 + 320, 340, 28, 11, ink)
        text_c(d, (x0 + 320, 395), 'FILTER Hz', font(12), ink)
        c.append(dict(knob(f'{ch}_hpf_freq', 'Filter Frequency', x0 + 320, 340, 28,
                           f'High Pass Filter: kmitočet zlomu horní propusti 16 Hz až 420 Hz, 18 dB/okt (s. 6; {n}).',
                           minLabel='16 Hz', maxLabel='420 Hz', colour='#303030', verified=True), group=grp))
        for k, nm, x, y, note in (
                ('p48', '+48V', x0 + 40, 340, '+48V: fantomové napájení jen na mikrofonní XLR; Line ani Instrument neovlivní (s. 6)'),
                ('phase', 'Phase', x0 + 120, 340, 'Phase: otočí polaritu zvoleného vstupu (s. 6)'),
                ('filter', 'Filter', x0 + 200, 340, 'Filter: zařadí horní propust 18 dB/okt do cesty zvoleného vstupu (s. 6)'),
                ('insert', 'Insert', x0 + 440, 340, 'Insert: vloží signál z Insert Return do cesty před výstup (s. 6)')):
            push(d, x, y, '', ink, w=40, h=30); text_c(d, (x, y + 32), nm.upper(), font(12), ink)
            c.append(button(f'{ch}_{k}', nm, x, y, f'{note}; {n}.', colour='#d8d8d8', group=grp, w=40, h=30))
    save(img, 'isa428_rack.jpg')
    return dict(id='focusrite.isa428', name='Focusrite ISA 428 MkII', manufacturer='Focusrite', formFactor='19" 2U', kind='preamp', category='mixing',
                w=W, h=H, image='isa428_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle ISA 428 MkII User Guide 1.1, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Horní propust: s. 6 uvádí rozsah 16–420 Hz, Specifications s. 17 „75 Hz knee frequency, 18 dB/octave“ – manuál to nevysvětluje; v profilu 16–420 Hz.',
                               'Z In u nástrojového vstupu má jen 2 polohy (High 2.4 MΩ / Low 470 kΩ, s. 17 překlep „kHz“); profil ukládá 4 mikrofonní polohy.',
                               'Typ prvků Input (tlačítko) a Gain („turned to minimum“) text neupřesňuje; Trim a Filter jako plynulé knoby bez stupnice.',
                               'Volitelná karta A-D (Clock 44.1–192 kHz, Ext, Lock LED): typ ovladačů manuál neuvádí → neukládá se.',
                               'Rozmístění ovladačů (pořadí zleva doprava) manuál neuvádí – kresba orientační. Power, Instrument jacky a LED metry se neukládají.'],
                controls=c)


HELP_C = {}
for i in range(4):
    ch = f'c{i + 1}'; n = f'kanál {i + 1}'
    HELP_C.update({
        f'{ch}_input': f'Input ({n}): volba zdroje – Mic (XLR vzadu), Line (vzadu, pevně 10 kΩ) nebo Instrument (jack vpředu).',
        f'{ch}_z_in': f'Z In ({n}): vstupní impedance – mikrofon Low 600 Ω, ISA 110 1.4 kΩ, Med 2.4 kΩ, High 6.8 kΩ; nástroj High 2.4 MΩ / Low 470 kΩ. Mění charakter zdroje; Line neovlivní.',
        f'{ch}_range': f'30–60 ({n}): přepne mikrofonní zisk z rozsahu 0–30 dB na 30–60 dB. Tip: před přepnutím stáhni Gain na minimum, ať nedostaneš skok hlasitosti.',
        f'{ch}_gain': f'Gain ({n}): hrubý zisk po 10 dB. Mic: 0–30 dB, se 30–60 pak 30–60 dB. Line: −20 až +10 dB. Jemně se dorovná knobem Trim.',
        f'{ch}_trim': f'Input Trim ({n}): plynulé doladění zisku – Mic 0 až +20 dB, Line až 20 dB navíc k Gain, Instrument +10 až +40 dB (u nástroje se zisk nastavuje jen tímto knobem).',
        f'{ch}_hpf_freq': f'Filter ({n}): kmitočet horní propusti 16 Hz až 420 Hz (18 dB/okt). Účinkuje jen se zapnutým tlačítkem Filter. Tip: ořízne hukot a dunění pod zvoleným kmitočtem.',
        f'{ch}_filter': f'Filter ({n}): zapne horní propust 18 dB/okt (kmitočet knobem Filter) pro zvolený vstup.',
        f'{ch}_insert': f'Insert ({n}): zařadí signál z Insert Return do cesty před výstup. Insert Send je aktivní vždy (za ziskem a filtrem).',
        f'{ch}_p48': f'+48V ({n}): fantomové napájení na mikrofonní XLR. Pozor: páskové a nesymetrické mikrofony může fantom poškodit.',
        f'{ch}_phase': f'Phase ({n}): otočí polaritu zvoleného vstupu – např. při dvou mikrofonech na jednom zdroji.',
    })
HELP = {'focusrite.isa428': {'source': 'Focusrite ISA 428 MkII User Guide 1.1, s. 5–7 a 17 (' + URL + ')',
                             'controls': HELP_C}}

DB_PATCH = {'status': 'ISA Two: profil focusrite.isatwo hotový – běh 30. 12. 13:16; ISA 428 MkII: profil focusrite.isa428 hotový – běh 30. 12. 21:16 (oba jen ruční zadání, rozmístění neověřené); ISA One nebráno (není 19")',
            'manual': 'Focusrite ISA Two User Guide v2.0, fael-downloads-prod.focusrite.com/customer/prod/downloads/isa_two_user_guide_v2_en.pdf; ISA 428 MkII User Guide 1.1, ' + URL}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [isa428()]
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
                x['note'] = x.get('note', '') + ' ISA 428 MkII: 40 ovladačů (4 kanály), filtr 16–420 Hz × „75 Hz knee“ (s. 17) v openQuestions.'
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
