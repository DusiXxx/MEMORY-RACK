# Vlastni kresba panelu + profil (beh 31. 12. 2026, 06:16 UTC = 07:16 Praha): Tube-Tech MP 1A
# (2kanalovy elektronkovy mikrofonni predzesilovac + DI).
# Hodnoty VYHRADNE podle manualu "TUBE-TECH MP 1A microphone pre-amplifier" (Lydkraft ApS, kod 040902), s. 1-2,
# kopie manualsdir.com/manuals/742806/tube-tech-mp-1a-mic-preamplifier-and-di.html (oficialni stranku
# tube-tech.com nacist neslo - zadost o opravneni bez odpovedi).
# Vysku v U, rozmisteni, sitovy vypinac, prepinani DI, faze ani LED manual neuvadi -> kresba orientacni,
# formFactor bez U, layoutVerified=False. Fotka kresbu necte. Ukladaji se jen GAIN, LF CUT, +48V a PAD na kanal.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742806/tube-tech-mp-1a-mic-preamplifier-and-di.html'
SRC = ('TUBE-TECH MP 1A microphone pre-amplifier – manuál (Lydkraft ApS, kód 040902), s. 1 (popis) a s. 2 (CONTROLS), kopie ' +
       URL_M + ' (čteno 31. 12. 2026; oficiální stránka tube-tech.com nešla načíst)')

GAIN = ['+%d dB' % g for g in range(20, 75, 5)]      # +20 ... +70 dB po 5 dB (s. 2) = 11 poloh
LFC = ['Off', '20 Hz', '40 Hz']


def mp1a():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (260, 60), 'TUBE-TECH', font(30), ink)
    text_c(d, (260, 100), 'MP 1A  MIC PREAMPLIFIER', font(18), ink)
    c = []
    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 40), name.upper(), font(15), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=True), group=grp))
    for i, x0 in ((1, 560), (2, 1460)):
        g = 'Channel %d' % i; ch = 'ch%d' % i
        text_c(d, (x0 + 300, 400), 'CHANNEL %d' % i, font(16), ink)
        sw(f'{ch}_gain', 'Gain', g, x0 + 80, 240, 50, GAIN,
           f'Kanál {i} GAIN: stupňový přepínač +20 až +70 dB po 5 dB (manuál s. 2).')
        sw(f'{ch}_lf_cut', 'LF Cut', g, x0 + 300, 240, 36, LFC,
           f'Kanál {i} LF cut: Off, 20 Hz (12 dB/okt), 40 Hz (6 dB/okt), pro mikrofon i DI (s. 1–2).')
        for k, nm, x, note in (('phantom', '+48V', x0 + 480, 'přepínač fantomového napájení +48 V (s. 2)'),
                               ('pad', 'Pad', x0 + 600, 'útlum −20 dB před mikrofonním transformátorem (s. 1–2)')):
            push(d, x, 240, '', ink, w=40, h=70); text_c(d, (x, 310), nm.upper(), font(15), ink)
            c.append(button(f'{ch}_{k}', nm, x, 240, f'Kanál {i}: {note}.', colour='#d8d8d8', group=g, w=40, h=70))
    save(img, 'mp1a.jpg')
    return dict(id='tubetech.mp1a', name='Tube-Tech MP 1A', manufacturer='Tube-Tech (Lydkraft)', formFactor='19"', kind='preamp', category='mixing',
                w=W, h=H, image='mp1a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu MP 1A, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Rozpor v zisku: s. 2 „gain switch +20 dB až +70 dB po 5 dB“ (uloženo) × s. 1 „DI input +10 dB až +60 dB“; manuál neříká, zda stupnice přepínače platí i pro DI.',
                               'Přepnutí na DI: manuál jen uvádí, že při použití DI je mikrofonní vstup odpojen; jak se DI volí (jack/přepínač), neuvádí → neukládá se.',
                               'Fáze, LED, síťový vypínač, výška v U a rozmístění na panelu manuál neuvádí; kód dokumentu na s. 1 „040902“, na s. 2 v kopii „040092“. Stránku tube-tech.com načíst nešlo.'],
                controls=c)


HELP_C = {}
for i in (1, 2):
    HELP_C[f'ch{i}_gain'] = f'Kanál {i} – Gain: stupňový přepínač zisku +20 až +70 dB po 5 dB (11 poloh). Kanály se mezi sebou liší méně než o 0,5 dB, takže stejné polohy dají stereo pár.'
    HELP_C[f'ch{i}_lf_cut'] = f'Kanál {i} – LF Cut: dolní propust (hornopropustný filtr) Off, 20 Hz se strmostí 12 dB/okt nebo 40 Hz se strmostí 6 dB/okt. Platí pro mikrofonní i DI vstup.'
    HELP_C[f'ch{i}_phantom'] = f'Kanál {i} – +48V: zapíná fantomové napájení +48 V pro kondenzátorové mikrofony (přes dva odpory 6,81 kΩ).'
    HELP_C[f'ch{i}_pad'] = f'Kanál {i} – Pad: útlum −20 dB před mikrofonním transformátorem. Bez Padu snese vstup až +6 dBu (při 40 Hz), s Padem až +26 dBu – na hlasité zdroje.'
HELP = {'tubetech.mp1a': {'source': 'Manuál TUBE-TECH MP 1A (Lydkraft ApS, 040902), s. 1–2 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.mp1a', 'manufacturer': 'Tube-Tech', 'model': 'MP 1A', 'kind': 'preamp', 'format': '19"',
          'status': 'profil tubetech.mp1a hotový – běh 31. 12. 07:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál MP 1A (Lydkraft ApS, 040902), kopie ' + URL_M,
          'note': '2 kanály × 4 ovladače (Gain, LF Cut, +48V, Pad); přepínání DI, fáze, výška v U v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [mp1a()]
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
