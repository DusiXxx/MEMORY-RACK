# Vlastni kresba panelu + profil (beh 2. 1. 2027, 08:16 UTC = 09:16 Praha): Manley Massive Passive – MASTERING verze.
# Hodnoty VYHRADNE podle Manley "Owner's Manual – Massive Passive Stereo Tube Equalizer", rev Nov 2020,
# s. 9 (Mastering Version: filtry, krokovane Gain, Gain Trim 11 poloh po 0,5 dB), s. 30 (specifikace: 44 kmitoctu 22 Hz-27 kHz,
# max. 11 dB), s. 32 (recall sablona Mastering). Kopie u prodejce kmraudio.com/cdn/shop/files/Manley_Massive_Passive_Manual_2020.pdf
# Kmitocty pasem: text je u Mastering verze neuvadi jinak, sablona s. 32 ukazuje stejne popisky jako standard -> prevzato (openQuestions).
# Rozmisteni neovereno -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_02b import Panel3U, BANDS, URL_MAN, URL_WEB, SRC_WEB

SRC_MAN = ('Manley – „Owner\'s Manual, Massive Passive Stereo Tube Equalizer“, rev Nov 2020 (© 2020 Manley Laboratories, Inc.), Mastering Version s. 9, '
           'specifikace Mastering s. 30, recall šablona Mastering s. 32, přední panel (společné) s. 5–6, oficiální manuál, kopie u prodejce ' + URL_MAN + ' (čteno 2. 1. 2027)')
HPF = ['Off', '12 Hz', '16 Hz', '23 Hz', '30 Hz', '39 Hz']
LPF = ['Off', '52 kHz', '40 kHz', '27 kHz', '20 kHz', '15 kHz']
TRIM = ['-2.5 dB', '-2 dB', '-1.5 dB', '-1 dB', '-0.5 dB', '0 dB', '+0.5 dB', '+1 dB', '+1.5 dB', '+2 dB', '+2.5 dB']


def msmp_m():
    p = Panel3U('MANLEY  MASSIVE PASSIVE  MASTERING VERSION')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (140, y), 'CH %d' % ch, font(14), p.ink)
        p.st(k + 'hpf', 'High Pass', g, 230, y, HPF, 'HIGH PASS (Mastering): OFF, 12, 16, 23, 30, 39 Hz, obvykle 18 dB/okt. (manuál s. 9). Pořadí poloh na panelu neověřeno.')
        for bi, (b, nm, fr, shelf) in enumerate(BANDS):
            x = 350 + bi * 445; kb = k + b + '_'
            p.sw(kb + 'mode', 'Boost/Out/Cut', g, x, y, ['Boost', 'Out', 'Cut'], 'BOOST / OUT / CUT (%s): zdvih nebo útlum, Out = pásmo vyřazené (manuál s. 6).' % nm)
            p.sw(kb + 'shape', 'Shelf/Bell', g, x + 75, y, ['Shelf', 'Bell'], 'SHELF / BELL (%s): %s nebo zvon (manuál s. 6).' % (nm, shelf))
            p.kn(kb + 'gain', 'Gain', g, x + 165, y, 'GAIN (%s, Mastering): knob s mechanickými aretacemi na stejném potenciometru, max. 11 dB zdvihu nebo útlumu; velikost kroku závisí na Bandwidth (manuál s. 9, 30). Počet kroků jasně neuveden – ukládá se natočení.' % nm, 'Flat', '11 dB')
            p.kn(kb + 'bw', 'Bandwidth', g, x + 265, y, 'BANDWIDTH (%s): vlevo = široce; nominální Q 1,5–3 (manuál s. 6–7, 30). Čísla stupnice neuvedena.' % nm, 'Wide', 'Narrow')
            p.st(kb + 'freq', 'Frequency', g, x + 375, y, fr, 'FREQUENCY (%s): 11 poloh %s – %s; u Mastering verze text kmitočty nemění, šablona s. 32 má stejné popisky (manuál s. 30, 32; manley.com).' % (nm, fr[0], fr[-1]))
        p.st(k + 'lpf', 'Low Pass', g, 2145, y, LPF, 'LOW PASS (Mastering): OFF, 52K, 40K, 27K, 20K, 15K; 52K strmější (manuál s. 9). Pořadí poloh na panelu neověřeno.')
        p.st(k + 'trim', 'Gain Trim', g, 2230, y, TRIM, 'GAIN TRIM (Mastering): 11polohový přepínač Grayhill po 0,5 dB, −2,5 až +2,5 dB (manuál s. 9).')
        p.sw(k + 'eq_in', 'EQ In', g, 2305, y, ['Out', 'In'], 'EQ IN: tlačítko; bypass vyřadí EQ i elektronky, ale není hardwire (manuál s. 4, 30).')
    save(p.img, 'manley_massive_passive_mastering.jpg')
    return dict(id='manley.massivepassive.mastering', name='Manley Massive Passive Mastering', manufacturer='Manley Laboratories', formFactor='19" 3U', kind='eq', category='mastering',
                w=p.W, h=p.H, image='manley_massive_passive_mastering.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual (rev Nov 2020), kapitola Mastering Version, rozmístění orientační – z fotky se nečte. Vypínač a modré LED se neukládají.',
                sources=[SRC_MAN, SRC_WEB],
                openQuestions=['Rozmístění ovladačů neověřeno – pošli fotku zepředu.',
                               'Kmitočty pásem převzaty ze standardní verze (text Mastering verze změnu neuvádí, recall šablona s. 32 má stejné popisky) – ověřit na panelu.',
                               'Gain pásem je s aretacemi, manuál zmiňuje „16 kroků“ v useknuté větě a velikost kroku závislou na Bandwidth – uloženo jako natočení Flat–11 dB.',
                               'Strmost filtrů: manuál s. 9 píše jednou 18 dB/okt. (52K 30 dB/okt.), jinde „36 dB/oct“ – rozpor.',
                               'Pořadí poloh HP/LP a směr Gain Trim na panelu neověřeny.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'hpf'] = 'High Pass' + s + ' (Mastering): Off / 12 / 16 / 23 / 30 / 39 Hz – níž než u standardní verze, jen na odříznutí sub-basů a rumble, aby mix neztratil spodek.'
    H[k + 'lpf'] = 'Low Pass' + s + ' (Mastering): Off / 52 / 40 / 27 / 20 / 15 kHz – výš než u standardní verze, jemné zkrocení nejvyšších výšek. 52K je strmější.'
    H[k + 'trim'] = 'Gain Trim' + s + ' (Mastering): přepínač po 0,5 dB od −2,5 do +2,5 dB – opakovatelně srovná hlasitost po ekvalizaci (pro férové porovnání s bypassem).'
    H[k + 'eq_in'] = 'EQ In' + s + ': svítí = EQ zapnutý. Bypass vyřadí EQ i elektronky (není hardwire). Po zapnutí přístroje je asi 20 s v bypassu.'
    for b, nm, fr, shelf in BANDS:
        kb = k + b + '_'; t = ' – pásmo ' + nm + s
        H[kb + 'mode'] = 'Boost / Out / Cut' + t + ': musíš zvolit zdvih nebo útlum (Gain je jen „kolik“). Out pásmo úplně vyřadí. Manuál: obvykle je lepší začít ubíráním.'
        H[kb + 'shape'] = 'Shelf / Bell' + t + ': ' + shelf + ' nebo zvon. U šelfu je kmitočet bod poloviny zdvihu, ne −3 dB.'
        H[kb + 'gain'] = 'Gain' + t + ' (Mastering): knob s aretacemi (opakovatelné kroky), max. 11 dB zdvihu nebo útlumu podle Boost/Cut. Nejširší zvon dá max. 6 dB, nejužší šelf 12 dB. Velikost kroku závisí na Bandwidth.'
        H[kb + 'bw'] = 'Bandwidth' + t + ': vlevo široce, vpravo úzce (Q zhruba 1,5–3). U šelfu mění tvar křivky; manuál radí začít uprostřed (mezi 11. a 1. hodinou).'
        H[kb + 'freq'] = 'Frequency' + t + ': 11 poloh ' + ', '.join(fr) + ' (podle šablony stejné jako standardní verze). Pásma se překrývají – několik pásem můžeš přidat a několik ubrat.'
HELP = {'manley.massivepassive.mastering': {'source': 'Manley Massive Passive Owner\'s Manual rev Nov 2020, s. 5–9, 30, 32 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.massivepassive.mastering', 'manufacturer': 'Manley', 'model': 'Massive Passive Mastering', 'kind': 'eq', 'format': '19" 3U',
     'status': 'profil manley.massivepassive.mastering hotový – běh 2. 1. 2027 09:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley Massive Passive Owner\'s Manual rev Nov 2020 (Mastering Version s. 9), kopie u prodejce ' + URL_MAN,
     'note': 'mastering verze: HP 12–39 Hz, LP 15–52 kHz, Gain s aretacemi max. 11 dB, Gain Trim ±2,5 dB po 0,5 dB, 48 ovladačů.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [msmp_m()]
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
