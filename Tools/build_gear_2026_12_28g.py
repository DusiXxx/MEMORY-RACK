# Vlastni kresba panelu + profil (beh 28. 12. 2026, 21:16): elysia mpressor 500
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (rozsahy, poradi, rozmisteni),
# se NEvymysli: verified=False a je to v openQuestions. Fotka tuto kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, button, knob_ticks, push

MP_SRC = 'elysia mpressor 500 User Manual, Version 1.1 (2019), s. 4–5 Controls, s. 7–11 Auto Fast / Anti Log / THD Boost / Negative Ratios / GRL; fullcompass.com/common/files/62573-Mpressor500UserManual.pdf'

def mpressor500():
    W, H = 450, 2300
    col, ink = (36, 36, 40), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 86), width=3)
    text_c(d, (W / 2, 70), 'mpressor', font(48), ink)
    text_c(d, (W / 2, H - 60), 'elysia', font(32), ink)
    c = []
    knobs = (('threshold', 'Thresh', 'Pracovní bod kompresoru: když vstup překročí nastavenou hodnotu, začne komprese (manuál s. 4).'),
             ('attack', 'Attack', 'Náběh: čas, za který kompresor dosáhne 10 dB zeslabení (manuál s. 4).'),
             ('release', 'Release', 'Doběh: čas od poklesu signálu pod práh do návratu na jednotkový zisk (manuál s. 5).'),
             ('ratio', 'Ratio', 'Poměr komprese; umí i záporné poměry (manuál s. 5 a 10).'),
             ('grl', 'GRL', 'Gain Reduction Limiter: omezuje řídicí napětí = maximální zeslabení; zcela doleva = bez zásahu (manuál s. 5 a 11).'),
             ('gain', 'Gain', 'Make-up zisk (potenciometr, manuál s. 5 a 9).'))
    for i, (k, nm, note) in enumerate(knobs):
        y = 260 + i * 240
        knob_ticks(d, W / 2, y, 55, 11, ink)
        text_c(d, (W / 2, y + 85), nm, font(24), ink)
        c.append(knob(k, nm, W / 2, y, 55, note + ' Přiřazení čísel stupnice k ovladači manuál v textu neuvádí – ukládá se poloha.',
                      colour='#c8c8c8', verified=False))
    sw = (('autofast', 'Auto Fast', 'Poloautomatika: při rychlých hlasitých špičkách sama zkrátí attack (manuál s. 5 a 7).'),
          ('antilog', 'Anti Log', 'Antilogaritmická křivka doběhu místo standardní lineární (manuál s. 5 a 8).'),
          ('thdboost', 'THD Boost', 'Zvedne úroveň před řídicím prvkem → víc harmonických a saturace; detektor tím ovlivněn není (manuál s. 5 a 9).'),
          ('hitit', 'Hit It!', 'Zapne kompresor (LED svítí), nebo hardwarový bypass; GR metr zůstává aktivní (manuál s. 5).'))
    for j, (k, nm, note) in enumerate(sw):
        bx, by = (130 if j % 2 == 0 else 320), 1820 + (j // 2) * 160
        push(d, bx, by, nm, ink)
        bd = button(k, nm, bx, by, note, colour='#ff3b2a', group='Switches')
        bd['verified'] = False
        c.append(bd)
    save(img, 'mpressor500.jpg')
    return dict(id='elysia.mpressor500', name='elysia mpressor 500', manufacturer='elysia', formFactor='500 series, 1 slot', slots500=1,
                kind='compressor', category='mixing', w=W, h=H, image='mpressor500.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia, rozmístění orientační – z fotky se nečte.',
                sources=[MP_SRC],
                openQuestions=['Manuál v textu neuvádí číselné rozsahy; čísla stupnic jsou jen v kresbě panelu (s. 3) a nejde z ní spolehlivě určit, které patří ke kterému knobu – ukládá se poloha.',
                               'Typ ovladače u Auto Fast a THD Boost manuál výslovně neuvádí (Anti Log a Hit It! jsou tlačítka) – v profilu jako tlačítka, ověřit fotkou.',
                               'Rozmístění na panelu neověřeno – pošli fotku zepředu.',
                               'GR metr a GRL LED se neukládají – jen ukazatele.'],
                controls=c)

HELP = {
 'elysia.mpressor500': {'source': 'manuál elysia mpressor 500 v1.1, s. 4–11', 'controls': {
    'threshold': 'THRESH: práh komprese – nad touto úrovní začne kompresor zeslabovat. Níž = víc komprese.',
    'attack': 'ATTACK: náběh – čas, za který kompresor dosáhne 10 dB zeslabení. Pomalejší propustí transienty.',
    'release': 'RELEASE: doběh – jak rychle se kompresor po poklesu signálu pod práh vrátí na jednotkový zisk.',
    'ratio': 'RATIO: poměr komprese od 1:1 přes 1:∞ až do záporných poměrů – křivka se za prahem ohne zpět dolů, hlasitější místa zeslabí víc než tišší (manuál s. 10).',
    'grl': 'GRL (Gain Reduction Limiter): omezí maximální zeslabení – „druhý threshold“. Zcela doleva = nezasahuje. Když zasahuje, svítí GRL LED.',
    'gain': 'GAIN: make-up zisk – dorovná hlasitost ztracenou kompresí; zároveň jím nastavíš sílu efektu THD Boost.',
    'autofast': 'AUTO FAST: při rychlých a hlasitých špičkách automaticky zkrátí attack – rychlý jen tehdy, když je to potřeba.',
    'antilog': 'ANTI LOG: doběh po antilogaritmické křivce – na začátku delší; chová se stejně při 10 i 20 dB zeslabení.',
    'thdboost': 'THD BOOST: přidá harmonické a saturaci zvednutím úrovně před řídicím prvkem; detektor tím ovlivněn není. Sílu doladíš knobem Gain.',
    'hitit': 'HIT IT!: zapne kompresor (LED svítí), nebo ho obejde hardwarovým bypassem. GR metr ukazuje i v bypassu.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [mpressor500()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        miss = [x['id'] for x in p['controls'] if x['id'] not in HELP[p['id']]['controls']]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
