# Vlastni kresba panelu + profil (beh 31. 12. 2026, 05:16 UTC = 06:16 Praha): Tube-Tech SMC 2B
# (stereo 3pasmovy opticky kompresor, elektronky; standardni verze, NE mastering SMC 2BM se stupnovanymi delici).
# Hodnoty VYHRADNE podle: (1) manualu "TUBE-TECH SMC 2B Stereo Multiband Compressor" (Lydkraft ApS),
# kopie manualsdir.com/manuals/742815/tube-tech-smc-2b-multiband-opto-compressor.html, s. 1-2, 4-5, 7 (specifikace), 8;
# (2) oficialni stranky www.tube-tech.com/smc-2b-multiband-opto-compressor/.
# Rozpor Attack/Release: manualsdir s. 1 (131113) a s. 7 = 3-200 ms / 0,06-2 s; starsi revize (030318,
# mat.our.dmu.ac.uk ... Tube_Tech_ManSMC2B-1.pdf) = 1-100 ms / 0,07-2,5 s. Bereme novejsi (s. 7), rozpor v openQuestions.
# Oficialni PDF Manual-SMC-2B-230227.pdf nacist neslo. Rozmisteni ani typ prepinace x1/x4 zdroj neuvadi
# -> kresba orientacni, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

URL_M = 'manualsdir.com/manuals/742815/tube-tech-smc-2b-multiband-opto-compressor.html'
URL_D = 'mat.our.dmu.ac.uk/wp-content/uploads/sites/8/2017/09/Tube_Tech_ManSMC2B-1.pdf'
URL_W = 'www.tube-tech.com/smc-2b-multiband-opto-compressor/'
SRC = ('TUBE-TECH SMC 2B Stereo Multiband Compressor – manuál (Lydkraft ApS), s. 1–2, 4–5, 7 (Technical specifications), 8, kopie ' + URL_M +
       ' (s. 1 revize 131113); starší revize 030318 ' + URL_D + '; oficiální stránka ' + URL_W + ' (vše čteno 31. 12. 2026)')

BANDS = [('low', 'Low'), ('mid', 'Mid'), ('high', 'High')]


def smc2b():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (230, 60), 'TUBE-TECH', font(30), ink)
    text_c(d, (230, 100), 'SMC 2B', font(20), ink)
    text_c(d, (230, 130), 'MULTIBAND COMPRESSOR', font(14), ink)
    c = []
    def kn(cid, name, grp, x, y, r, note, lo, hi, label=None):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 22), (label or name).upper(), font(12), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=lo, maxLabel=hi, colour='#1a1a1a', verified=True), group=grp))
    cols = [('threshold', 'Threshold', 'off', '−20 dBu',
             'Threshold {b}: práh pásma, plynule off až −20 dBu; práh = bod, kde zisk klesne o 1 dB (s. 1, 7).'),
            ('ratio', 'Ratio', '1.5:1', '10:1', 'Ratio {b}: poměr komprese pásma, plynule 1,5:1 až 10:1 (s. 1, 7).'),
            ('attack', 'Attack', '3 ms', '200 ms', 'Attack {b}: náběh, plynule 3–200 ms (s. 1 rev. 131113, s. 7; starší revize uvádí 1–100 ms).'),
            ('release', 'Release', '0.06 s', '2 s', 'Release {b}: uvolnění, plynule 0,06–2 s (s. 1 rev. 131113, s. 7; starší revize 0,07–2,5 s).'),
            ('gain', 'Gain', 'off', '+10 dB', 'Gain {b}: zesílení pásma po kompresi, off až +10 dB (s. 1, 7).')]
    for bi, (b, bn) in enumerate(BANDS):
        y = 110 + bi * 115
        text_c(d, (470, y), bn.upper(), font(16), ink)
        for ci, (k, nm, lo, hi, note) in enumerate(cols):
            kn(b + '_' + k, bn + ' ' + nm, bn + ' Band', 600 + ci * 170, y + 8, 30, note.format(b=bn), lo, hi, label=nm)
    g = 'Crossover'
    kn('xo_low', 'X-Over Low', g, 1720, 150, 40, 'X-Over Low: dělicí kmitočet Low/Mid, plynule 60–300 Hz při ×1, 240–1200 Hz při ×4 (s. 1, 7).', '60 Hz', '300 Hz')
    push(d, 1720, 300, '', ink, w=40, h=40); text_c(d, (1720, 345), 'X1 / X4', font(13), ink)
    c.append(button('xo_mult', 'X-Over Low ×1/×4', 1720, 300,
                    'Násobič dělicího kmitočtu Low: ×1 = 60–300 Hz, ×4 = 0,24–1,2 kHz (s. 3–4, 7); typ prvku neuveden.',
                    colour='#d8d8d8', group=g, w=40, h=40))
    kn('xo_high', 'X-Over High', g, 1900, 150, 40, 'X-Over High: dělicí kmitočet Mid/High, plynule 1,2–6 kHz (s. 1, 7; tube-tech.com).', '1.2 kHz', '6 kHz')
    g = 'Output'
    kn('output_gain', 'Output Gain', g, 2080, 150, 40, 'Output Gain: výstupní zisk, plynule off až +10 dB (s. 2, 7; tube-tech.com).', 'off', '+10 dB')
    kn('balance', 'Balance', g, 2080, 320, 34, 'Balance: vyrovnání úrovně kanál 1 × kanál 2, ±1,5 dB (s. 2; tube-tech.com).', '−1.5 dB', '+1.5 dB')
    push(d, 1900, 300, '', ink, w=40, h=70); text_c(d, (1900, 370), 'COMP IN', font(13), ink)
    c.append(button('comp_in', 'Comp In/Out', 1900, 300,
                    'COMP in/out: relé, které obchází celý přístroj (s. 1).', colour='#d8d8d8', group='Switches', w=40, h=70))
    save(img, 'smc2b.jpg')
    return dict(id='tubetech.smc2b', name='Tube-Tech SMC 2B', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', kind='compressor', category='mixing',
                w=W, h=H, image='smc2b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu SMC 2B a tube-tech.com, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Attack/Release: novější revize manuálu (s. 1 „131113“, s. 7) uvádí 3–200 ms a 0,06–2 s, starší revize 030318 1–100 ms a 0,07–2,5 s; oficiální PDF Manual-SMC-2B-230227 načíst nešlo. Uloženy hodnoty novější revize.',
                               'Rozmístění ovladačů, síťový vypínač a počet LED displejů redukce zisku manuál neuvádí (LED −7 a −10 jsou zmíněny jen v postupu kalibrace) → displej se neukládá, kresba orientační.',
                               'Typ prvku násobiče ×1/×4 a COMP in/out (tlačítko × páčka) neuveden. Profil je standardní SMC 2B (Gain off až +10 dB, plynulé děliče); mastering SMC 2BM má stupňované děliče a Gain −1 až +10 dB → nebráno.',
                               'Stránka výrobce mluví o „three independent optical stereo compressors“, manuál o postranních řetězcích společných pro L a P – sada ovladačů na pásmo je jedna pro oba kanály.'],
                controls=c)


HELP_C = {}
for b, bn in BANDS:
    HELP_C[b + '_threshold'] = f'Threshold {bn}: práh komprese {bn.lower()} pásma, plynule off až −20 dBu. Práh je bod, kde zisk klesne o 1 dB. Platí pro oba kanály.'
    HELP_C[b + '_ratio'] = f'Ratio {bn}: poměr komprese {bn.lower()} pásma, plynule 1,5:1 až 10:1.'
    HELP_C[b + '_attack'] = f'Attack {bn}: jak rychle {bn.lower()} pásmo začne stlačovat, plynule 3–200 ms (starší revize manuálu uvádí 1–100 ms).'
    HELP_C[b + '_release'] = f'Release {bn}: jak rychle se {bn.lower()} pásmo uvolní, plynule 0,06–2 s (starší revize 0,07–2,5 s).'
    HELP_C[b + '_gain'] = f'Gain {bn}: dorovnání hlasitosti {bn.lower()} pásma po kompresi, off až +10 dB. Pásma se pak sčítají – Gain je zároveň hrubý „EQ“ mezi pásmy.'
HELP_C.update({
    'xo_low': 'X-Over Low: kde se dělí spodní a střední pásmo – plynule 60–300 Hz, s násobičem ×4 240–1200 Hz.',
    'xo_mult': 'Násobič ×1/×4 pro X-Over Low: ×1 = 60–300 Hz, ×4 = 0,24–1,2 kHz.',
    'xo_high': 'X-Over High: kde se dělí střední a horní pásmo – plynule 1,2–6 kHz.',
    'output_gain': 'Output Gain: celkový výstupní zisk, plynule off až +10 dB.',
    'balance': 'Balance: jemné vyrovnání úrovně kanálu 1 proti kanálu 2 v rozsahu ±1,5 dB.',
    'comp_in': 'COMP in/out: relé, které celý přístroj obejde (bypass) – rychlé A/B porovnání.',
})
HELP = {'tubetech.smc2b': {'source': 'Manuál TUBE-TECH SMC 2B (Lydkraft), s. 1–2, 7 (' + URL_M + '); ' + URL_W,
                           'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.smc2b', 'manufacturer': 'Tube-Tech', 'model': 'SMC 2B', 'kind': 'compressor', 'format': '19" 2U',
          'status': 'profil tubetech.smc2b hotový – běh 31. 12. 06:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál SMC 2B (Lydkraft), kopie ' + URL_M + '; ' + URL_W + '; oficiální PDF Manual-SMC-2B-230227 nenačteno',
          'note': '21 ovladačů (3 pásma × Threshold/Ratio/Attack/Release/Gain, X-Over Low + ×1/×4, X-Over High, Output Gain, Balance, Comp In); rozpor Attack/Release mezi revizemi v openQuestions; SMC 2BM nebráno.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [smc2b()]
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
        db['devices'] = [x for x in db['devices'] if x['id'] != DB_NEW['id']] + [DB_NEW]
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
