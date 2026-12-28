# Vlastni kresba panelu + profil (beh 28. 12. 2026, 13:16): AMS Neve 1073LB EQ (500 series) a elysia xpressor 500
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (typ knobu, rozsahy, poradi poloh,
# rozmisteni), se NEvymysli: verified=False a je to v openQuestions.
# Rozmisteni orientacni -> layoutVerified = False (fotka tyto kresby necte, jen rucni zadani).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

NEVE_SRC = 'AMS Neve 1073LB EQ User Manual, part no. 527-400, Issue 3.1 (2013), s. 5 Front Panel Controls, s. 8 Audio Specifications; ams-neve.com/wp-content/uploads/2021/08/1073lbequsermanualiss3.1.pdf'
XP_SRC = 'elysia xpressor 500 manual v1.0 (2010), s. 4–5 Controls, s. 7–11 Auto Fast / Log Release / Warm Mode / Ratio / GRL; images.thomann.de/pics/prod/259750_manual.pdf'

# ---------------------------------------------------------------------------------- AMS Neve 1073LB EQ
def neve1073lbeq():
    W, H = 450, 2300
    col, ink = (88, 96, 104), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(120, 120, 128), width=3)
    text_c(d, (W / 2, 70), '1073LB EQ', font(44), ink)
    text_c(d, (W / 2, H - 60), 'AMS NEVE', font(26), ink)
    c = []
    # Top: HPF (vnejsi modry volic) + HF cut/boost (vnitrni knob 12 kHz)
    hpf = ['50 Hz', '80 Hz', '160 Hz', '300 Hz']
    rotary_labels(d, W / 2, 300, 50, [o.split(' ')[0] for o in hpf], ink, size=18)
    text_c(d, (W / 2, 410), 'HI PASS FILTER', font(22), ink)
    c.append(rotary('hpf', 'HI PASS FILTER', W / 2, 300, 50, hpf,
                    'Horní propust 50 / 80 / 160 / 300 Hz, 18 dB/okt (manuál s. 5). Modrý vnější volič v horní pozici; '
                    'poloha OFF v manuálu není; pořadí poloh po otočení neověřeno.', colour='#2a4f9a', verified=False))
    bands = (('hf', 'HI FREQ', None, '±16 dB', '-16', '+16', 560, 'Shelving s pevným kmitočtem 12 kHz'),
             ('mid', 'MID FREQ', ['0.36 kHz', '0.7 kHz', '1.6 kHz', '3.2 kHz', '4.8 kHz', '7.2 kHz'], '±18 dB', '-18', '+18', 940, 'Peak s pevným Q'),
             ('lf', 'LOW FREQ', ['35 Hz', '60 Hz', '110 Hz', '220 Hz'], '±16 dB', '-16', '+16', 1440, 'Shelving'))
    for b, nm, opts, rng, mn, mx, y, kind in bands:
        if opts:
            rotary_labels(d, W / 2, y, 50, [o.split(' ')[0] for o in opts], ink, size=18)
            text_c(d, (W / 2, y + 110), nm + ' SELECT', font(22), ink)
            c.append(rotary(b + '_freq', nm + ' SELECT', W / 2, y, 50, opts,
                            f'Volič kmitočtu {nm}: {", ".join(opts)} (manuál s. 5). Na panelu vnější kotouč kolem knobu zisku; '
                            'poloha OFF v manuálu není; pořadí poloh po otočení neověřeno.', colour='#8a2a22', verified=False))
            gy = y + 250
        else:
            gy = y
        knob_ticks(d, W / 2, gy, 52, 11, ink)
        text_c(d, (W / 2, gy + 90), nm + ' CUT/BOOST', font(22), ink)
        c.append(knob(b + '_gain', nm + ' CUT/BOOST', W / 2, gy, 52,
                      f'{kind}, plynulý zisk {rng} (manuál s. 5). Potisk stupnice a aretaci na 0 dB manuál neuvádí – ukládá se poloha.',
                      colour='#5a5f66', minLabel=mn, maxLabel=mx, centreLabel='0', verified=False))
    push(d, W / 2, 2080, 'EQ', ink)
    bd = button('eq', 'EQ IN/OUT', W / 2, 2080, 'EQ: zapíná / vypíná (bypass) ekvalizér; sousední LED svítí zeleně, když je EQ v cestě (manuál s. 5).', colour='#36c24a')
    bd['verified'] = False
    c.append(bd)
    save(img, 'neve1073lbeq.jpg')
    return dict(id='amsneve.1073lbeq', name='AMS Neve 1073LB EQ', manufacturer='AMS Neve', formFactor='500 series, 1 slot', slots500=1,
                kind='eq', category='mixing', w=W, h=H, image='neve1073lbeq.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle manuálu AMS Neve, rozmístění orientační – z fotky se nečte. '
                          'Na skutečném panelu jsou volič kmitočtu a knob zisku soustředné (vnější kotouč + vnitřní knob).',
                sources=[NEVE_SRC],
                openQuestions=['Soustředné ovladače (vnější volič + vnitřní knob) jsou v kresbě rozložené pod sebe – skutečné rozmístění neověřeno, pošli fotku zepředu.',
                               'Pořadí poloh voličů (HPF, MID, LF) po otočení neověřeno; poloha OFF v manuálu není.',
                               'Potisk stupnic knobů zisku a aretace na 0 dB – manuál neuvádí.',
                               'LED „Sig“ (−26 / zelená / červená od +24 dB) se neukládá – jen ukazatel úrovně.'],
                controls=c)

# ---------------------------------------------------------------------------------- elysia xpressor 500
def xpressor500():
    W, H = 450, 2300
    col, ink = (36, 36, 40), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 86), width=3)
    text_c(d, (W / 2, 70), 'xpressor', font(48), ink)
    text_c(d, (W / 2, H - 60), 'elysia', font(32), ink)
    c = []
    knobs = (('threshold', 'Threshold', 'Pracovní bod kompresoru: když vstup překročí nastavenou hodnotu, začne komprese (manuál s. 4).'),
             ('attack', 'Attack', 'Náběh: čas, za který kompresor dosáhne 10 dB zeslabení (manuál s. 4).'),
             ('release', 'Release', 'Doběh: čas od poklesu signálu pod práh do návratu na jednotkový zisk (manuál s. 4).'),
             ('ratio', 'Ratio', 'Poměr komprese; umí i záporné poměry (příklady 1:1, 1:2, 1:∞, manuál s. 4 a 10).'),
             ('scf', 'SCF', 'Laditelný low-cut filtr v sidechainu proti přehnané kompresi a pumpování basů (manuál s. 5).'),
             ('grl', 'GR Limit', 'Omezuje řídicí napětí = maximální zeslabení; funkce je vždy aktivní (manuál s. 5 a 11).'),
             ('gain', 'Gain', 'Make-up zisk: vyrovná ztrátu hlasitosti způsobenou kompresí (manuál s. 5).'),
             ('mix', 'Mix', 'Poměr přímého a komprimovaného signálu (paralelní komprese, manuál s. 5).'))
    for i, (k, nm, note) in enumerate(knobs):
        y = 220 + i * 200
        knob_ticks(d, W / 2, y, 55, 11, ink)
        text_c(d, (W / 2, y + 85), nm, font(24), ink)
        c.append(knob(k, nm, W / 2, y, 55, note + ' Rozsah a potisk stupnice manuál neuvádí – ukládá se poloha.',
                      colour='#c8c8c8', verified=False))
    sw = (('autofast', 'Auto Fast', 'Poloautomatika: při rychlých hlasitých špičkách sama zkrátí attack (manuál s. 7).'),
          ('logrel', 'Log Rel', 'Logaritmická křivka doběhu místo lineární (manuál s. 8).'),
          ('warm', 'Warm', 'Warm Mode: druhá zvuková barva – mění spektrum, harmonické a transienty (manuál s. 9).'),
          ('hitit', 'Hit It!', 'Zapne kompresor (LED svítí), nebo hardwarový bypass; GR metr zůstává aktivní (manuál s. 5).'))
    for j, (k, nm, note) in enumerate(sw):
        bx, by = (130 if j % 2 == 0 else 320), 1880 + (j // 2) * 140
        push(d, bx, by, nm, ink)
        bd = button(k, nm, bx, by, note, colour='#ff3b2a', group='Switches')
        bd['verified'] = False
        c.append(bd)
    save(img, 'xpressor500.jpg')
    return dict(id='elysia.xpressor500', name='elysia xpressor 500', manufacturer='elysia', formFactor='500 series, 1 slot', slots500=1,
                kind='compressor', category='mixing', w=W, h=H, image='xpressor500.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia, rozmístění orientační – z fotky se nečte.',
                sources=[XP_SRC],
                openQuestions=['Manuál v1.0 neuvádí číselné rozsahy ani potisk stupnic (Threshold, Attack, Release, Ratio, SCF, GR Limit, Gain, Mix) – ukládá se poloha.',
                               'Typ ovladače u Auto Fast a Log Rel manuál výslovně neuvádí (u Warm a Hit It! jde o tlačítka) – v profilu jako tlačítka, ověřit fotkou.',
                               'Rozmístění na panelu neověřeno (kresba v manuálu se nepřečetla) – pošli fotku zepředu.',
                               'GR metr a GRL LED se neukládají – jen ukazatele.'],
                controls=c)

HELP = {
 'amsneve.1073lbeq': {'source': 'manuál AMS Neve 1073LB EQ Issue 3.1, s. 5 a 8', 'controls': {
    'hpf': 'HI PASS FILTER (modrý vnější kotouč nahoře): ořízne basy pod 50, 80, 160 nebo 300 Hz strmostí 18 dB/okt. Modrá barva značí, že nesouvisí s knobem uprostřed (HF).',
    'hf_gain': 'HI FREQ CUT/BOOST (vnitřní knob nahoře): plynulý výškový shelving ±16 dB na pevném kmitočtu 12 kHz.',
    'mid_freq': 'MID FREQ SELECT (vnější kotouč uprostřed): střed pásma 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz.',
    'mid_gain': 'MID FREQ CUT/BOOST (vnitřní knob uprostřed): plynulý zdvih/útlum středu ±18 dB, pevné Q.',
    'lf_freq': 'LOW FREQ SELECT (vnější kotouč dole): kmitočet basového shelvingu 35, 60, 110 nebo 220 Hz.',
    'lf_gain': 'LOW FREQ CUT/BOOST (vnitřní knob dole): plynulý basový shelving ±16 dB.',
    'eq': 'EQ IN/OUT: zapne EQ do cesty (LED vedle svítí zeleně), nebo ho obejde (LED nesvítí). Tip: přepínej pro porovnání s/bez EQ.',
 }},
 'elysia.xpressor500': {'source': 'manuál elysia xpressor 500 v1.0, s. 4–11', 'controls': {
    'threshold': 'THRESHOLD: práh komprese – nad touto úrovní začne kompresor zeslabovat. Níž = víc komprese.',
    'attack': 'ATTACK: náběh – čas, za který kompresor dosáhne 10 dB zeslabení. Pomalejší propustí transienty.',
    'release': 'RELEASE: doběh – jak rychle se kompresor po poklesu signálu pod práh vrátí na jednotkový zisk.',
    'ratio': 'RATIO: poměr komprese od 1:1 přes 1:∞ až po záporné poměry – specialita xpressoru (podrobně manuál s. 10).',
    'scf': 'SCF (Sidechain Filter): laditelný low-cut v sidechainu – kompresor pak méně reaguje na basy, méně pumpuje.',
    'grl': 'GR LIMIT: omezí maximální zeslabení (řídicí napětí). Když svítí GRL LED, je limit dosažen. Funkce je vždy zapnutá.',
    'gain': 'GAIN: make-up zisk – dorovná hlasitost ztracenou kompresí.',
    'mix': 'MIX: poměr suchého a komprimovaného signálu – paralelní komprese přímo v modulu.',
    'autofast': 'AUTO FAST: při rychlých a hlasitých špičkách automaticky zkrátí attack, jinak platí nastavený attack.',
    'logrel': 'LOG REL: doběh po logaritmické křivce místo lineární – přirozenější návrat.',
    'warm': 'WARM: druhá zvuková barva – změní spektrum, harmonické a reakci na transienty (měkčí).',
    'hitit': 'HIT IT!: zapne kompresor (LED svítí), nebo ho obejde hardwarovým bypassem. GR metr ukazuje i v bypassu.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [neve1073lbeq(), xpressor500()]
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
