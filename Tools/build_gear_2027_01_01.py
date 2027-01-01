# Vlastni kresba panelu + profil (beh 1. 1. 2027, 00:16 UTC = 01:16 Praha):
#   API 560 (10pasmovy graficky EQ, modul 500 series, 1 slot)
# Hodnoty VYHRADNE podle materialu API:
#   brozura "560 / Discrete 10 Band EQ" (www.apiaudio.com/docs/brochures/br560.pdf),
#   produktova stranka apiaudio.com/product/560-graphic-eq/ (spec tabulka),
#   "560 Ten Band Graphic Equalizer" (kopie www.barryrudolph.com/recall/manuals/br560.pdf).
# Prvky jsou posuvne (ne knoby); aplikace je uklada jako plynuly ovladac -12..+12 dB se stredem 0.
# Poradi posuvniku, potisk stupnic a rozmisteni materialy v textu neuvadi -> layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, button, push

URL_B = 'www.apiaudio.com/docs/brochures/br560.pdf'
URL_W = 'apiaudio.com/product/560-graphic-eq/'
URL_R = 'www.barryrudolph.com/recall/manuals/br560.pdf'
SRC = ('API 560 – brožura „560 / Discrete 10 Band EQ“ (' + URL_B + '), produktová stránka „560 Graphic EQ“ se specifikacemi (' + URL_W +
       ') a list „560 Ten Band Graphic Equalizer“ (kopie ' + URL_R + '), čteno 1. 1. 2027')
BANDS = [('31', '31 Hz'), ('63', '63 Hz'), ('125', '125 Hz'), ('250', '250 Hz'), ('500', '500 Hz'),
         ('1k', '1 kHz'), ('2k', '2 kHz'), ('4k', '4 kHz'), ('8k', '8 kHz'), ('16k', '16 kHz')]


def api560():
    W, H = 450, 2300
    col, ink = (70, 74, 80), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(30, 34, 40), width=3)
    for y in (40, H - 40):
        d.ellipse((W / 2 - 18, y - 18, W / 2 + 18, y + 18), fill=(10, 14, 20))
    text_c(d, (W / 2, 110), '560', font(54), ink)
    text_c(d, (W / 2, H - 110), 'API', font(40), ink)
    c = []
    y0, dy = 260, 165
    for i, (k, f) in enumerate(BANDS):
        y = y0 + i * dy
        # posuvnik kresleny vodorovne (orientace neovereno)
        d.rectangle((90, y - 6, 360, y + 6), fill=(20, 20, 20))
        d.line((225, y - 20, 225, y + 20), fill=ink, width=2)
        d.rectangle((213, y - 24, 237, y + 24), fill=(215, 215, 215))
        text_c(d, (W / 2, y - 48), f.upper(), font(20), ink)
        kd = knob('band_' + k, f, 225, y, 30,
                  f'Pásmo {f}: zdvih/útlum ±12 dB, plynule, se středovou aretací 0 dB (brožura, spec. „Continuously Adjustable Level“). '
                  'Fyzicky posuvník – ukládá se jeho poloha.', minLabel='-12 dB', maxLabel='+12 dB', centreLabel='0', verified=False)
        kd['group'] = 'EQ'
        c.append(kd)
    push(d, W / 2, 1980, 'IN', ink)
    b = button('eq_in', 'IN', W / 2, 1980, 'Tichý spínač IN/OUT (bypass) s LED IN (list 560, brožura „Silent bypass button“).', group='Switches')
    b['verified'] = False
    c.append(b)
    save(img, 'api560.jpg')
    return dict(id='api.560', name='API 560', manufacturer='API', formFactor='500 series, 1 slot', slots500=1,
                kind='eq', category='mixing', w=W, h=H, image='api560.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Pásma a rozsahy podle materiálů API, rozmístění a orientace posuvníků orientační – z fotky se nečte. LED IN se neukládá.',
                sources=[SRC],
                openQuestions=['Pořadí posuvníků na panelu (které pásmo je nahoře), jejich orientace a potisk stupnice nejsou v textu materiálů API; recall sheet apiaudio.com/docs/files/setup560.pdf nešlo načíst. Pošli fotku zepředu.',
                               'Nejnižší pásmo: 31 Hz (spec. na apiaudio.com i v listu), v textu listu jednou 32 Hz.',
                               'Materiály uvádějí „additional resolution within the ±4 region“ – stupnice není lineární; aplikace ukládá polohu posuvníku, ne přesné dB.'],
                controls=c)


HELP_C = {}
for k, f in BANDS:
    HELP_C['band_' + k] = (f'{f}: posuvník zdvihu/útlumu pásma {f} (oktávová pásma), ±12 dB, plynule, ve středu aretace „klik“ = 0 dB. '
                           'Proportional Q: při malém zdvihu je pásmo široké, při velkém užší. Zdvih a útlum mají stejný průběh, takže stejná poloha opačným směrem úpravu zruší. '
                           'V okolí ±4 dB je jemnější rozlišení.')
HELP_C['eq_in'] = 'IN: tichý spínač zapnutí/vypnutí EQ (bypass); při zapnutí svítí LED IN. Na porovnání zvuku s EQ a bez něj.'
HELP = {'api.560': {'source': 'API 560 – brožura (' + URL_B + '), specifikace (' + URL_W + '), list 560 (' + URL_R + ')', 'controls': HELP_C}}

DB_NEW = [{'id': 'api.560', 'manufacturer': 'API', 'model': '560', 'kind': 'eq', 'format': '500 series, 1 slot',
           'status': 'profil api.560 hotový – běh 1. 1. 2027 01:16 (jen ruční zadání, rozmístění neověřené)',
           'manual': 'Brožura ' + URL_B + ', specifikace ' + URL_W + ', list ' + URL_R,
           'note': '11 ovladačů: 10 posuvníků ±12 dB (31 Hz–16 kHz) + IN; recall sheet setup560.pdf nenačten – pořadí posuvníků neověřeno.'}]

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [api560()]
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
