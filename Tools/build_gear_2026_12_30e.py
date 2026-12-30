# Vlastni kresba panelu + profil (beh 30. 12. 2026, 10:16 Praha): Universal Audio 2-610 (2kanalovy elektronkovy predzesilovac)
# Hodnoty VYHRADNE podle textu manualu "Model 2-610 Dual Channel Tube Preamplifier", Part Number 65-0008, Revision 1.2/WS
# (c) 2007 Universal Audio, Inc.; Specifications s. 1 (3.5" vyska = 2U), Front Panel s. 2-5; kopie
# cf3.zzounds.com/media/2-610-manual-4274585670d809dcc49c7026bda3c532.pdf.
# Kde text hodnoty netyka konkretniho ovladace (popisky jen v Figure 1), verified=False + openQuestions.
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

SRC = ('Universal Audio Model 2-610 Dual Channel Tube Preamplifier – manual, Part Number 65-0008, Revision 1.2/WS (© 2007 Universal Audio, Inc.), '
       'Specifications s. 1 (19" × 3,5" = 2U), Front Panel s. 2–5; kopie cf3.zzounds.com/media/2-610-manual-4274585670d809dcc49c7026bda3c532.pdf '
       '(čteno 30. 12. 2026)')

EQG = ['−9', '−6', '−4.5', '−3', '−1.5', '0', '+1.5', '+3', '+4.5', '+6', '+9']
LOWF = ['70', '100', '200']
HIF = ['4.5K', '7K', '10K']
GAIN = ['−10', '−5', '0', '+5', '+10']
INSEL = ['Mic', 'Line', 'Hi-Z']


def ua2610():
    W, H = 2400, 442
    col, ink = (30, 30, 32), (230, 230, 230)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W // 2, 34), 'UNIVERSAL AUDIO  2-610  –  DUAL CHANNEL TUBE PREAMPLIFIER', font(22), ink)
    c = []
    for ch, x0 in (('c1', 130), ('c2', 1330)):
        grp = 'Channel 1' if ch == 'c1' else 'Channel 2'; cz = 'kanál 1' if ch == 'c1' else 'kanál 2'
        y = 230
        text_c(d, (x0 + 20, 80), grp.upper(), font(18), ink)
        # Hi-Z jack (jen kresba)
        d.ellipse((x0 - 4, y - 18, x0 + 32, y + 18), fill=(8, 8, 8), outline=(140, 140, 140), width=3)
        text_c(d, (x0 + 14, y + 40), 'HI-Z', font(14), ink)
        x = x0 + 130
        rotary_labels(d, x, y, 30, INSEL, ink, a0=-60, a1=60, size=14)
        text_c(d, (x, y + 80), 'INPUT', font(15), ink)
        c.append(dict(rotary(f'{ch}_input', 'Input Select', x, y, 30, INSEL,
                             f'Input Select: volí vstup Mic, Line nebo Hi-Z (s. 3; {cz}). Typ přepínače a volba impedance (Mic 500 / 2.0K, Hi-Z 47K / 2.2M) text nepřiřazuje ke konkrétním polohám.',
                             a0=-60, a1=60, verified=False), group=grp))
        x = x0 + 280
        rotary_labels(d, x, y, 40, GAIN, ink, size=14)
        text_c(d, (x, y + 90), 'GAIN', font(15), ink)
        c.append(dict(rotary(f'{ch}_gain', 'Gain', x, y, 40, GAIN,
                             f'Gain: přepínač zisku vstupního stupně po 5 dB (s. 3; {cz}). Popisky −10 … +10 jen z textové vrstvy obrázku – počet poloh neověřen.',
                             colour='#7a1a1a', verified=False), group=grp))
        x = x0 + 450
        knob_ticks(d, x, y, 40, 11, ink)
        text_c(d, (x, y + 90), 'LEVEL', font(15), ink)
        c.append(dict(knob(f'{ch}_level', 'Level', x, y, 40,
                           f'Level: výstupní úroveň (s. 3; {cz}). Čísla na stupnici NEJSOU dB (s. 3); popisky 0–10 jen z textové vrstvy obrázku.',
                           minLabel='0', maxLabel='10', colour='#1a1a1a', verified=False), group=grp))
        x = x0 + 600
        push(d, x, y - 40, '−15 dB PAD', ink, w=40, h=30)
        bd = button(f'{ch}_pad', '−15 dB Pad', x, y - 40, f'−15 dB Pad: zeslabí vstupní signál o 15 dB (s. 4; {cz}). Typ spínače text neuvádí.',
                    colour='#b0b0b0', group=grp, w=40, h=30)
        bd['verified'] = False
        c.append(bd)
        c.append(dict(rotary(f'{ch}_polarity', 'Polarity', x, y + 70, 20, ['IN ø', 'OUT ø'],
                             f'Polarity: páčkový přepínač IN ø (pin 2 hot) / OUT ø (pin 3 hot) (s. 4; {cz}).',
                             a0=-40, a1=40, verified=True), group=grp))
        text_c(d, (x, y + 110), 'POLARITY', font(13), ink)
        for j, (k, nm, fr, s) in enumerate((('low', 'Low', LOWF, 'Hz'), ('high', 'High', HIF, ''))):
            x = x0 + 740 + j * 230
            c.append(dict(rotary(f'{ch}_{k}_freq', f'{nm} EQ Frequency', x, y - 90, 18, fr,
                                 f'{nm} EQ Frequency: třípolohový páčkový přepínač kmitočtu {", ".join(fr)} (s. 4; {cz}).' + (' Jednotky v textu nejsou uvedeny.' if k == 'low' else ''),
                                 a0=-40, a1=40, verified=True), group=grp))
            text_c(d, (x, y - 130), f'{nm.upper()}  ' + ' '.join(fr), font(12), ink)
            rotary_labels(d, x, y + 30, 40, EQG, ink, size=11)
            text_c(d, (x, y + 120), nm.upper() + ' EQ', font(14), ink)
            c.append(dict(rotary(f'{ch}_{k}_gain', f'{nm} EQ Boost/Cut', x, y + 30, 40, EQG,
                                 f'{nm} EQ Boost/Cut: přepínač 11 poloh −9, −6, −4.5, −3, −1.5, 0, +1.5, +3, +4.5, +6, +9 dB (s. 4; {cz}).',
                                 verified=True), group=grp))
    # stredni sekce: +48 V na kanal (Power se neuklada)
    for i, ch in enumerate(('c1', 'c2')):
        x = 1230 + (i * 2 - 1) * 40; y = 300
        push(d, x, y, '+48V ' + str(i + 1), ink, w=30, h=40)
        bd = button(f'{ch}_48v', f'+48 V (kanál {i + 1})', x, y, f'Páčkový spínač: nahoře = fantomové napájení 48 V na MIC INPUT kanálu {i + 1} (s. 4). Umístění ve střední sekci – v kresbě orientační.',
                    colour='#d0d0d0', group='Channel 1' if ch == 'c1' else 'Channel 2', w=30, h=40)
        bd['verified'] = False
        c.append(bd)
    text_c(d, (1230, 160), 'POWER', font(14), ink)
    d.ellipse((1215, 190, 1245, 220), fill=(120, 40, 20), outline=(150, 150, 150), width=2)
    save(img, 'ua2610_rack.jpg')
    return dict(id='ua.2610', name='Universal Audio 2-610', manufacturer='Universal Audio', formFactor='19" 2U', kind='preamp', category='mixing',
                w=W, h=H, image='ua2610_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu UA 2-610 Revision 1.2/WS, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Gain: text říká jen „po 5 dB“ (příklady −10, −5); polohy −10 … +10 vzaty z textové vrstvy Figure 1 – počet poloh neověřen.',
                               'Level: rozsah ani dB text neuvádí („čísla nejsou dB“); 0–10 jen z textové vrstvy obrázku.',
                               'Input Select: jak se volí impedance Mic 500 / 2.0K a Hi-Z 47K / 2.2M (samostatný přepínač, nebo polohy), text neuvádí – v profilu jen Mic / Line / Hi-Z.',
                               'Typ přepínačů Input Select, Gain, Pad a Power text neuvádí. Low EQ kmitočty bez jednotek (zřejmě Hz).',
                               'Power a kontrolka se neukládají. Zadní volič napětí se neukládá (s. 5 × s. 6 si odporují).'],
                controls=c)


HELP_C = {}
for ch in ('c1', 'c2'):
    n = 'kanál 1' if ch == 'c1' else 'kanál 2'
    HELP_C.update({
        f'{ch}_input': f'Input Select ({n}): vybírá vstup – Mic (XLR vzadu), Line (XLR vzadu) nebo Hi-Z (jack vpředu, pro kytaru/basu). Mic má impedanci 500 Ω nebo 2 kΩ, Hi-Z 47 kΩ nebo 2,2 MΩ – jiná impedance mění barvu zvuku.',
        f'{ch}_gain': f'Gain ({n}): zisk vstupního elektronkového stupně po 5 dB. Tip: vyšší Gain a nižší Level = víc „špinavé“ elektronkové barvy, nižší Gain a vyšší Level = čistší.',
        f'{ch}_level': f'Level ({n}): výstupní úroveň. Čísla 0–10 na stupnici nejsou dB – jen orientační poloha.',
        f'{ch}_pad': f'−15 dB Pad ({n}): zeslabí vstup o 15 dB – pro hlasité zdroje, aby se vstupní stupeň nepřebudil.',
        f'{ch}_polarity': f'Polarity ({n}): IN ø = pin 2 je „hot“ (normál), OUT ø = pin 3 je „hot“ (otočená fáze). Hodí se při více mikrofonech na jednom zdroji.',
        f'{ch}_low_freq': f'Low EQ Frequency ({n}): kmitočet basového pásma 70, 100 nebo 200 (Hz).',
        f'{ch}_low_gain': f'Low EQ Boost/Cut ({n}): zdvih/útlum basů v krocích −9, −6, −4.5, −3, −1.5, 0, +1.5, +3, +4.5, +6, +9 dB. 0 = bez zásahu.',
        f'{ch}_high_freq': f'High EQ Frequency ({n}): kmitočet výškového pásma 4.5K, 7K nebo 10K.',
        f'{ch}_high_gain': f'High EQ Boost/Cut ({n}): zdvih/útlum výšek v krocích −9 … +9 dB (11 poloh). 0 = bez zásahu.',
        f'{ch}_48v': f'+48 V ({n}): páčka nahoře = fantomové napájení 48 V na mikrofonní vstup (pro kondenzátorové mikrofony). Páskové mikrofony raději bez phantomu.',
    })
HELP = {'ua.2610': {'source': 'manuál Universal Audio Model 2-610, Revision 1.2/WS (© 2007), s. 1–5 (kopie cf3.zzounds.com/media/2-610-manual-4274585670d809dcc49c7026bda3c532.pdf)',
                    'controls': HELP_C}}

DB = {'id': 'ua.2610', 'manufacturer': 'Universal Audio', 'model': '2-610', 'kind': 'preamp', 'format': '19" 2U',
      'status': 'profil hotový – běh 30. 12. 10:16 (ua.2610, jen ruční zadání, rozmístění neověřené)',
      'manual': 'UA Model 2-610 manual Rev. 1.2/WS (© 2007), kopie cf3.zzounds.com/media/2-610-manual-4274585670d809dcc49c7026bda3c532.pdf',
      'note': '2 × 10 ovladačů; Gain/Level popisky jen z obrázku. SOLO/610 a 6176 zůstávají v plánu (ua.610b).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [ua2610()]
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
        for x in db['devices']:
            if x['id'] == 'behringer.px3000':
                x['note'] = ('Oficiální Quick Start Guide V 6.0 (Music Tribe CDN) popisuje jen režimy NORMAL / HALF-NORMAL / THRU, '
                             'žádný přepínač režimu ani jiný ovladač → zatím bez ovladačů (běh 30. 12. 10:16).')
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
