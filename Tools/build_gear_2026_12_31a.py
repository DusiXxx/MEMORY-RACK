# Vlastni kresba panelu + profil (beh 31. 12. 2026, 01:16 UTC = 02:16 Praha): Tube-Tech PE 1C Program Equalizer
# (1kanalovy pasivni EQ ve stylu Pultec, elektronkovy zesilovac).
# Hodnoty VYHRADNE podle: (1) manualu "TUBE-TECH PE 1C program equalizer" (LYDKRAFT ApS, kod 030507), s. 1-3,
# kopie manualsdir.com/manuals/742809/tube-tech-pe-1c-program-equalizer.html; (2) oficialni stranky
# www.tube-tech.com/pe-1c-program-equalizer/ ("Features and Technical Specifications").
# Vysku v U, rozmery, sitovy vypinac a poradi na panelu zadny zdroj neuvadi -> kresba orientacni (2U jen pro vykresleni),
# formFactor bez U, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31a.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742809/tube-tech-pe-1c-program-equalizer.html'
URL_W = 'www.tube-tech.com/pe-1c-program-equalizer/'
SRC = ('TUBE-TECH PE 1C program equalizer – manuál (LYDKRAFT ApS, kód 030507), s. 1–3, kopie ' + URL_M +
       '; oficiální stránka ' + URL_W + ' (Features and Technical Specifications) (obojí čteno 31. 12. 2026)')

LF = ['20 Hz', '30 Hz', '60 Hz', '100 Hz']
HF = ['1 kHz', '1.5 kHz', '2 kHz', '3 kHz', '4 kHz', '5 kHz', '8 kHz', '10 kHz', '12 kHz', '16 kHz']
AS = ['5 kHz', '10 kHz', '20 kHz']


def pe1c():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (260, 60), 'TUBE-TECH', font(30), ink)
    text_c(d, (260, 100), 'PE 1C  PROGRAM EQUALIZER', font(18), ink)
    c = []
    def kn(cid, name, grp, x, y, r, note, lo, hi):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 26), name.upper(), font(15), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=lo, maxLabel=hi, colour='#1a1a1a', verified=True), group=grp))
    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y + r + 26), name.upper(), font(15), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=True), group=grp))
    g = 'Low Frequency'
    kn('lf_boost', 'Boost', g, 620, 150, 48, 'LF Boost: shelving zdvih basů, plynule 0 až +14 dB (manuál s. 2; tube-tech.com).', '0', '+14 dB')
    kn('lf_atten', 'Atten', g, 820, 150, 48, 'LF Atten: shelving útlum basů, plynule 0 až −18 dB (manuál s. 2).', '0', '−18 dB')
    sw('lf_freq', 'Low Frequency', g, 720, 320, 36, LF, 'Low Frequency: kmitočet maximálního zdvihu a útlumu – 20, 30, 60, 100 Hz (s. 2); přepínač je pod Boost/Atten.')
    g = 'High Frequency Boost'
    kn('hf_boost', 'Boost', g, 1120, 150, 48, 'HF Boost: zvonový zdvih, plynule; 0 až +18 dB při SHARP, 0 až +10 dB při BROAD (s. 3).', '0', 'max')
    kn('bandwidth', 'Bandwidth', g, 1320, 150, 40, 'Bandwidth: šířka zvonu HF Boost, plynule SHARP až BROAD (s. 2).', 'SHARP', 'BROAD')
    sw('hf_freq', 'High Frequency', g, 1220, 320, 36, HF, 'High Frequency: kmitočet HF Boost – 1, 1.5, 2, 3, 4, 5, 8, 10, 12, 16 kHz (s. 3).')
    g = 'High Frequency Atten'
    kn('hf_atten', 'Atten', g, 1650, 150, 48, 'HF Atten: shelving útlum výšek, plynule 0 až −18 dB (s. 3).', '0', '−18 dB')
    sw('atten_sel', 'Atten Sel', g, 1650, 320, 36, AS, 'Atten Sel: kmitočet HF Atten – 5, 10, 20 kHz (s. 3).')
    push(d, 1980, 230, '', ink, w=40, h=70); text_c(d, (1980, 300), 'IN / OUT', font(15), ink)
    c.append(button('in_out', 'In / Out', 1980, 230,
                    'In/Out: páčkový spínač, zapne/vypne filtr bez lupnutí a změny úrovně; zesilovač zůstává v cestě (s. 1, 3).',
                    colour='#d8d8d8', group='Switches', w=40, h=70))
    save(img, 'pe1c.jpg')
    return dict(id='tubetech.pe1c', name='Tube-Tech PE 1C', manufacturer='Tube-Tech (Lydkraft)', formFactor='19"', kind='eq', category='mixing',
                w=W, h=H, image='pe1c.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu PE 1C a tube-tech.com, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výšku v U ani rozměry manuál ani stránka výrobce v textu neuvádí (Tech Spec Sheet PDF z tube-tech.com nešel načíst); kresba 2U jen orientačně.',
                               'Pořadí ovladačů na panelu zdroje neuvádí (jen že Low Frequency je pod LF Boost/Atten); síťový vypínač a kontrolka nepopsány → neukládají se.',
                               'Stupnice knobů (mezilehlé značky potisku) neověřeny – ukládá se poloha; manuál je kopie třetí strany (manualsdir.com).'],
                controls=c)


HELP_C = {
    'lf_boost': 'LF Boost: zdvih basů typu shelf, plynule 0 až +14 dB na kmitočtu zvoleném přepínačem Low Frequency. Jako u Pultecu jde kombinovat s LF Atten (stránka výrobce: kmitočty zdvihu jsou uvnitř o kousek níž než útlumu).',
    'lf_atten': 'LF Atten: útlum basů typu shelf, plynule 0 až −18 dB na kmitočtu Low Frequency. Současně s Boost vytvoří typický „Pultec“ průběh.',
    'lf_freq': 'Low Frequency: kmitočet, kde LF Boost i LF Atten působí nejvíc – 20, 30, 60 nebo 100 Hz.',
    'hf_boost': 'HF Boost: zvonový zdvih výšek, plynule; rozsah závisí na Bandwidth – při SHARP 0 až +18 dB, při BROAD 0 až +10 dB.',
    'bandwidth': 'Bandwidth: šířka zvonu HF Boost, plynule od SHARP (úzký) po BROAD (široký).',
    'hf_freq': 'High Frequency: kmitočet HF Boost – 1, 1.5, 2, 3, 4, 5, 8, 10, 12 nebo 16 kHz.',
    'hf_atten': 'HF Atten: útlum výšek typu shelf, plynule 0 až −18 dB na kmitočtu Atten Sel.',
    'atten_sel': 'Atten Sel: kmitočet HF Atten – 5, 10 nebo 20 kHz.',
    'in_out': 'In/Out: páčkový spínač, vyřadí nebo zařadí filtr bez lupnutí a změny hlasitosti. Elektronkový zesilovač zůstává v cestě i při Out – hodí se na férové A/B.',
}
HELP = {'tubetech.pe1c': {'source': 'Manuál TUBE-TECH PE 1C (LYDKRAFT, 030507), s. 1–3 (' + URL_M + '); ' + URL_W,
                          'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.pe1c', 'manufacturer': 'Tube-Tech', 'model': 'PE 1C', 'kind': 'eq', 'format': '19"',
          'status': 'profil tubetech.pe1c hotový – běh 31. 12. 02:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál PE 1C (LYDKRAFT, 030507), kopie ' + URL_M + '; ' + URL_W,
          'note': '9 ovladačů (LF Boost/Atten/Freq, HF Boost/Bandwidth/Freq, HF Atten/Sel, In/Out); výška v U a pořadí na panelu v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [pe1c()]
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
