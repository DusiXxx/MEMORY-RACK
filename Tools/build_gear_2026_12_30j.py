# Vlastni kresba panelu + profil (beh 30. 12. 2026, 19:16 Praha): Warm Audio WA73 (1kanalovy predzesilovac ve stylu 1073, BEZ EQ)
# Hodnoty VYHRADNE podle textu manualu "WA73, Single Channel British Microphone Preamplifier" (© 2018 Warm Audio LLC, revize neuvedena),
# polozky 1-11 celniho panelu (s. 3-4) a Specifications; kopie manuals.online/warm-audio/amplifier/wa73/user-manual/1nduj
# (castecne i manualmachine.com/warmaudio/wa73/18990639-user-manual). Nemecka cast teto kopie popisuje jiny pristroj (Tone Beast TB12)
# -> z ni nic nebrano. Vysku v U, dB na kroky zisku a rozsah Output text neuvadi -> verified=False + openQuestions.
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30j.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary, rotary_labels

URL = 'manuals.online/warm-audio/amplifier/wa73/user-manual/1nduj'
SRC = ('Warm Audio „WA73, Single Channel British Microphone Preamplifier“, uživatelský manuál (© 2018 Warm Audio LLC, revize neuvedena), '
       'položky 1–11 čelního panelu (s. 3–4) a Specifications; kopie ' + URL + ' (čteno 30. 12. 2026; německá část kopie patří k jinému přístroji – Tone Beast TB12 – nepoužita)')

UN = ' Potisk stupnice a rozsah v dB text manuálu neuvádí – ukládá se poloha.'
HPF = ['50 Hz', '80 Hz', '160 Hz', '300 Hz']

SW = (('p48', '+48V', '+48V: fantomové napájení přes mikrofonní XLR; svítí přilehlá LED (položka 1, s. 3).', '+48V'),
      ('polarity', 'Polarity', 'Polarity: obrátí polaritu signálu, proti fázovému rušení mezi mikrofony (položka 2, s. 3).', 'Polarity'),
      ('tone', 'Tone', 'Tone: přepne vstupní transformátor z převodu 1:2 na 1:4; zapnuto = vstupní impedance 300 Ω, vypnuto 1200 Ω (položka 3, s. 3).', 'Tone'),
      ('line', 'Line', 'Line Input: zapne zadní linkový vstup TRS a odpojí mikrofonní XLR (položka 4, s. 3).', 'Line'),
      ('insert', 'Insert', 'Insert: zařadí insertovou smyčku do cesty signálu (položka 5, s. 4).', 'Insert'),
      ('inst', 'Instrument', 'Instrument: zapne přední nástrojový vstup TRS a odpojí mikrofonní XLR (položka 6, s. 4).', 'Inst'))


def wa73():
    W, H = 1600, 221
    col, ink = (32, 32, 34), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (150, 80), 'WARM AUDIO', font(20), ink)
    text_c(d, (150, 120), 'WA73', font(30), ink)
    c = []
    y0 = 110
    for j, (k, nm, note, lab) in enumerate(SW):
        bx = 300 + j * 80
        push(d, bx, y0, lab.upper(), ink, w=50, h=36)
        bd = button(k, nm, bx, y0, note + ' Typ spínače a rozmístění neověřeno.', colour='#ff3b2a', group='Preamp', w=50, h=36)
        bd['verified'] = False
        c.append(bd)
    gx = 870
    knob_ticks(d, gx, y0, 60, 22, ink)
    text_c(d, (gx, y0 + 85), 'INPUT', font(16), ink)
    c.append(dict(knob('gain', 'Input (Gain)', gx, y0, 60,
                       'Červený knob Input: 22polohový přepínač zisku pro linkové, mikrofonní i Hi-Z zdroje (položka 8, s. 4); celkem 80 dB zisku, '
                       'odporově odstupňovaný (Specifications). Hodnoty v dB pro jednotlivé polohy text neuvádí – ukládá se poloha.', colour='#c0281e', verified=False),
                  group='Preamp'))
    x = 1110
    rotary_labels(d, x, y0, 42, [o.replace(' Hz', '') for o in HPF], ink, size=14)
    text_c(d, (x, y0 + 80), 'HI PASS', font(15), ink)
    c.append(dict(rotary('hpf', 'HI Pass', x, y0, 42, HPF,
                         'HI Pass: cívková horní propust 18 dB/okt, přepínatelná 50, 80, 160, 300 Hz (položka 9, s. 4). Úhly poloh a případná poloha vypnuto neověřeny.',
                         colour='#1a1a1a', verified=False), group='Preamp'))
    ox = 1350
    knob_ticks(d, ox, y0, 45, 11, ink)
    text_c(d, (ox, y0 + 70), 'OUTPUT', font(16), ink)
    c.append(dict(knob('output', 'Output', ox, y0, 45,
                       'Output: úroveň signálu vystupujícího z WA73, aby nepřebudil další přístroj; dovolí víc „rozjet“ předzesilovač (položka 10, s. 4).' + UN,
                       colour='#1a1a1a', verified=False), group='Preamp'))
    save(img, 'wa73_rack.jpg')
    return dict(id='warmaudio.wa73', name='Warm Audio WA73', manufacturer='Warm Audio', formFactor='19" rack (výšku manuál neuvádí)',
                kind='preamp', category='mixing', w=W, h=H, image='wa73_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Warm Audio WA73, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výšku v U manuál neuvádí (jen „19” rackable“) – kresba má 1U, neověřeno.',
                               'Hodnoty zisku v dB pro 22 poloh voliče Input text neuvádí (jen „80dB of gain“) – ukládá se poloha.',
                               'Zda má volič HI Pass polohu vypnuto, text neuvádí – v profilu jen 4 vyjmenované kmitočty.',
                               'Rozsah Output v dB text neuvádí.',
                               'Popisky na obrázku čelního panelu (položky 1–11) jsou jen v obrázku, nečteno – pořadí ovladačů orientační.',
                               'Power (s LED), přední nástrojový jack a zadní Ground Lift se neukládají. EQ tento model nemá (WA73-EQ je jiný přístroj, warmaudio.wa73eq = plán).'],
                controls=c)


HELP_C = {
    'p48': '+48V: fantomové napájení pro kondenzátorové mikrofony, svítí LED. Dynamické a páskové mikrofony ho nepotřebují.',
    'polarity': 'Polarity: obrátí polaritu signálu – hodí se při více mikrofonech na jednom zdroji (proti fázovému rušení).',
    'tone': 'Tone: vstupní transformátor 1:4 místo 1:2. Zapnuto = vstupní impedance 300 Ω (manuál doporučuje pro dynamické a páskové mikrofony), '
            'vypnuto 1200 Ω (pro kondenzátorové a dynamické).',
    'line': 'Line: použije zadní linkový vstup TRS místo mikrofonního XLR.',
    'insert': 'Insert: zařadí do cesty signálu insertovou smyčku (externí přístroj).',
    'inst': 'Instrument: použije přední nástrojový vstup (kytara, baskytara, klávesy, syntezátor, bicí automat) místo mikrofonního XLR.',
    'gain': 'Input: červený 22polohový přepínač zisku pro mikrofon, linku i nástroj; celkem až 80 dB. Tip: zisk dolaď knobem Output.',
    'hpf': 'HI Pass: horní propust 18 dB/okt – ořízne basy pod 50, 80, 160 nebo 300 Hz.',
    'output': 'Output: výstupní úroveň. Tip: s vyšším ziskem Input a staženým Output předzesilovač víc „rozjedeš“ a dostaneš víc barvy, aniž přebudíš další přístroj.',
}
HELP = {'warmaudio.wa73': {'source': 'manuál Warm Audio WA73 (© 2018), položky 1–11, s. 3–4 a Specifications (kopie ' + URL + ')', 'controls': HELP_C}}

DB = {'id': 'warmaudio.wa73', 'manufacturer': 'Warm Audio', 'model': 'WA73', 'kind': 'preamp', 'format': '19" (výška v manuálu neuvedena)',
      'status': 'profil hotový – běh 30. 12. 19:16 (warmaudio.wa73, jen ruční zadání, rozmístění neověřené)',
      'manual': 'Warm Audio WA73 manual (© 2018), kopie ' + URL,
      'note': '9 ovladačů (bez EQ); dB kroků zisku, rozsah Output a výška v U neověřeny. WA73-EQ (warmaudio.wa73eq) zůstává v plánu – manuál nenalezen.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [wa73()]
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
            if x['id'] == 'warmaudio.wa73eq':
                x['note'] = 'Běh 30. 12. 19:16: oficiální manuál WA73-EQ nenalezen (nalezené kopie jsou WA73 bez EQ → profil warmaudio.wa73).'
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
