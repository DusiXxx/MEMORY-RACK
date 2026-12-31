# Vlastni kresba panelu + profil (beh 31. 12. 2026, 02:16 UTC = 03:16 Praha): Tube-Tech ME 1B Midrange Equalizer
# (1kanalovy pasivni stredovy EQ ve stylu Pultec MEQ-5, elektronkovy zesilovac).
# Hodnoty VYHRADNE podle: (1) manualu "TUBE-TECH ME 1B mid equalizer" (LYDKRAFT ApS, kod 040319), s. 1-2,
# kopie manualsdir.com/manuals/742810/tube-tech-me-1b-midrange-equalizer.html; (2) oficialni stranky
# www.tube-tech.com/me-1b-midrange-equalizer/ (Features and Technical Specifications).
# Vysku v U, rozmery, sitovy vypinac a presne rozmisteni zdroje neuvadi (jen ze prepinac kmitoctu je vlevo od knobu)
# -> kresba orientacni (2U jen pro vykresleni), formFactor bez U, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742810/tube-tech-me-1b-midrange-equalizer.html'
URL_W = 'www.tube-tech.com/me-1b-midrange-equalizer/'
SRC = ('TUBE-TECH ME 1B mid equalizer – manuál (LYDKRAFT ApS, kód 040319), s. 1–2 (CONTROLS), kopie ' + URL_M +
       '; oficiální stránka ' + URL_W + ' (Features and Technical Specifications) (obojí čteno 31. 12. 2026)')

LF = ['0.2 kHz', '0.3 kHz', '0.5 kHz', '0.7 kHz', '1 kHz']
MF = ['0.2 kHz', '0.3 kHz', '0.5 kHz', '0.7 kHz', '1 kHz', '1.5 kHz', '2 kHz', '3 kHz', '4 kHz', '5 kHz', '7 kHz']
HF = ['1.5 kHz', '2 kHz', '3 kHz', '4 kHz', '5 kHz']


def me1b():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (260, 60), 'TUBE-TECH', font(30), ink)
    text_c(d, (260, 100), 'ME 1B  MID EQUALIZER', font(18), ink)
    c = []
    def kn(cid, name, grp, x, y, r, note, lo, hi):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 26), name.upper(), font(15), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=lo, maxLabel=hi, colour='#1a1a1a', verified=True), group=grp))
    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 40), name.upper(), font(15), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=True), group=grp))
    g = 'Low Frequency'
    sw('lf_freq', 'Low Frequency', g, 560, 240, 40, LF, 'Low Frequency: kmitočet maximálního zdvihu – 0.2, 0.3, 0.5, 0.7, 1 kHz (manuál s. 2); přepínač je vlevo od Peak.')
    kn('lf_peak', 'Peak', g, 760, 240, 50, 'LF Peak: zvonový zdvih, plynule 0 až +10 dB (s. 2; tube-tech.com).', '0', '+10 dB')
    g = 'Mid Frequency'
    sw('mf_freq', 'Mid Frequency', g, 1040, 240, 40, MF, 'Mid Frequency: kmitočet poklesu – 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 3, 4, 5, 7 kHz (s. 2); vlevo od Dip.')
    kn('mf_dip', 'Dip', g, 1240, 240, 50, 'MF Dip: zvonový pokles, plynule 0 až −10 dB (s. 2; tube-tech.com).', '0', '−10 dB')
    g = 'High Frequency'
    sw('hf_freq', 'High Frequency', g, 1520, 240, 40, HF, 'High Frequency: kmitočet maximálního zdvihu – 1.5, 2, 3, 4, 5 kHz (s. 2); vlevo od Peak.')
    kn('hf_peak', 'Peak', g, 1720, 240, 50, 'HF Peak: zvonový zdvih, plynule 0 až +8 dB (s. 2; tube-tech.com).', '0', '+8 dB')
    push(d, 2010, 240, '', ink, w=40, h=70); text_c(d, (2010, 310), 'IN / OUT', font(15), ink)
    c.append(button('in_out', 'In / Out', 2010, 240,
                    'In/Out: zařadí/vyřadí filtr bez lupnutí a změny úrovně; zesilovač zůstává v cestě (s. 1, 2).',
                    colour='#d8d8d8', group='Switches', w=40, h=70))
    save(img, 'me1b.jpg')
    return dict(id='tubetech.me1b', name='Tube-Tech ME 1B', manufacturer='Tube-Tech (Lydkraft)', formFactor='19"', kind='eq', category='mixing',
                w=W, h=H, image='me1b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu ME 1B a tube-tech.com, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výšku v U ani rozměry manuál ani stránka výrobce v textu neuvádí; kresba 2U jen orientačně.',
                               'Rozmístění: manuál uvádí jen pořadí sekcí LOW / MID / HIGH / IN-OUT a že přepínač kmitočtu je vlevo od knobu; síťový vypínač a kontrolka nepopsány → neukládají se.',
                               'Šířku pásma nelze nastavit (stránka výrobce: pevně širší než u MEQ5). Stupnice knobů neověřeny – ukládá se poloha; manuál je kopie třetí strany (manualsdir.com), na s. 1 překlep „ME 1A“.'],
                controls=c)


HELP_C = {
    'lf_freq': 'Low Frequency: kmitočet, kde Peak spodního pásma zdvihá nejvíc – 0.2, 0.3, 0.5, 0.7 nebo 1 kHz.',
    'lf_peak': 'LF Peak: zvonový zdvih spodního středu, plynule 0 až +10 dB na kmitočtu Low Frequency. Šířka pásma je pevná.',
    'mf_freq': 'Mid Frequency: kmitočet poklesu Dip – 11 poloh 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 3, 4, 5 a 7 kHz.',
    'mf_dip': 'MF Dip: zvonový pokles středů, plynule 0 až −10 dB na kmitočtu Mid Frequency. Hodí se na ubrání „krabicového“ nebo nosového pásma.',
    'hf_freq': 'High Frequency: kmitočet, kde Peak horního pásma zdvihá nejvíc – 1.5, 2, 3, 4 nebo 5 kHz.',
    'hf_peak': 'HF Peak: zvonový zdvih horního středu, plynule 0 až +8 dB na kmitočtu High Frequency.',
    'in_out': 'In/Out: vyřadí nebo zařadí filtr bez lupnutí a změny hlasitosti. Elektronkový zesilovač zůstává v cestě i při Out – hodí se na férové A/B.',
}
HELP = {'tubetech.me1b': {'source': 'Manuál TUBE-TECH ME 1B (LYDKRAFT, 040319), s. 1–2 (' + URL_M + '); ' + URL_W,
                          'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.me1b', 'manufacturer': 'Tube-Tech', 'model': 'ME 1B', 'kind': 'eq', 'format': '19"',
          'status': 'profil tubetech.me1b hotový – běh 31. 12. 03:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál ME 1B (LYDKRAFT, 040319), kopie ' + URL_M + '; ' + URL_W,
          'note': '7 ovladačů (LF Freq/Peak, MF Freq/Dip, HF Freq/Peak, In/Out); výška v U a síťový vypínač v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [me1b()]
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
