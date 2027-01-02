# Vlastni kresba panelu + profil (beh 2. 1. 2027, 02:16 UTC = 03:16 Praha): Manley Massive Passive (standardni verze).
# Hodnoty VYHRADNE podle:
#  - Manley "Owner's Manual – Massive Passive Stereo Tube Equalizer", rev Nov 2020 (c) 2020 Manley Laboratories,
#    front panel s. 5-6 (Power, EQ IN, Gain Trims, Low Pass, High Pass; na pasmo Boost/Out/Cut, Shelf/Bell, Gain,
#    Bandwidth, Frequency), tipy s. 8; kopie u prodejce kmraudio.com/cdn/shop/files/Manley_Massive_Passive_Manual_2020.pdf
#  - oficialni stranka manley.com/pro/msmp (seznam kmitoctu kazdeho pasma, filtry, Gain Trim, 3U)
# Mastering verze ma jine filtry, krokovane Gain a trim -> NENI v tomto profilu (openQuestions).
# Rozmisteni neovereno -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'kmraudio.com/cdn/shop/files/Manley_Massive_Passive_Manual_2020.pdf'
URL_WEB = 'manley.com/pro/msmp'
SRC_MAN = ('Manley – „Owner\'s Manual, Massive Passive Stereo Tube Equalizer“, rev Nov 2020 (© 2020 Manley Laboratories, Inc.), přední panel s. 5–6, poznámky k použití s. 8, oficiální manuál, kopie u prodejce ' +
           URL_MAN + ' (čteno 2. 1. 2027)')
SRC_WEB = 'Manley Laboratories – oficiální stránka produktu Massive Passive, seznam kmitočtů pásem, filtry, Gain Trim, rozměr 3U: ' + URL_WEB + ' (čteno 2. 1. 2027)'

BANDS = [  # (klic, nazev, kmitocty ze stranky manley.com, typ selfu dle manualu s. 6)
    ('b1', 'Low', ['22 Hz', '33 Hz', '47 Hz', '68 Hz', '100 Hz', '150 Hz', '220 Hz', '330 Hz', '470 Hz', '680 Hz', '1 kHz'], 'Low Shelf'),
    ('b2', 'Low Mid', ['82 Hz', '120 Hz', '180 Hz', '270 Hz', '390 Hz', '560 Hz', '820 Hz', '1.2 kHz', '1.8 kHz', '2.7 kHz', '3.9 kHz'], 'Low Shelf'),
    ('b3', 'High Mid', ['220 Hz', '330 Hz', '470 Hz', '680 Hz', '1 kHz', '1.5 kHz', '2.2 kHz', '3.3 kHz', '4.7 kHz', '6.8 kHz', '10 kHz'], 'High Shelf'),
    ('b4', 'High', ['560 Hz', '820 Hz', '1.2 kHz', '1.8 kHz', '2.7 kHz', '3.9 kHz', '5.6 kHz', '8.2 kHz', '12 kHz', '16 kHz', '27 kHz'], 'High Shelf'),
]
HPF = ['Off', '22 Hz', '39 Hz', '68 Hz', '120 Hz', '220 Hz']
LPF = ['Off', '18 kHz', '12 kHz', '9 kHz', '7.5 kHz', '6 kHz']


class Panel3U(Panel2U):
    ROWS = (210, 470)

    def __init__(self, title, col=(38, 44, 60), ink=(235, 235, 235)):
        self.W, self.H = 2400, 663
        self.ink = ink
        self.img = Image.new('RGB', (self.W, self.H), col); self.d = ImageDraw.Draw(self.img)
        rack_holes(self.d, self.W, self.H, (10, 10, 10), (110, 110, 110))
        text_c(self.d, (self.W / 2, 50), title, font(26), ink)
        self.c = []


def msmp():
    p = Panel3U('MANLEY  MASSIVE PASSIVE  STEREO EQUALIZER')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (140, y), 'CH %d' % ch, font(14), p.ink)
        p.st(k + 'hpf', 'High Pass', g, 230, y, HPF, 'HIGH PASS: Off, 22, 39, 68, 120, 220 Hz, 18 dB/okt. (manley.com; manuál s. 5). Pořadí poloh na panelu neověřeno.')
        for bi, (b, nm, fr, shelf) in enumerate(BANDS):
            x = 350 + bi * 445; kb = k + b + '_'
            p.sw(kb + 'mode', 'Boost/Out/Cut', g, x, y, ['Boost', 'Out', 'Cut'], 'BOOST / OUT / CUT (%s): u každého pásma se volí zdvih nebo útlum, Out = pásmo napevno vyřazené (manuál s. 6).' % nm)
            p.sw(kb + 'shape', 'Shelf/Bell', g, x + 75, y, ['Shelf', 'Bell'], 'SHELF / BELL (%s): %s nebo zvon (manuál s. 6).' % (nm, shelf))
            p.kn(kb + 'gain', 'Gain', g, x + 165, y, 'GAIN (%s): plynule, vlevo = rovně, max. 20 dB zdvihu nebo útlumu podle Boost/Cut; dosažitelné maximum závisí na Bandwidth (manuál s. 6).' % nm, 'Flat', '20 dB')
            p.kn(kb + 'bw', 'Bandwidth', g, x + 265, y, 'BANDWIDTH (%s): vlevo = široce; u zvonu Q cca 1 (%s) až 2,5–3, u šelfu mění tvar (manuál s. 6–7). Čísla stupnice neuvedena.' % (nm, '1' if b == 'b1' else '1,5'), 'Wide', 'Narrow')
            p.st(kb + 'freq', 'Frequency', g, x + 375, y, fr, 'FREQUENCY (%s): 11 poloh %s – %s (manley.com). U šelfu je to bod poloviny zdvihu (10 dB), ne −3 dB (manuál s. 6).' % (nm, fr[0], fr[-1]))
        p.st(k + 'lpf', 'Low Pass', g, 2145, y, LPF, 'LOW PASS: Off, 18, 12, 9, 7,5, 6 kHz (manley.com; manuál s. 5). Pořadí poloh na panelu neověřeno.')
        p.kn(k + 'trim', 'Gain Trim', g, 2230, y, 'GAIN TRIM: výstupní zisk −6 až +4 dB (manuál s. 5; manley.com).', '-6 dB', '+4 dB', '0')
        p.sw(k + 'eq_in', 'EQ In', g, 2305, y, ['Out', 'In'], 'EQ IN: tlačítko svítí modře, když je EQ zapnutý včetně filtrů a Gain Trim; nesvítí = elektronky mimo cestu, vstupní zesilovač a výstupní transformátor zůstávají (manuál s. 5).')
    save(p.img, 'manley_massive_passive.jpg')
    return dict(id='manley.massivepassive', name='Manley Massive Passive', manufacturer='Manley Laboratories', formFactor='19" 3U', kind='eq', category='mixing',
                w=p.W, h=p.H, image='manley_massive_passive.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual (rev Nov 2020) a stránky manley.com, rozmístění orientační – z fotky se nečte. Vypínač a modré LED se neukládají.',
                sources=[SRC_MAN, SRC_WEB],
                openQuestions=['Rozmístění ovladačů (pořadí pásem, umístění filtrů a Gain Trim) neověřeno – pošli fotku zepředu.',
                               'Jen standardní verze. Mastering verze má jiné filtry (HP 12–39 Hz, LP 15–52 kHz), Gain po krocích max. 11 dB a trim ±2,5 dB – případně samostatný profil.',
                               'Manuál s. 6 píše, že šelf mají dvě spodní (Low Shelf) a dvě horní pásma (High Shelf), jinde „každé ze 4 pásem“ – uloženo Shelf/Bell u všech.',
                               'Pořadí poloh filtrů na panelu a směr Bandwidth (vpravo = úzce) odvozen z popisu „CCW = WIDE“; čísla stupnic Gain a Bandwidth neuvedena.',
                               'FAQ na manley.com zmiňuje nastavování „gain trimmer“ šroubovákem – není jisté, zda je Gain Trim knoflík na panelu.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'hpf'] = 'High Pass' + s + ': horní propust Off / 22 / 39 / 68 / 120 / 220 Hz, strmost 18 dB/okt. Odřízne rumble a nepotřebné sub-basy.'
    H[k + 'lpf'] = 'Low Pass' + s + ': dolní propust Off / 18 / 12 / 9 / 7,5 / 6 kHz. Zkrotí ostré výšky a šum.'
    H[k + 'trim'] = 'Gain Trim' + s + ': výstupní zisk −6 až +4 dB – srovná hlasitost po ekvalizaci (pro férové porovnání s EQ In vypnutým).'
    H[k + 'eq_in'] = 'EQ In' + s + ': svítí modře = EQ zapnutý (i filtry a Gain Trim). Zhasnuto = bypass, elektronky mimo cestu. Po zapnutí přístroje je asi 20 s v bypassu (nahřívání).'
    for b, nm, fr, shelf in BANDS:
        kb = k + b + '_'; t = ' – pásmo ' + nm + s
        H[kb + 'mode'] = 'Boost / Out / Cut' + t + ': musíš zvolit zdvih nebo útlum (Gain sám je jen „kolik“). Out pásmo úplně vyřadí. Manuál: obvykle je lepší začít ubíráním než přidáváním.'
        H[kb + 'shape'] = 'Shelf / Bell' + t + ': ' + shelf + ' nebo zvon. U šelfu je kmitočet bod poloviny zdvihu (10 dB), ne −3 dB.'
        H[kb + 'gain'] = 'Gain' + t + ': plynule od rovně (úplně vlevo) až do 20 dB podle Boost/Cut. Maximum záleží na Bandwidth: šelf 20 dB při Bandwidth vlevo (~12 dB vpravo), zvon 20 dB při Bandwidth vpravo (~6 dB vlevo). Manuál: nespoléhej, že číslo na knobu „znamená“, co čekáš – poslouchej.'
        H[kb + 'bw'] = 'Bandwidth' + t + ': vlevo široce, vpravo úzce (zvon Q zhruba %s až 2,5–3). U šelfu mění tvar křivky; manuál radí začít uprostřed (mezi 11. a 1. hodinou).' % ('1' if b == 'b1' else '1,5')
        H[kb + 'freq'] = 'Frequency' + t + ': 11 poloh ' + ', '.join(fr) + '. Pásma se překrývají – pro výrazný zásah manuál radí několik pásem přidat a několik ubrat.'
HELP = {'manley.massivepassive': {'source': 'Manley Massive Passive Owner\'s Manual rev Nov 2020, s. 5–8 (' + URL_MAN + '); kmitočty manley.com/pro/msmp', 'controls': H}}
DB_NEW = [
    {'id': 'manley.massivepassive', 'manufacturer': 'Manley', 'model': 'Massive Passive', 'kind': 'eq', 'format': '19" 3U',
     'status': 'profil manley.massivepassive hotový – běh 2. 1. 2027 03:16 (jen ruční zadání, rozmístění neověřené, standardní verze)',
     'manual': 'Manley Massive Passive Owner\'s Manual rev Nov 2020, kopie u prodejce ' + URL_MAN + '; ' + URL_WEB,
     'note': 'stereo elektronkový pasivní EQ, 4 pásma × 11 kmitočtů, HP/LP filtry, Gain Trim, 48 ovladačů. Mastering verze zatím ne.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [msmp()]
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
        ids_c = [x['id'] for x in p['controls']]
        miss = [x for x in ids_c if x not in h]
        extra = [x for x in h if x not in ids_c]
        dup = len(ids_c) - len(set(ids_c))
        print(p['id'], len(ids_c), 'bez napovedy:', miss, 'navic:', extra, 'dup:', dup)
