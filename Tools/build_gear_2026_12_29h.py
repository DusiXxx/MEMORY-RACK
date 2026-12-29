# Vlastni kresba panelu + profil (beh 29. 12. 2026, 13:16 UTC): AMS Neve 1073N (modul 45 x 222 mm, predzesilovac + EQ)
# Hodnoty VYHRADNE podle 1073N Channel Amplifier User Manual, part no. 527-404, Issue 1.4 (© 2016 AMS Neve).
# Co manual nerika (rozmisteni, typ ovladacu, poradi poloh, polohy OFF, soustredne knoby), se NEvymysli:
# verified=False + openQuestions; fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29h.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push
from build_batch_1084_550b import vmodule

SRC = ('AMS Neve 1073N Channel Amplifier User Manual, part no. 527-404, Issue 1.4 (© 2016), s. 5 (výstupní úroveň), s. 7–8 (vstupy, zisk), '
       's. 9 (rozměry), s. 12 (ovladače modulu a specifikace); ams-neve.com/wp-content/uploads/2021/08/1073n_user_manual_issue_1_4.pdf (čteno 29. 12. 2026)')

LINE = ['LINE %+d' % g for g in range(-10, 21, 5)]      # +20 ... -10 dB po 5 dB = 7 poloh (s. 12)
MIC = ['MIC +%d' % g for g in range(20, 81, 5)]          # +20 ... +80 dB po 5 dB = 13 poloh (s. 12)
GAIN = LINE + MIC                                        # poradi na panelu neovereno, OFF manual neuvadi


def n1073():
    W, H = 450, 2300
    ink = (240, 240, 240)
    img, d = vmodule(W, H, (96, 110, 128), ink, '1073N', 'AMS NEVE')
    c = []
    un = ' Pořadí poloh na panelu a případnou polohu OFF manuál neuvádí – ověřit na kusu.'
    knob_ticks(d, W / 2, 290, 85, 20, ink, a0=-160, a1=160)
    text_c(d, (W / 2, 410), 'MIC / LINE GAIN', font(26), ink)
    c.append(rotary('gain', 'MIC / LINE GAIN', W / 2, 290, 85, GAIN,
                    'Volič zisku po 5 dB: MIC +20 až +80 dB (13 poloh), LINE −10 až +20 dB (7 poloh) (manuál s. 12). '
                    'Mic / line se volí konektorem (XLR = mic, jack = line), DI používá mic stranu voliče (s. 7).' + un,
                    colour='#b3261e', a0=-160, a1=160, verified=False))
    knob_ticks(d, W / 2, 600, 52, 11, ink)
    text_c(d, (W / 2, 692), 'HF 12 kHz', font(26), ink)
    c.append(knob('hf_gain', 'HF 12 kHz', W / 2, 600, 52, 'Výškový šelf s pevným kmitočtem 12 kHz, plynule ±16 dB (manuál s. 12). Potisk stupnice manuál neuvádí – ukládá se poloha.',
                  colour='#2a5ea8', style='small', minLabel='-16', maxLabel='+16', verified=False))
    for cid, name, y, opts, note in (
            ('mid_freq', 'MF kHz', 860, ['0.36 kHz', '0.7 kHz', '1.6 kHz', '3.2 kHz', '4.8 kHz', '7.2 kHz'],
             'Kmitočet středů (peak, pevné Q): 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz (manuál s. 12).'),
            ('lf_freq', 'LF Hz', 1330, ['35 Hz', '60 Hz', '110 Hz', '220 Hz'],
             'Kmitočet basového šelfu: 35 / 60 / 110 / 220 Hz (manuál s. 12).')):
        rotary_labels(d, W / 2, y, 50, [o.split(' ')[0] for o in opts], ink, size=20)
        text_c(d, (W / 2, y + 108), name, font(26), ink)
        c.append(rotary(cid, name, W / 2, y, 50, opts, note + un, colour='#b3261e', verified=False))
    for cid, name, y, rng, note in (
            ('mid_gain', 'MF dB', 1090, 18, 'Středy – peak s pevným Q, plynule ±18 dB (manuál s. 12).'),
            ('lf_gain', 'LF dB', 1560, 16, 'Basy – šelf, plynule ±16 dB (manuál s. 12).')):
        knob_ticks(d, W / 2, y, 52, 11, ink)
        text_c(d, (W / 2, y + 92), name, font(26), ink)
        c.append(knob(cid, name, W / 2, y, 52, note + ' Zda je soustředně s voličem kmitočtu, manuál neříká. Ukládá se poloha.',
                      colour='#2a5ea8', style='small', minLabel='-%d' % rng, maxLabel='+%d' % rng, verified=False))
    opts = ['50 Hz', '80 Hz', '160 Hz', '300 Hz']
    rotary_labels(d, W / 2, 1790, 44, [o.split(' ')[0] for o in opts], ink, size=18)
    text_c(d, (W / 2, 1880), 'HPF Hz', font(24), ink)
    c.append(rotary('hpf', 'HPF Hz', W / 2, 1790, 44, opts, 'Horní propust 18 dB/okt: 50 / 80 / 160 / 300 Hz (manuál s. 12).' + un,
                    colour='#202020', verified=False))
    for cid, name, x, note in (('eql', 'EQL', 140, 'EQL: zapíná / vypíná ekvalizér (manuál s. 12: „Switches the equaliser in or out of circuit“).'),
                               ('phase', 'Ø', 310, 'Phase: otočení fáze o 180° na symetrickém výstupu (manuál s. 12).')):
        push(d, x, 1965, name, ink)
        b = button(cid, name, x, 1965, note + ' Rozmístění neověřeno.', colour='#ff3b2a'); b['verified'] = False
        c.append(b)
    knob_ticks(d, W / 2, 2075, 36, 11, ink, w=2, L=7)
    text_c(d, (W / 2, 2130), "OUTPUT", font(22), ink)
    c.append(knob('output', 'OUTPUT LEVEL', W / 2, 2075, 36,
                  'Výstupní úroveň (post-EQ, před výstupem): úplně doprava = jednotkový zisk, uprostřed −20 dB (manuál s. 5). Minimum manuál neuvádí; umístění na modulu neověřeno.',
                  colour='#202020', minLabel='', maxLabel='0', verified=False))
    save(img, 'amsneve_1073n.jpg')
    return dict(id='amsneve.1073n', name='AMS Neve 1073N', manufacturer='AMS Neve', formFactor='modul 45 × 222 mm (do racku 3U / 5U)', kind='preamp',
                category='mixing', w=W, h=H, image='amsneve_1073n.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle 1073N User Manual Issue 1.4, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Manuál Issue 1.4 nepopisuje rozmístění ovladačů, typ ovladačů ani soustředné knoby (recall sheet s. 13–14 je jen obrázek) – pošli fotku zepředu.',
                               'Volič zisku: manuál uvádí MIC +20…+80 dB a LINE −10…+20 dB po 5 dB, ale ne pořadí poloh na panelu ani polohu OFF – v profilu LINE −10 → MIC +80 (neověřeno).',
                               'MF, LF a HPF: manuál uvádí jen kmitočty, polohu OFF neuvádí – v profilu OFF chybí.',
                               'OUTPUT LEVEL: manuál uvádí jen jednotkový zisk úplně vpravo a −20 dB uprostřed, minimum ne; zda je knob na modulu, neuvádí výslovně.',
                               'Zadní přepínače (MIC I/P Z Hi/Lo, DI PAD, EARTH LIFT, 5k1 TERMINATION, EXT LVL CTRL, PHANTOM) a fantom na racku se zatím neukládají.'],
                controls=c)


HELP = {
 'amsneve.1073n': {'source': 'AMS Neve 1073N User Manual Issue 1.4, s. 5, 7, 12 (ams-neve.com/wp-content/uploads/2021/08/1073n_user_manual_issue_1_4.pdf)', 'controls': {
    'gain': 'MIC / LINE GAIN: zisk po 5 dB – mikrofon +20 až +80 dB, linka −10 až +20 dB. Mic nebo line se volí konektorem (XLR = mikrofon, jack = linka); DI vstup používá mikrofonní stranu voliče.',
    'hf_gain': 'HF: výškový šelf na pevných 12 kHz, plynule ±16 dB.',
    'mid_freq': 'MF kHz: kmitočet středů 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz (peak s pevným Q).',
    'mid_gain': 'MF dB: zdvih / útlum středů na zvoleném kmitočtu, plynule ±18 dB.',
    'lf_freq': 'LF Hz: kmitočet basového šelfu 35 / 60 / 110 / 220 Hz.',
    'lf_gain': 'LF dB: zdvih / útlum basů (šelf), plynule ±16 dB.',
    'hpf': 'HPF: horní propust 18 dB/okt na 50 / 80 / 160 / 300 Hz – ořízne hučení a dunění pod zvoleným kmitočtem.',
    'eql': 'EQL: zapne / vypne ekvalizér v cestě signálu. Hodí se na rychlé porovnání s EQ a bez EQ.',
    'phase': 'Ø: otočí fázi o 180° na symetrickém výstupu. Hodí se při více mikrofonech na jednom zdroji.',
    'output': 'OUTPUT LEVEL: výstupní úroveň za EQ. Úplně doprava = jednotkový zisk (0 dB), uprostřed asi −20 dB. Tip: zisk nastav voličem GAIN a hlasitost doladíš tady.',
 }},
}

DB = {'id': 'amsneve.1073n', 'manufacturer': 'AMS Neve', 'model': '1073N', 'kind': 'preamp/eq', 'format': 'modul 45 × 222 mm (rack 3U / 5U nebo samostatně)',
      'status': 'profil hotový – běh 29. 12. 13:16 (jen ruční zadání, rozmístění neověřené)',
      'manual': 'ams-neve.com/wp-content/uploads/2021/08/1073n_user_manual_issue_1_4.pdf (Issue 1.4, © 2016)',
      'note': 'pořadí poloh voliče zisku, polohy OFF a umístění OUTPUT LEVEL neověřeny'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [n1073()]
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
