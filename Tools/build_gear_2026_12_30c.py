# Vlastni kresba panelu + profil (beh 30. 12. 2026, 06:16 Praha): Warm Audio WA273-EQ (2kanalovy predzesilovac + EQ, styl 1073)
# Hodnoty VYHRADNE podle textu manualu Warm Audio WA273-EQ (© 2018 Warm Audio LLC, verze ani datum neuvedeny),
# Technical Specs s. 3-5 (polozky 1-16 celniho panelu) a Specifications s. 9; kopie
# www.musicalstore2005.com/strumenti_accessori/warm-audio-wa273eq.pdf. Vysku v U, dB na kroky zisku, rozsah Output ani
# soustrednost knobu EQ text neuvadi -> verified=False + openQuestions. Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

SRC = ('Warm Audio WA273-EQ – Dual Channel British Microphone Preamplifier + EQ, uživatelský manuál (© 2018 Warm Audio LLC, verze ani datum neuvedeny), '
       'Technical Specs s. 3–5 (položky 1–16 čelního panelu), s. 6 zadní panel, s. 9 Specifications; kopie '
       'www.musicalstore2005.com/strumenti_accessori/warm-audio-wa273eq.pdf (čteno 30. 12. 2026)')

UN = ' Potisk stupnice a stupňování text manuálu neuvádí – ukládá se poloha.'
HPF = ['50 Hz', '80 Hz', '160 Hz', '300 Hz']
LF = ['35 Hz', '60 Hz', '110 Hz', '220 Hz']
MF = ['360 Hz', '700 Hz', '1600 Hz', '3200 Hz', '4800 Hz', '7200 Hz']
HF = ['10 kHz', '12 kHz', '16 kHz']

SW = (('p48', '+48V', '+48V: fantomové napájení pro kondenzátorové mikrofony; svítí přilehlá LED (položka 2, s. 3).', '+48V'),
      ('polarity', 'Polarity', 'Polarity: obrátí polaritu signálu (položka 3, s. 3).', 'Polarity'),
      ('tone', 'Tone', 'Tone: přepne vstupní transformátor z převodu 1:2 na 1:4; zapnuto = vstupní impedance 300 Ω, vypnuto 1200 Ω (položka 4, s. 3).', 'Tone'),
      ('line', 'Line', 'Line Input: zapne zadní linkový vstup TRS a odpojí mikrofonní XLR (položka 5, s. 4).', 'Line'),
      ('insert', 'Insert', 'Insert: zařadí insertovou smyčku do cesty signálu (položka 6, s. 4).', 'Insert'),
      ('inst', 'Instrument', 'Instrument: zapne přední nástrojový vstup TRS a odpojí mikrofonní XLR (položka 7, s. 4).', 'Inst'))


def wa273():
    W, H = 2400, 442
    col, ink = (32, 32, 34), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (150, 60), 'WARM AUDIO', font(20), ink)
    text_c(d, (150, 95), 'WA273-EQ', font(28), ink)
    c = []
    for ch, y0 in (('c1', 130), ('c2', 330)):
        grp = 'Channel ' + ch[1]; cz = f'kanál {ch[1]}'
        text_c(d, (150, y0), grp.upper(), font(18), ink)
        for j, (k, nm, note, lab) in enumerate(SW):
            bx = 300 + j * 80
            push(d, bx, y0 - 10, lab.upper(), ink, w=50, h=36)
            bd = button(f'{ch}_{k}', nm, bx, y0 - 10, note + f' ({cz}). Typ spínače a rozmístění neověřeno.', colour='#ff3b2a', group=grp, w=50, h=36)
            bd['verified'] = False
            c.append(bd)
        gx = 815
        knob_ticks(d, gx, y0, 60, 22, ink)
        text_c(d, (gx, y0 + 85), 'INPUT', font(16), ink)
        c.append(dict(knob(f'{ch}_gain', 'Input (Gain)', gx, y0, 60,
                           f'Červený knob Input: 22polohový přepínač zisku pro linkové, mikrofonní i Hi-Z zdroje (položka 9, s. 4); celkem 80 dB zisku (s. 9; {cz}). '
                           'Hodnoty v dB pro jednotlivé polohy text neuvádí – ukládá se poloha.', colour='#c0281e', verified=False), group=grp))
        bands = (('hpf', 'HI Pass', HPF, None, 'Horní propust 18 dB/okt, přepínatelná 50, 80, 160, 300 Hz (položka 10, s. 4).'),
                 ('lf', 'Low Frequency', LF, '16', 'Basy: shelf ±16 dB, kmitočty 35, 60, 110, 220 Hz (položka 11, s. 4).'),
                 ('mf', 'Mid Frequency', MF, '18', 'Středy: peak ±18 dB s pevným Q, středy 360, 700, 1600, 3200, 4800, 7200 Hz (položka 12, s. 4).'),
                 ('hf', 'High Frequency', HF, '16', 'Výšky: shelf ±16 dB, kmitočty 10, 12, 16 kHz (položka 13, s. 4).'))
        for j, (k, nm, opts, g, desc) in enumerate(bands):
            x = 990 + j * 285
            rotary_labels(d, x, y0, 42, [o.replace(' Hz', '').replace(' kHz', 'k') for o in opts], ink, size=14)
            text_c(d, (x, y0 + 80), nm.upper(), font(15), ink)
            c.append(dict(rotary(f'{ch}_{k}_freq' if g else f'{ch}_{k}', nm + (' Freq' if g else ''), x, y0, 42, opts,
                                 desc + f' ({cz}). Úhly poloh a případná poloha vypnuto neověřeny.', colour='#1a1a1a', verified=False), group=grp))
            if g:
                gx2 = x + 130
                knob_ticks(d, gx2, y0, 30, 11, ink)
                c.append(dict(knob(f'{ch}_{k}_gain', nm + ' Gain', gx2, y0, 30,
                                   f'Zdvih/útlum pásma {nm}, ±{g} dB (položky 11–13, s. 4; {cz}). Zda je knob soustředný s voličem kmitočtu, text neuvádí.' + UN,
                                   colour='#5a5a5a', minLabel=f'-{g}', maxLabel=f'+{g}', centreLabel='0', verified=False), group=grp))
        ex = 2100
        push(d, ex, y0, 'EQ', ink, w=50, h=36)
        bd = button(f'{ch}_eq', 'EQ', ex, y0, f'EQ: zařadí ekvalizér do cesty signálu (položka 14, s. 4; {cz}). Typ spínače neověřen.', colour='#ff3b2a', group=grp, w=50, h=36)
        bd['verified'] = False
        c.append(bd)
        ox = 2250
        knob_ticks(d, ox, y0, 45, 11, ink)
        text_c(d, (ox, y0 + 70), 'OUTPUT', font(16), ink)
        c.append(dict(knob(f'{ch}_output', 'Output', ox, y0, 45,
                           f'Output: úroveň signálu vystupujícího z WA273-EQ (položka 15, s. 5; {cz}). Rozsah v dB text neuvádí.' + UN,
                           colour='#1a1a1a', verified=False), group=grp))
    save(img, 'wa273eq_rack.jpg')
    return dict(id='warmaudio.wa273eq', name='Warm Audio WA273-EQ', manufacturer='Warm Audio', formFactor='19" rack (výšku manuál neuvádí)',
                kind='preamp', category='mixing', w=W, h=H, image='wa273eq_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Warm Audio WA273-EQ, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výšku v U manuál neuvádí (jen „19” rackable“, s. 9) – kresba má 2U, neověřeno.',
                               'Hodnoty zisku v dB pro 22 poloh voliče Input text neuvádí (jen „80dB of gain“) – ukládá se poloha.',
                               'Zda mají voliče HPF / Low / Mid / High polohu vypnuto, text neuvádí – v profilu jen vyjmenované kmitočty.',
                               'Zda jsou knoby zisku pásem soustředné s voliči kmitočtu (jako u 1073), text neříká.',
                               'Položka 1 uvádí impedanci 600 / 150 Ω, položka 4 a s. 6 ale 300 / 1200 Ω – v nápovědě podle položky 4.',
                               'Rozsah Output v dB text neuvádí. Zda jsou všechny ovladače zvlášť pro každý kanál, text výslovně neříká (popisuje jeden kanál; „Dual Channel“).',
                               'Power (s LED) a zadní Ground Lift se neukládají; Pad na čele text neuvádí (linkový vstup vzadu je „padded“).'],
                controls=c)


HELP_C = {}
for ch in ('c1', 'c2'):
    n = ch[1]
    HELP_C.update({
        f'{ch}_p48': f'+48V (kanál {n}): fantomové napájení pro kondenzátorové mikrofony, svítí LED. Dynamické a páskové mikrofony ho nepotřebují.',
        f'{ch}_polarity': f'Polarity (kanál {n}): obrátí polaritu signálu – hodí se při více mikrofonech na jednom zdroji.',
        f'{ch}_tone': f'Tone (kanál {n}): vstupní transformátor 1:4 místo 1:2. Zapnuto = vstupní impedance 300 Ω, vypnuto 1200 Ω – jiná barva podle mikrofonu.',
        f'{ch}_line': f'Line (kanál {n}): použije zadní linkový vstup TRS místo mikrofonního XLR.',
        f'{ch}_insert': f'Insert (kanál {n}): zařadí do cesty signálu insertovou smyčku (externí přístroj).',
        f'{ch}_inst': f'Instrument (kanál {n}): použije přední nástrojový vstup (kytara, baskytara, klávesy) místo mikrofonního XLR.',
        f'{ch}_gain': f'Input (kanál {n}): červený 22polohový přepínač zisku pro mikrofon, linku i nástroj; celkem až 80 dB. Tip: zisk dolaď knobem Output.',
        f'{ch}_hpf': f'HI Pass (kanál {n}): horní propust 18 dB/okt – ořízne basy pod 50, 80, 160 nebo 300 Hz.',
        f'{ch}_lf_freq': f'Low Frequency (kanál {n}): kmitočet basového shelfu – 35, 60, 110 nebo 220 Hz.',
        f'{ch}_lf_gain': f'Low Gain (kanál {n}): zdvih/útlum basového shelfu ±16 dB.',
        f'{ch}_mf_freq': f'Mid Frequency (kanál {n}): střed peak pásma s pevným Q – 360, 700, 1600, 3200, 4800 nebo 7200 Hz.',
        f'{ch}_mf_gain': f'Mid Gain (kanál {n}): zdvih/útlum středů ±18 dB.',
        f'{ch}_hf_freq': f'High Frequency (kanál {n}): kmitočet výškového shelfu – 10, 12 nebo 16 kHz.',
        f'{ch}_hf_gain': f'High Gain (kanál {n}): zdvih/útlum výškového shelfu ±16 dB.',
        f'{ch}_eq': f'EQ (kanál {n}): zařadí ekvalizér do cesty; vypnuto = EQ se neuplatní (jen předzesilovač).',
        f'{ch}_output': f'Output (kanál {n}): výstupní úroveň kanálu. Tip: s vyšším ziskem Input a staženým Output dostaneš víc „barvy“ předzesilovače.',
    })
HELP = {'warmaudio.wa273eq': {'source': 'manuál Warm Audio WA273-EQ (© 2018), s. 3–5 a 9 (kopie www.musicalstore2005.com/strumenti_accessori/warm-audio-wa273eq.pdf)',
                              'controls': HELP_C}}

DB = {'id': 'warmaudio.wa273eq', 'manufacturer': 'Warm Audio', 'model': 'WA273-EQ', 'kind': 'preamp/eq', 'format': '19" (výška v manuálu neuvedena)',
      'status': 'profil hotový – běh 30. 12. 06:16 (warmaudio.wa273eq, jen ruční zadání, rozmístění neověřené)',
      'manual': 'Warm Audio WA273-EQ manual (© 2018), kopie www.musicalstore2005.com/strumenti_accessori/warm-audio-wa273eq.pdf',
      'note': '2 kanály × 16 ovladačů; dB kroků zisku, rozsah Output, výška v U a soustřednost knobů EQ neověřeny. Jednokanálový WA73-EQ = plán (warmaudio.wa73eq)'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [wa273()]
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
