# Vlastni kresba panelu + profil (beh 30. 12. 2026, 04:16 Praha): SPL Passeq Model 2595 (2kanalovy pasivni EQ, 4U)
# Hodnoty VYHRADNE podle anglickeho manualu SPL "Passive Equalizer with 120V Makeup Amplifiers – Passeq Model 2595",
# Version 1.0 – 7/2006 (© 2008 SPL electronics GmbH), s. 6–8, 10–15, 25; kopie
# www.musicalstore2005.com/strumenti_accessori/spl-passeq.pdf. Tistene popisky panelu jsou v PDF jen v obrazku ->
# nazvy pasem podle textu (s. 7, 11–15); kmitocty z tabulky s. 12–13 (zahlavi tabulky si s textem s. 15 odporuje –
# brano podle textu: 580 Hz – 19,5 kHz = MHF-HF Cut). Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

SRC = ('SPL Passive Equalizer with 120V Makeup Amplifiers – Passeq Model 2595, manuál Version 1.0 – 7/2006 (© 2008 SPL electronics GmbH), EN '
       's. 6–8 (popis), s. 10–11 (zadní a čelní panel), s. 12–15 (kmitočty, rozsahy, Output), s. 25 (technická data); kopie '
       'www.musicalstore2005.com/strumenti_accessori/spl-passeq.pdf (čteno 30. 12. 2026)')

F = {
 'lfboost':  ['10 Hz', '15 Hz', '18 Hz', '26 Hz', '40 Hz', '54 Hz', '80 Hz', '120 Hz', '180 Hz', '240 Hz', '380 Hz', '550 Hz'],
 'lfcut':    ['30 Hz', '42 Hz', '60 Hz', '95 Hz', '140 Hz', '180 Hz', '270 Hz', '400 Hz', '600 Hz', '900 Hz', '1k2', '1k9'],
 'midboost': ['220 Hz', '320 Hz', '460 Hz', '720 Hz', '1k3', '1k8', '2k3', '2k8', '3k3', '4k', '4k5', '4k8'],
 'midcut':   ['1k', '1k2', '1k6', '1k9', '2k4', '2k9', '3k5', '4k3', '5k', '6k', '7k5', '8k6'],
 'hfcut':    ['580 Hz', '780 Hz', '1k2', '1k8', '2k5', '3k9', '5k2', '7k8', '11k', '14k', '18k', '19k5'],
 'hfboost':  ['5k', '6k', '7k', '8k6', '10k', '12k', '13k', '15k', '16k', '17k', '18k', '20k'],
}
# (klic, nazev, typ, max dB, popis podle manualu)
BANDS = (
 ('lfboost', 'LF Boost', 'boost', '+17 dB', 'zdvih basů, charakteristika shelf (s. 13–14)'),
 ('lfcut', 'LF-LMF Cut', 'cut', '−22 dB', 'útlum basů až nižších středů, charakteristika shelf (s. 13–14)'),
 ('midboost', 'LMF-MHF Boost', 'boost', '+10 dB', 'zdvih středů, peak s pevným Q (s. 14)'),
 ('midcut', 'MF-MHF Cut', 'cut', '−11,5 dB', 'útlum středů, peak s pevným Q (s. 14)'),
 ('hfcut', 'MHF-HF Cut', 'cut', '−14,5 dB', 'široký útlum výšek podobný shelvingu, 580 Hz – 19,5 kHz (s. 15)'),
 ('hfboost', 'HF Boost', 'boost', '+12,5 dB', 'zdvih výšek, peak s proměnným Q (s. 15)'),
)
UN = ' Potisk a stupňování na panelu z manuálu nečitelné (obrázek) – ukládá se poloha.'
FN = ' Pořadí kmitočtů z tabulky s. 12–13 (textová vrstva), úhly poloh na panelu neověřeny.'


def passeq():
    W, H = 2400, 884
    col, ink = (22, 40, 82), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 14), (90, 90, 100))
    text_c(d, (W // 2, 60), 'SPL  PASSEQ', font(36), ink)
    text_c(d, (W // 2, 100), 'Model 2595', font(20), ink)
    c = []
    for ch, y0, grp, cz in (('l', 230, 'Left', 'levý'), ('r', 620, 'Right', 'pravý')):
        text_c(d, (120, y0 - 120), grp.upper(), font(20), ink)
        # levá polovina = cut, pravá = boost (manuál s. 11: „elements left of the central output control perform level cuts“)
        cuts = [b for b in BANDS if b[2] == 'cut']; boosts = [b for b in BANDS if b[2] == 'boost']
        for side, lst, xs in (('cut', cuts, 200), ('boost', boosts, 1460)):
            for j, (k, nm, kind, mx, desc) in enumerate(lst):
                x = xs + j * 260
                rotary_labels(d, x, y0 - 30, 45, F[k][::11], ink, size=14)
                text_c(d, (x, y0 + 40), nm.upper(), font(15), ink)
                c.append(dict(rotary(f'{ch}_{k}_freq', f'{nm} Freq', x, y0 - 30, 45, F[k],
                                     f'{nm} – volič kmitočtu, 12 poloh ({cz} kanál): {desc}.' + FN, colour='#1a1a1a', verified=False), group=grp))
                knob_ticks(d, x, y0 + 110, 40, 11, ink)
                c.append(dict(knob(f'{ch}_{k}_gain', f'{nm} {"Boost" if kind == "boost" else "Cut"}', x, y0 + 110, 40,
                                   f'{nm} – {"zdvih" if kind == "boost" else "útlum"} zvoleného pásma, max. {mx} ({cz} kanál; manuál s. 14–15).' + UN,
                                   colour='#1a1a1a', minLabel='0', maxLabel=mx.replace(' dB', ''), verified=False), group=grp))
        qx = 1460 + 3 * 260
        knob_ticks(d, qx, y0 + 110, 34, 11, ink)
        text_c(d, (qx, y0 + 165), 'HF Q', font(15), ink)
        c.append(dict(knob(f'{ch}_hfq', 'HF Boost Q', qx, y0 + 110, 34,
                           f'Q pásma HF Boost, proměnné Q = 0,1 … 1,0; Q = 1,0 = ovladač zcela doprava (s. 8, 15; {cz} kanál).'
                           ' Že jde o samostatný knob, manuál výslovně neříká.' + UN, colour='#1a1a1a', minLabel='0.1', maxLabel='1.0', verified=False), group=grp))
        push(d, W // 2, y0 + 110, 'ON', ink)
        bd = button(f'{ch}_on', f'{grp} On', W // 2, y0 + 110,
                    f'Podsvícený spínač uprostřed čela: zapne nebo přemostí (bypass) {cz} kanál (s. 11). Rozmístění neověřeno.', colour='#ffd23a', group=grp)
        bd['verified'] = False
        c.append(bd)
    knob_ticks(d, W // 2, 485, 50, 41, ink, L=6)
    text_c(d, (W // 2, 555), 'OUTPUT', font(18), ink)
    c.append(dict(knob('output', 'Output', W // 2, 485, 50,
                       'Central Output control – regulátor výstupní úrovně; ALPS „Big Blue“ se 41 kroky „over both channels“ (s. 11, 15). '
                       'Vyrovná zvýšení úrovně po zdvizích. Zda je jeden pro oba kanály, manuál výslovně neříká.' + UN,
                       colour='#2050c0', verified=False), group='Master'))
    save(img, 'passeq_rack.jpg')
    return dict(id='spl.passeq', name='SPL Passeq (Model 2595)', manufacturer='SPL', formFactor='19" rack 4U',
                kind='eq', category='mastering', w=W, h=H, image='passeq_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu SPL Passeq Version 1.0, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Tištěné popisky čelního panelu a nákres (s. 14–15) jsou v PDF jen obrázek – názvy pásem podle textu, rozmístění orientační.',
                               'Tabulka kmitočtů s. 12–13 má v zahlaví „MHF-HF Boost“, text s. 15 ale řadí 580 Hz – 19,5 kHz k MHF-HF Cut – bráno podle textu.',
                               'Údaj „+12,5 dB“ je na s. 15 u MHF-HF Cut i u HF Boost; v profilu přiřazen HF Boost („full 12.5dB setting“).',
                               'Rozsah Q HF Boost: s. 8 „Q=1 to 0.1“, s. 15 „Q=0.1 to Q=1.0“ – směr stupnice neověřen.',
                               'Output: „central output control“, 41 kroků „over both channels“ – zda jeden knob pro oba kanály, nebo dva soustředné / dva samostatné, neověřeno.',
                               'Zda jsou knoby Boost/Cut stupňové, manuál neuvádí (jen „var. resistor“).',
                               'Napájení (zadní spínač), GND Lift (zadní) a modrá LED se neukládají.'],
                controls=c)


HELP_C = {}
for ch, cz in (('l', 'levý'), ('r', 'pravý')):
    for k, nm, kind, mx, desc in BANDS:
        HELP_C[f'{ch}_{k}_freq'] = f'{nm} – kmitočet ({cz} kanál): 12 poloh {F[k][0]} … {F[k][-1]}; {desc}.'
        HELP_C[f'{ch}_{k}_gain'] = (f'{nm} – {"zdvih" if kind == "boost" else "útlum"} zvoleného pásma ({cz} kanál), max. {mx}. '
                                   + ('Tip: pasivní filtry – zdvih zvýší úroveň, srovnej ji knobem Output.' if kind == 'boost' else 'Tip: útlum a zdvih různých pásem jde kombinovat.'))
    HELP_C[f'{ch}_hfq'] = f'HF Boost Q ({cz} kanál): šířka pásma HF Boost, Q 0,1 … 1,0. Zcela doprava = Q 1,0. Q se mění spolu se zdvihem.'
    HELP_C[f'{ch}_on'] = f'Zapnutí {cz}ého kanálu: podsvícený spínač; vypnuto = bypass, EQ se neuplatní.'.replace('ýého', 'ého')
HELP_C['output'] = 'Output: výstupní úroveň (ALPS „Big Blue“, 41 kroků). Tip: když zdvihy zvýší hlasitost, tady ji stáhneš zpět.'
HELP = {'spl.passeq': {'source': 'manuál SPL Passeq Model 2595, Version 1.0 – 7/2006, EN s. 6–15 (kopie www.musicalstore2005.com/strumenti_accessori/spl-passeq.pdf)',
                       'controls': HELP_C}}

DB = {'id': 'spl.passeq', 'manufacturer': 'SPL', 'model': 'Passeq (Model 2595)', 'kind': 'eq', 'format': '19" 4U',
      'status': 'profil hotový – běh 30. 12. 04:16 (spl.passeq, jen ruční zadání, rozmístění neověřené)',
      'manual': 'SPL Passeq Model 2595 manual Version 1.0 – 7/2006, kopie www.musicalstore2005.com/strumenti_accessori/spl-passeq.pdf',
      'note': '2 kanály × 6 pásem (3 cut, 3 boost) po 12 kmitočtech, HF Q, On; Output (41 kroků) – zda společný, neověřeno; popisky panelu jen v obrázku'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [passeq()]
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
        print(p['id'], len(p['controls']), 'bez napovedy:', miss, 'navic:', [k for k in h if k not in {x['id'] for x in p['controls']}])
