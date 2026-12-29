# Vlastni kresba panelu + profil (beh 29. 12. 2026, 23:16 Praha): elysia xpressor (19", stereo kompresor)
# Hodnoty VYHRADNE podle anglickeho xpressor manualu Version 1.2 (© 2015 elysia GmbH), s. 4-13.
# Manual v textu neuvadi ciselne rozsahy, potisk stupnic, vysku v U ani rozmisteni -> ukláda se poloha,
# verified=False + openQuestions; fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29m.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

XP_SRC = ('elysia xpressor manual Version 1.2 (© 2015 elysia GmbH), EN s. 4–5 Controls, s. 7 Auto Fast, s. 8 Log Release, s. 9 Warm Mode, '
          's. 10 Negative Ratios, s. 11 Gain Reduction Limiter, s. 12 External Sidechain, s. 13 Technical Details; '
          'kopie r2.gear4music.com/media/37/374099/download_374099.pdf (čteno 29. 12. 2026)')

UN = ' Rozsah a potisk stupnice text manuálu neuvádí – ukládá se poloha.'


def xpressor_rack():
    W, H = 2400, 221
    col, ink = (36, 36, 40), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W / 2, 36), 'xpressor', font(34), ink)
    text_c(d, (170, 40), 'elysia', font(22), ink)
    c = []
    # poradi podle legendy panelu (manual s. 5): Thresh, Attack, Release, Ratio, Hit It!, Warm, Log Rel, Auto Fast, SCF, GRL, Gain, Mix
    left = (('threshold', 'Thresh', 'Pracovní bod kompresoru: když vstup překročí nastavenou úroveň, začne komprese (manuál s. 4).', '', ''),
            ('attack', 'Attack', 'Náběh: čas, za který kompresor dosáhne 10 dB zeslabení (manuál s. 4).', '', ''),
            ('release', 'Release', 'Doběh: čas od poklesu signálu pod práh do návratu na jednotkový zisk (manuál s. 4).', '', ''),
            ('ratio', 'Ratio', 'Poměr vstupní a výstupní úrovně; stejný knob umí i záporné poměry (příklady 1:1, 1:2, 1:∞, manuál s. 4 a 10).', '', ''))
    right = (('scf', 'SCF', 'Sidechain Filter: laditelný low-cut v sidechainu (manuál s. 5).', '', ''),
             ('grl', 'GRL', 'Gain Reduction Limiter: omezuje řídicí napětí, tedy maximální zeslabení; je vždy aktivní, samostatný spínač nemá (manuál s. 5 a 11).', '', ''),
             ('gain', 'Gain', 'Make-up zisk (manuál s. 5).', '', ''),
             ('mix', 'Mix', 'Poměr přímého a komprimovaného signálu – paralelní komprese (manuál s. 5).', 'dry', 'wet'))
    for i, (k, nm, note, mn, mx) in enumerate(left):
        x = 360 + i * 200
        knob_ticks(d, x, 110, 50, 11, ink)
        text_c(d, (x, 180), nm, font(20), ink)
        c.append(knob(k, nm, x, 110, 50, note + UN, colour='#c8c8c8', minLabel=mn, maxLabel=mx, verified=False))
    sw = (('hitit', 'Hit It!', 'Zapne kompresor (LED svítí), nebo hardwarový bypass; GR metr zůstává aktivní i v bypassu (manuál s. 4).'),
          ('warm', 'Warm', 'Warm Mode: druhá zvuková barva – omezení rychlosti přeběhu (slew rate) výstupního stupně (manuál s. 4 a 9).'),
          ('logrel', 'Log Rel', 'Log Release: logaritmická křivka doběhu místo standardní lineární (manuál s. 4 a 8).'),
          ('autofast', 'Auto Fast', 'Poloautomatika: při rychlých hlasitých impulzech sama zkrátí attack (manuál s. 4 a 7).'))
    for j, (k, nm, note) in enumerate(sw):
        bx = 1180 + j * 110
        push(d, bx, 110, nm, ink)
        bd = button(k, nm, bx, 110, note + ' Typ spínače u Log Rel a Auto Fast text neuvádí; rozmístění neověřeno.', colour='#ff3b2a', group='Switches')
        bd['verified'] = False
        c.append(bd)
    for i, (k, nm, note, mn, mx) in enumerate(right):
        x = 1680 + i * 180
        knob_ticks(d, x, 110, 50, 11, ink)
        text_c(d, (x, 180), nm, font(20), ink)
        c.append(knob(k, nm, x, 110, 50, note + UN, colour='#c8c8c8', minLabel=mn, maxLabel=mx, verified=False))
    save(img, 'xpressor_rack.jpg')
    return dict(id='elysia.xpressor.1u', name='elysia xpressor (19")', manufacturer='elysia', formFactor='19" rack (výšku manuál neuvádí)',
                kind='compressor', category='mixing', w=W, h=H, image='xpressor_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia xpressor v1.2 (2015), rozmístění orientační – z fotky se nečte.',
                sources=[XP_SRC],
                openQuestions=['Výšku v U ani šířku manuál v textu neuvádí (jen „appropriate rack“, s. 2) – kresba má 1U, neověřeno.',
                               'Číselné rozsahy a potisk stupnic (Thresh, Attack, Release, Ratio, SCF, GRL, Gain, Mix) text manuálu nepřiřazuje ke knobům (čísla jsou jen v obrázku panelu s. 5) – ukládá se poloha.',
                               'Typ spínače u Log Rel a Auto Fast manuál výslovně neuvádí – v profilu jako tlačítka, ověřit fotkou.',
                               'Stereo: jedna sada ovladačů pro oba kanály (jedno řídicí napětí ze směsi obou signálů, s. 5).',
                               'Externí sidechain se zapíná zasunutím jacku do zadního EXT 1 (s. 12) – neukládá se. GR metr a GRL LED jsou jen ukazatele.'],
                controls=c)


HELP = {
 'elysia.xpressor.1u': {'source': 'manuál elysia xpressor Version 1.2 (2015), s. 4–12 (kopie r2.gear4music.com/media/37/374099/download_374099.pdf)', 'controls': {
    'threshold': 'THRESH: práh komprese – nad touto úrovní vstupu začne kompresor zeslabovat. Tip: níž = víc komprese.',
    'attack': 'ATTACK: náběh – čas, za který kompresor dosáhne 10 dB zeslabení. Pomalejší náběh propustí transienty.',
    'release': 'RELEASE: doběh – čas od poklesu signálu pod práh do návratu na jednotkový zisk.',
    'ratio': 'RATIO: poměr komprese od 1:1 přes 1:∞ až po záporné poměry (hlasitější vstup = tišší výstup) – specialita xpressoru, manuál s. 10.',
    'hitit': 'HIT IT!: zapne kompresor (LED svítí), nebo ho obejde hardwarovým bypassem. GR metr ukazuje i v bypassu – hodí se k nastavení před zapnutím.',
    'warm': 'WARM: Warm Mode – druhá zvuková barva; omezí rychlost přeběhu výstupního stupně, transienty zní měkčeji.',
    'logrel': 'LOG REL: doběh po logaritmické křivce místo lineární.',
    'autofast': 'AUTO FAST: při rychlých a hlasitých impulzech sám zkrátí attack, jinak platí nastavený attack.',
    'scf': 'SCF (Sidechain Filter): laditelný low-cut v sidechainu – kompresor méně reaguje na basy, méně pumpuje.',
    'grl': 'GRL (Gain Reduction Limiter): omezí maximální zeslabení. Když svítí GRL LED, limit právě zasahuje. Funkce je vždy zapnutá.',
    'gain': 'GAIN: make-up zisk – dorovná hlasitost ztracenou kompresí.',
    'mix': 'MIX: poměr suchého (dry) a komprimovaného (wet) signálu – paralelní komprese přímo v přístroji.',
 }},
}

DB = {'id': 'elysia.xpressor.1u', 'manufacturer': 'elysia', 'model': 'xpressor (19")', 'kind': 'compressor', 'format': '19" (výška v manuálu neuvedena)',
      'status': 'profil hotový – běh 29. 12. 23:16 (jen ruční zadání, rozmístění neověřené)',
      'manual': 'xpressor manual Version 1.2 (© 2015), kopie r2.gear4music.com/media/37/374099/download_374099.pdf',
      'note': 'rozsahy stupnic, výška v U a typ spínačů Log Rel / Auto Fast neověřeny; 500 verze = elysia.xpressor500'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [xpressor_rack()]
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
