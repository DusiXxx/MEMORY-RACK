# Vlastni kresba panelu + profil (beh 1. 1. 2027, 04:16 UTC = 05:16 Praha):
#   SSL UltraViolet Stereo Equaliser (UV EQ, modul 500 series)
# Hodnoty VYHRADNE podle materialu SSL:
#   User Guide „UltraViolet Stereo Equaliser Module for 500 Series Racks“ (SSL Part 82BPHM01B, Rev. V2.0, prosinec 2022),
#     www.solidstatelogic.com/assets/uploads/downloads/500_UltraViolet_User_Guide.pdf, s. 4 a 6,
#   produktova stranka solidstatelogic.com/products/uv-eq (Tech spec).
# Poradi prvku na panelu guide v textu neuvadi -> layoutVerified=False. Sirka ve slotech neuvedena (ulozeno 1). Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, button, push, knob_ticks

URL_G = 'www.solidstatelogic.com/assets/uploads/downloads/500_UltraViolet_User_Guide.pdf'
URL_W = 'solidstatelogic.com/products/uv-eq'
SRC = ('SSL – User Guide „UltraViolet Stereo Equaliser Module for 500 Series Racks“ (SSL Part 82BPHM01B, Revision V2.0, December 2022), s. 4 a 6 (' +
       URL_G + '); produktová stránka UV EQ, Tech spec (' + URL_W + '), čteno 1. 1. 2027')

LF_F = ['30 Hz', '50 Hz', '70 Hz', '90 Hz']
HF_F = ['8 kHz', '12 kHz', '16 kHz', '20 kHz']
HPF = ['OFF', '30 Hz', '40 Hz', '50 Hz']


def uveq():
    W, H = 450, 2300
    col, ink = (40, 36, 60), (235, 235, 240)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(20, 18, 30), width=3)
    for y in (40, H - 40):
        d.ellipse((W / 2 - 18, y - 18, W / 2 + 18, y + 18), fill=(10, 10, 16))
    text_c(d, (W / 2, 100), 'STEREO EQUALISER', font(26), ink)
    text_c(d, (W / 2, 140), 'UVEQ', font(36), ink)
    text_c(d, (W / 2, H - 100), 'SSL', font(40), ink)
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 30), name.upper(), font(18), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=False), group=grp))

    def kn(cid, name, grp, x, y, r, note, mn='', mx='', ce=''):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 30), name.upper(), font(18), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False), group=grp))

    def bt(cid, name, grp, x, y, note):
        push(d, x, y, name.upper(), ink)
        b = button(cid, name, x, y, note, colour='#9b6cff', group=grp); b['verified'] = False
        c.append(b)

    # poradi podle poradi popisku v ilustraci guide (HPF/TRIM, HMF, LMF, IN, LF/HF) – neovereno
    sw('hpf', 'HPF', 'HPF / Trim', 130, 300, 40, HPF, 'HPF: stereo filtr 18 dB/okt, OFF / 30 / 40 / 50 Hz; OFF filtr úplně vyřadí (guide s. 6).')
    kn('trim', 'Trim', 'HPF / Trim', 320, 300, 44, 'TRIM: stereo výstupní trim ±12 dB, aretace 0 dB ve 12 h (guide s. 6).', '-12 dB', '+12 dB', '0')
    bt('hmf_focus', 'HMF Focus', 'HMF', 130, 500, 'FOCUS (HMF): zúží nastavené Q a rozšíří rozsah zisku nad ±9 dB (guide s. 6; stránka: až ±18 dB).')
    kn('hmf_gain', 'HMF Gain', 'HMF', 320, 520, 44, 'HMF GAIN: ±9 dB, aretace 0 dB (guide s. 6).', '-9 dB', '+9 dB', '0')
    kn('hmf_freq', 'HMF Freq', 'HMF', 130, 720, 44, 'HMF FREQ: plynule 600 Hz – 9 kHz (guide s. 6; stránka uvádí 400 Hz – 9 kHz).', '0.6 kHz', '9 kHz')
    kn('hmf_q', 'HMF Q', 'HMF', 320, 720, 40, 'HMF Q: proměnné Q; číselný rozsah guide neuvádí (s. 6).')
    bt('lmf_focus', 'LMF Focus', 'LMF', 130, 940, 'FOCUS (LMF): zúží nastavené Q a rozšíří rozsah zisku nad ±9 dB (guide s. 6; stránka: až ±18 dB).')
    kn('lmf_gain', 'LMF Gain', 'LMF', 320, 960, 44, 'LMF GAIN: ±9 dB, aretace 0 dB (guide s. 6).', '-9 dB', '+9 dB', '0')
    kn('lmf_freq', 'LMF Freq', 'LMF', 130, 1160, 44, 'LMF FREQ: plynule 100 Hz – 1,1 kHz (guide s. 6).', '0.1 kHz', '1.1 kHz')
    kn('lmf_q', 'LMF Q', 'LMF', 320, 1160, 40, 'LMF Q: proměnné Q; číselný rozsah guide neuvádí (s. 6).')
    bt('eq_in', 'In', 'Bypass', W / 2, 1380, 'IN: zapíná/vypíná celý modul pro L i P současně; svítí fialová LED u nápisu ULTRAVIOLET (guide s. 4).')
    sw('lf_freq', 'LF Freq', 'LF', 130, 1620, 40, LF_F, 'LF shelf: 30 / 50 / 70 / 90 Hz, stupňový (guide s. 4).')
    kn('lf_gain', 'LF Gain', 'LF', 320, 1620, 44, 'LF GAIN: ±9 dB, aretace 0 dB ve 12 h (guide s. 4).', '-9 dB', '+9 dB', '0')
    sw('hf_freq', 'HF Freq', 'HF', 130, 1880, 40, HF_F, 'HF shelf: 8 / 12 / 16 / 20 kHz, stupňový (guide s. 4).')
    kn('hf_gain', 'HF Gain', 'HF', 320, 1880, 44, 'HF GAIN: ±9 dB, aretace 0 dB ve 12 h (guide s. 4).', '-9 dB', '+9 dB', '0')
    save(img, 'ssluveq.jpg')
    return dict(id='ssl.uveq500', name='SSL UltraViolet Stereo EQ (500)', manufacturer='Solid State Logic', formFactor='500 series, 1 slot', slots500=1,
                kind='eq', category='mixing', w=W, h=H, image='ssluveq.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle User Guide SSL, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Rozmístění prvků: guide má jen ilustraci bez textového popisu, pořadí v kresbě je podle pořadí popisků v ilustraci a nemusí sedět. Pošli fotku zepředu.',
                               'Šířka modulu ve slotech 500 není v guide ani na stránce uvedena (uloženo 1 slot).',
                               'HMF: guide 600 Hz – 9 kHz (revize V2.0 „Correct HMF“) × stránka 400 Hz – 9 kHz – uloženo podle guide.',
                               'Q u HMF a LMF: číselný rozsah ani stupnice nejsou v textu uvedeny; Focus: hodnota zúžení Q neuvedena, zisk ±18 dB jen podle stránky.',
                               'Modul je stereo s jednou sadou ovladačů pro L i P (guide: IN přepíná oba kanály současně).'],
                controls=c)


HELP_C = {
    'hpf': 'HPF: stereo horní propust 18 dB/okt. Polohy OFF / 30 / 40 / 50 Hz; OFF filtr úplně vyřadí z cesty. Tip: 30–50 Hz na uklizení sub-basu na sběrnici.',
    'trim': 'TRIM: výstupní úroveň pro oba kanály, ±12 dB, aretace 0 dB ve 12 hodin. Dorovná hlasitost po ekvalizaci.',
    'hmf_focus': 'FOCUS (HMF): tlačítko, které zúží nastavené Q a rozšíří rozsah zisku pásma HMF nad normálních ±9 dB (stránka SSL: až ±18 dB). Na přesné zásahy do úzkého pásma.',
    'hmf_gain': 'HMF GAIN: zdvih/útlum horního středu ±9 dB (s Focus víc), aretace 0 dB.',
    'hmf_freq': 'HMF FREQ: plynule laditelný kmitočet horního středu 600 Hz – 9 kHz (stránka SSL uvádí 400 Hz – 9 kHz).',
    'hmf_q': 'HMF Q: šířka pásma horního středu, plynule. Číselný rozsah manuál neuvádí. Focus ji ještě zúží.',
    'lmf_focus': 'FOCUS (LMF): tlačítko, které zúží nastavené Q a rozšíří rozsah zisku pásma LMF nad normálních ±9 dB (stránka SSL: až ±18 dB).',
    'lmf_gain': 'LMF GAIN: zdvih/útlum dolního středu ±9 dB (s Focus víc), aretace 0 dB.',
    'lmf_freq': 'LMF FREQ: plynule laditelný kmitočet dolního středu 100 Hz – 1,1 kHz.',
    'lmf_q': 'LMF Q: šířka pásma dolního středu, plynule. Číselný rozsah manuál neuvádí. Focus ji ještě zúží.',
    'eq_in': 'IN: zapne/vypne celý modul (levý i pravý kanál současně). Když je zapnutý, svítí fialová LED u nápisu ULTRAVIOLET. Na porovnání s/bez EQ.',
    'lf_freq': 'LF FREQ: kmitočet basového shelfu, 4 polohy 30 / 50 / 70 / 90 Hz.',
    'lf_gain': 'LF GAIN: zdvih/útlum basového shelfu ±9 dB, aretace 0 dB ve 12 hodin.',
    'hf_freq': 'HF FREQ: kmitočet výškového shelfu, 4 polohy 8 / 12 / 16 / 20 kHz.',
    'hf_gain': 'HF GAIN: zdvih/útlum výškového shelfu ±9 dB, aretace 0 dB ve 12 hodin.',
}
HELP = {'ssl.uveq500': {'source': 'SSL UltraViolet User Guide V2.0 (' + URL_G + '), stránka ' + URL_W, 'controls': HELP_C}}

DB_NEW = [{'id': 'ssl.uveq500', 'manufacturer': 'Solid State Logic', 'model': 'UltraViolet Stereo EQ (UV EQ)', 'kind': 'eq', 'format': '500 series',
           'status': 'profil ssl.uveq500 hotový – běh 1. 1. 2027 05:16 (jen ruční zadání, rozmístění neověřené)',
           'manual': 'User Guide ' + URL_G + ', stránka ' + URL_W,
           'note': '15 ovladačů: HPF OFF/30/40/50, Trim ±12, HMF a LMF (Freq, Q, Gain ±9, Focus), IN, LF 30–90 Hz ±9, HF 8–20 kHz ±9; šířka ve slotech neuvedena.'}]

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [uveq()]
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
        nid = {x['id'] for x in DB_NEW}
        db['devices'] = [x for x in db['devices'] if x['id'] not in nid] + DB_NEW
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        print(p['id'], len(p['controls']), 'bez napovedy:', [x['id'] for x in p['controls'] if x['id'] not in h])
