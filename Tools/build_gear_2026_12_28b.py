# Vlastni kresba panelu + profil (beh 28. 12. 2026, 11:16): Heritage Audio 73 EQ JR (500 series, 1 slot)
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (typ knobu, poradi poloh,
# rozmisteni), se NEvymysli: verified=False a je to v openQuestions.
# Rozmisteni orientacni -> layoutVerified = False (fotka tuto kresbu necte, jen rucni zadani).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

SRC = 'Heritage Audio 73 EQ JR – 3 Band EQ 500 Series Module, manuál Rev. 1.0 (srpen 2022), s. 4 Getting Started (ovladače), s. 6 specifikace, s. 7 troubleshooting; adorama.com/col/productManuals/HA73EQJR.pdf'

def eq73jr():
    W, H = 450, 2300
    col, ink = (70, 78, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(110, 110, 120), width=3)
    text_c(d, (W / 2, 70), '73 EQ JR', font(44), ink)
    text_c(d, (W / 2, H - 60), 'HERITAGE AUDIO', font(26), ink)
    c = []
    knob_ticks(d, W / 2, 280, 85, 11, ink)
    text_c(d, (W / 2, 400), 'LINE INPUT GAIN', font(24), ink)
    c.append(knob('gain', 'LINE INPUT GAIN', W / 2, 280, 85,
                  'Vstupní (linkový) zisk, rozsah +6 až −20 dB (manuál s. 4); troubleshooting zmiňuje polohu „Off“ (s. 7). '
                  'Typ knobu a potisk stupnice manuál neuvádí – ukládá se poloha.', colour='#9a2a22', verified=False))
    bands = (('hf', 'HIGH SHELF', ['10 kHz', '12 kHz', '16 kHz', '20 kHz'], '±16 dB', '-16', '+16', 545),
             ('mid', 'MID PEAK', ['0.36 kHz', '0.7 kHz', '1.6 kHz', '3.2 kHz', '4.8 kHz', '7.2 kHz'], '±18 dB', '-18', '+18', 1100),
             ('lf', 'LOW SHELF', ['30 Hz', '60 Hz', '110 Hz', '220 Hz'], '±16 dB', '-16', '+16', 1655))
    for b, nm, opts, rng, mn, mx, y in bands:
        rotary_labels(d, W / 2, y, 50, [o.split(' ')[0] for o in opts], ink, size=18)
        text_c(d, (W / 2, y + 110), nm + ' FREQ', font(22), ink)
        r = rotary(b + '_freq', nm + ' FREQ', W / 2, y, 50, opts,
                   f'Volič kmitočtu {nm}: {", ".join(opts)} (manuál s. 4). Poloha OFF v manuálu není; pořadí poloh po otočení neověřeno.',
                   colour='#20242c', verified=False)
        c.append(r)
        gy = y + 260
        knob_ticks(d, W / 2, gy, 52, 11, ink)
        text_c(d, (W / 2, gy + 90), nm + ' GAIN', font(22), ink)
        kd = knob(b + '_gain', nm + ' GAIN', W / 2, gy, 52,
                  f'Zisk pásma {nm} {rng} (manuál s. 4). Typ knobu (plynulý / krokový) manuál neuvádí – ukládá se poloha.',
                  colour='#9a2a22', minLabel=mn, maxLabel=mx, centreLabel='0', verified=False)
        c.append(kd)
    push(d, W / 2, 2120, 'EQL', ink)
    bd = button('eql', 'EQL', W / 2, 2120, 'EQL: zapíná ekvalizér („Activates Equalizer“, manuál s. 4 a 7).', colour='#ff3b2a')
    bd['verified'] = False
    c.append(bd)
    save(img, 'heritage73eqjr.jpg')
    return dict(id='heritage.73eqjr', name='Heritage Audio 73 EQ JR', manufacturer='Heritage Audio', formFactor='500 series, 1 slot', slots500=1,
                kind='eq', category='mixing', w=W, h=H, image='heritage73eqjr.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle manuálu Heritage Audio, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Manuál má kresbu panelu jen s čísly 1–8; přiřazení čísel k ovladačům a rozmístění neověřeno – pošli fotku zepředu.',
                               'Manuál neuvádí, zda jsou knoby zisku plynulé, nebo krokové, ani zda jsou soustředné s voliči kmitočtu.',
                               'Pořadí poloh voličů kmitočtu po otočení neověřeno; poloha OFF u voličů v manuálu není.',
                               'Poloha „Off“ knobu LINE INPUT GAIN (troubleshooting s. 7) – kde na stupnici leží, manuál neříká.',
                               'Horní propust (HPF) manuál u tohoto modulu neuvádí – v profilu není.'],
                controls=c)

HELP = {'heritage.73eqjr': {'source': 'manuál Heritage Audio 73 EQ JR Rev. 1.0, s. 3–4 a 6–7', 'controls': {
    'gain': 'LINE INPUT GAIN: linkový předzesilovač před EQ, +6 až −20 dB. Tip podle manuálu: při velkých zdvizích EQ ubírej, ať nepřebudíš převodník. Když modul nehraje, zkontroluj, že knob není v poloze „Off“.',
    'hf_freq': 'HIGH SHELF – kmitočet výškového shelvingu (Baxandall): 10, 12, 16 nebo 20 kHz. Proti klasické 73 (pevně 12 kHz) má JR na výběr 4 kmitočty.',
    'hf_gain': 'HIGH SHELF GAIN: zdvih nebo útlum výšek ±16 dB na zvoleném kmitočtu.',
    'mid_freq': 'MID PEAK – kmitočet středního pásma (peak, dvojitá cívka): 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz.',
    'mid_gain': 'MID PEAK GAIN: zdvih nebo útlum středu ±18 dB. Manuál: „hutné“ nízké a „sladké“ vysoké středy.',
    'lf_freq': 'LOW SHELF – kmitočet basového shelvingu (Baxandall): 30, 60, 110 nebo 220 Hz.',
    'lf_gain': 'LOW SHELF GAIN: zdvih nebo útlum basů ±16 dB na zvoleném kmitočtu.',
    'eql': 'EQL: zapne ekvalizér. Když EQ nic nedělá, zkontroluj, že je EQL stisknuté.',
}}}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [eq73jr()]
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
