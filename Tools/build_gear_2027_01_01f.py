# Vlastni kresba panelu + profil (beh 1. 1. 2027, 10:16 UTC = 11:16 Praha): dbx 160X / 160XT
# (jednokanalovy kompresor/limiter, 19" 1U).
# Hodnoty VYHRADNE podle:
#  - dbx 160X Instruction Manual (AKG Acoustics), odd. 1.2 Front Panel A-I a 1.4 Specifications,
#    kopie www.technicalaudio.com/pdf/dbx/dbx_160x.pdf
#  - dbx 160XT manual (PN 96010-000-02, (c) 1993 AKG Acoustics), kap. Front Panel,
#    kopie manuals.plus/dbx/160x-compressor-and-limiter-manual
# Manual ma jen obrazek s pismeny A-I (poradi), bez rozmeru -> layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

URL_A = 'www.technicalaudio.com/pdf/dbx/dbx_160x.pdf'
URL_B = 'manuals.plus/dbx/160x-compressor-and-limiter-manual'
SRC_A = ('dbx 160X – „Professional Single-Channel Compressor/Limiter Instruction Manual“ (AKG Acoustics), odd. 1.2 Front Panel (položky A–I) a 1.4 Specifications, kopie ' + URL_A + ' (čteno 1. 1. 2027)')
SRC_B = ('dbx 160XT – „Model 160X/XT Single-Channel Compressor/Limiter“ (PN 96010-000-02, © 1993 AKG Acoustics), kap. Front Panel a Installation, kopie ' + URL_B + ' (čteno 1. 1. 2027)')


def dbx160x():
    W, H = 2400, 221
    col, ink = (30, 30, 32), (230, 230, 230)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (170, 40), 'dbx 160X / 160XT', font(22), ink)
    c = []
    g = 'Compressor'

    def kn(cid, name, x, note, mn='', mx=''):
        y, r = 120, 22
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 22), name.upper(), font(12), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, verified=False), group=g))

    def bt(cid, name, x, note, colour='#ff3b2a'):
        push(d, x, 125, '', ink, w=34, h=26); text_c(d, (x, 165), name.upper(), font(11), ink)
        b = button(cid, name, x, 125, note, colour=colour, group=g, w=34, h=26); b['verified'] = False
        c.append(b)

    # poradi podle pismen A-I v manualu
    bt('bypass', 'Bypass', 420, 'A. BYPASS: pevně zapojený bypass, vstup spojen přímo s výstupem; červená LED nad tlačítkem svítí v bypassu (160X odd. 1.2 A).')
    bt('slave', 'Slave', 520, 'B. SLAVE: tento přístroj se stane podřízeným, druhý je Master; v režimu slave nefungují ovladače kromě BYPASS a DISPLAY; žlutá LED (160X odd. 1.2 B).', colour='#ffb000')
    kn('threshold', 'Threshold', 660, 'C. THRESHOLD: −40 dBu (7,8 mV) až +20 dBu (7,8 V) (160XT Front Panel; 160X uvádí dBm).', mn='-40 dBu', mx='+20 dBu')
    bt('overeasy', 'OverEasy', 800, 'D. OverEasy: stisknuto = OverEasy (měkké koleno), vysunuto = tvrdé koleno (160X odd. 1.2 D).', colour='#ffb000')
    for i, (lbl, lc) in enumerate((('BELOW', (40, 200, 60)), ('', (230, 170, 0)), ('ABOVE', (230, 40, 30)))):
        x = 900 + i * 40; d.ellipse((x - 6, 119, x + 6, 131), fill=lc); text_c(d, (x, 150), lbl, font(9), ink)
    kn('ratio', 'Compression Ratio', 1080, 'F. COMPRESSION RATIO: 1:1 až ∞:1 a dál oblast INFINITY+ až −1:1 (160X odd. 1.2 F, 1.4).', mn='1:1', mx='-1:1')
    kn('output_gain', 'Output Gain', 1240, 'G. OUTPUT GAIN: pevný zisk −20 až +20 dB, neovlivňuje práh (160X odd. 1.2 G, 1.4).', mn='-20 dB', mx='+20 dB')
    bt('display', 'Display', 1380, 'H. DISPLAY: stisknuto = měřidlo ukazuje INPUT, vysunuto = OUTPUT; dvě LED nad tlačítkem (160X odd. 1.2 H).', colour='#ff3b2a')
    d.rectangle((1480, 90, 2200, 112), fill=(10, 10, 10), outline=ink, width=1); text_c(d, (1840, 80), 'LEVEL', font(10), ink)
    d.rectangle((1480, 130, 2000, 152), fill=(10, 10, 10), outline=ink, width=1); text_c(d, (1740, 166), 'GAIN REDUCTION', font(10), ink)
    save(img, 'dbx160x.jpg')
    return dict(id='dbx.160x', name='dbx 160X / 160XT', manufacturer='dbx (AKG Acoustics / Harman)', formFactor='19" 1U', kind='compressor', category='mixing',
                w=W, h=H, image='dbx160x.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálů dbx 160X a 160XT, pořadí podle písmen A–I v manuálu, rozmístění orientační – z fotky se nečte. LED prahu (BELOW / OverEasy / ABOVE), měřidla LEVEL (19 LED) a GAIN REDUCTION (12 LED) se neukládají.',
                sources=[SRC_A, SRC_B],
                openQuestions=['Rozmístění na panelu: manuál má jen obrázek s písmeny A–I bez rozměrů; pořadí v kresbě = pořadí písmen. Pošli fotku zepředu.',
                               'Threshold: 160XT uvádí −40 až +20 dBu, 160X −40 až +20 dBm; v kapitole o line amplifieru 160XT je u pravé krajní polohy „(+10)“.',
                               'Compression Ratio: stupnice potisku mezi 1:1, ∞:1 a −1:1 (kde přesně začíná INFINITY+) v textu není.',
                               'Attack a Release nejsou na panelu (programově závislé); čísla release se mezi kopiemi liší (0–600 ms × 8/80/400 ms).',
                               'Přední panel 160X a 160XT je podle textu stejný; liší se zadní konektory (160XT XLR, vyvážený výstup). Kdyby se lišil, napiš.'],
                controls=c)


HELP_C = {
    'bypass': 'Bypass: pevně zapojený bypass – vstup jde rovnou na výstup, přístroj nic nedělá. Červená LED nad tlačítkem svítí v bypassu. Při stisknutém SLAVE na obou přístrojích jsou oba v bypassu.',
    'slave': 'Slave: spojení dvou 160X/160XT do sterea – stiskni SLAVE na jednom, ten druhý se stane Master a řídí oba. V režimu slave nefungují ovladače kromě Bypass a Display. Žlutá LED svítí.',
    'threshold': 'Threshold: práh kompresoru −40 dBu (7,8 mV) až +20 dBu (7,8 V). LED pod knobem: zelená BELOW = pod prahem, jantarová = oblast OverEasy (jen se zapnutým OverEasy), červená ABOVE = nad prahem.',
    'overeasy': 'OverEasy: stisknuto = měkké koleno dbx OverEasy (komprese nastupuje postupně kolem prahu), vysunuto = tvrdé koleno – poměr z knobu Ratio platí přesně od prahu.',
    'ratio': 'Compression Ratio: poměr komprese od 1:1 (bez komprese) přes ∞:1 (limiter) až do oblasti INFINITY+ k −1:1 – tam výstup nad prahem s rostoucím vstupem klesá. Doprava = víc komprese, maximum přes 60 dB.',
    'output_gain': 'Output Gain: pevný výstupní zisk −20 až +20 dB, neovlivňuje práh. Doplň jím hlasitost ubranou kompresí; změna zisku se na měřidle stažení neukazuje.',
    'display': 'Display: přepíná horní měřidlo LEVEL (19 LED, 0 dB = +4 dBu) – stisknuto ukazuje vstup (INPUT), vysunuto výstup (OUTPUT). Spodní řada 12 LED vždy ukazuje stažení až 40 dB.',
}
HELP = {'dbx.160x': {'source': 'dbx 160X Instruction Manual, odd. 1.2 a 1.4 (' + URL_A + '); dbx 160XT manual PN 96010-000-02 (' + URL_B + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'dbx.160x', 'manufacturer': 'dbx', 'model': '160X / 160XT', 'kind': 'compressor', 'format': '19" 1U',
          'status': 'profil dbx.160x hotový – běh 1. 1. 2027 11:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': '160X Instruction Manual (kopie ' + URL_A + '); 160XT PN 96010-000-02 (kopie ' + URL_B + ')',
          'note': '7 ovladačů (Bypass, Slave, Threshold, OverEasy, Compression Ratio, Output Gain, Display); Attack/Release programově závislé, rozpor dBu/dBm (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [dbx160x()]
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
