# Vlastni kresba panelu + profil (beh 2. 1. 2027, 16:16 UTC = 17:16 Praha): Manley Stereo ELOP (starsi, bez "+"),
#   verze 9/2000 - 2016 (MELOPB566 a vys) - se sidechain filtrem misto "balance".
# Hodnoty VYHRADNE podle "THE ELOP OWNERS MANUAL" (obalka "TUBES RULE 3.31.11cd"), s. 4, 6-8, 13-14,
#   kopie: barryrudolph.com/recall/manuals/manley_melopb.pdf, a oficialni legacy stranky manley.com/legacy/melopb.
# Poradi zleva doprava ani rozdeleni na kanal/spolecne z textu nejde -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02j.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'barryrudolph.com/recall/manuals/manley_melopb.pdf'
URL_WEB = 'manley.com/legacy/melopb'
SRC_MAN = ('Manley – „THE ELOP OWNERS MANUAL“ (obálka „TUBES RULE 3.31.11cd“), s. 4 (přední panel), 6–8 (provoz), 13 (specifikace), 14 (šablona), '
           'kopie: ' + URL_MAN + ' (čteno 2. 1. 2027)')
SRC_WEB = ('Manley Laboratories – oficiální legacy stránka Stereo ELOP: ' + URL_WEB + ' (sériová čísla verzí, sidechain filtr 100/200 Hz/OUT od 10/2000, '
           'specifikace; čteno 2. 1. 2027)')

SC = ['Flat', '100 Hz', '200 Hz']


def elop():
    p = Panel2U('MANLEY  STEREO  ELOP')
    for ch, y, nm in ((1, p.ROWS[0], 'Left'), (2, p.ROWS[1], 'Right')):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (90, y), nm.upper(), font(14), p.ink)
        p.kn(k + 'gain', 'Gain', g, 520, y, 'GAIN: zisk/make-up, plynule; jednotkový zisk asi na 7. značce = 1 hodina (s. 4), max. zisk 15 dB (s. 13).', 'min', 'max', '1:00 = unity')
        p.sw(k + 'in', 'In/Bypass', g, 700, y, ['Bypass', 'In'], 'IN / BYPASS: In = limiter aktivní; Bypass = elektronkový stupeň dál v cestě s jednotkovým ziskem (s. 4).')
        p.kn(k + 'reduction', 'Reduction', g, 880, y, 'REDUCTION: míra limitace („threshold“), ve směru hodin víc (s. 4); max. stažení 22 dB (s. 13). Stupnice bez dB.', 'min', 'max')
        p.st(k + 'sc', 'Sidechain Filter', g, 1100, y, SC, 'SIDECHAIN FILTER: limituje jen kmitočty nad zvoleným (s. 4); šablona s. 14 „FLAT S.C.“ / „100 HZ“ / „200“; manley.com: 100 Hz, 200 Hz nebo OUT. Na kanál podle šablony (2 sady) – neověřeno.')
        p.sw(k + 'meter', 'Meter Select', g, 1300, y, ['Reduction', 'Output'], 'METER SELECT: VU ukazuje stažení zisku (REDUCTION) nebo výstup (OUTPUT) (s. 4). Na kanál neověřeno.')
    p.sw('link', 'Stereo Link', 'Global', 1600, p.ROWS[0], ['Normal', 'Stereo Link'], 'STEREO LINK / NORMAL: páčka nahoru = STEREO LINK (s. 4).')
    save(p.img, 'manley_elop.jpg')
    return dict(id='manley.elop', name='Manley Stereo ELOP', manufacturer='Manley Laboratories', formFactor='19" 2U',
                kind='compressor', category='mixing', w=p.W, h=p.H, image='manley_elop.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Starší ELOP bez „+“ ve verzi 9/2000–2016 (MELOPB566 a výš) se sidechain filtrem; ovladače podle THE ELOP OWNERS MANUAL s. 4, 14, rozmístění orientační – z fotky se nečte. Vypínač a VU měřidla se neukládají.',
                sources=[SRC_MAN, SRC_WEB],
                openQuestions=['Rozmístění ovladačů neověřeno – pošli fotku zepředu.',
                               'Text manuálu neříká, které ovladače jsou na kanál a které společné; Gain, Reduction, In/Bypass, Sidechain Filter a Meter Select jsou podle šablony (2 sady) dány na kanál.',
                               'Verze 1994–2000 (MANELOP020–318, MELOPB319–564) místo sidechain filtru mají STEREO ADJUST (vyvážení v režimu Link) – tenhle profil je pro MELOPB566 a výš.',
                               'Attack (10 ms při 6 dB GR) a release (2,5 s) jsou pevné, ratio manuál neuvádí číslem (roste s hloubkou stažení) – nic z toho se nenastavuje.',
                               'Přesné názvy poloh sidechain filtru: manuál „FLAT S.C.“ / „100 HZ“ / „200“, web „OUT“ / 100 / 200 Hz.'],
                controls=p.c)


H = {}
for ch, nm in ((1, 'levý'), (2, 'pravý')):
    k = 'ch%d_' % ch; s = ' (kanál %d, %s)' % (ch, nm)
    H[k + 'gain'] = 'Gain' + s + ': výstupní zisk (make-up), případně úroveň do záznamu. Jednotkový zisk je asi na 7. značce (1 hodina), max. +15 dB. Postup z manuálu: nejdřív Reduction na požadované stažení, pak Gain na úroveň – „nastav a zapomeň“.'
    H[k + 'in'] = 'In / Bypass' + s + ': In = limiter pracuje. Bypass = bez limitace, ale signál pořád jde přes elektronku s jednotkovým ziskem (není to tvrdý bypass). Hodí se k porovnání.'
    H[k + 'reduction'] = 'Reduction' + s + ': kolik se limituje (vlastně threshold). Doprava víc, doleva MIN; max. asi 22 dB stažení. Attack (10 ms) a release (2,5 s) jsou pevné a poměr roste s hloubkou stažení. Tip z manuálu: často stačí, když se ručka GR skoro nehýbe.'
    H[k + 'sc'] = 'Sidechain Filter' + s + ': horní propust jen v postranním řetězci – Flat, 100 Hz nebo 200 Hz. Limituje se pak jen podle kmitočtů nad zvoleným, basy kompresi tolik neřídí; zvuk samotný se nefiltruje.'
    H[k + 'meter'] = 'Meter Select' + s + ': co ukazuje VU – REDUCTION = stažení zisku v dB, OUTPUT = výstupní úroveň (VU). Manuál radí nespoléhat na shodu VU a špičkových měřidel a pracovat hlavně v režimu Reduction.'
H['link'] = 'Stereo Link: páčka nahoru = STEREO LINK, oba kanály stahují stejně (stereo stopy); dole NORMAL = kanály samostatně. Po přepnutí do Linku se práh a výstup mírně změní – nejdřív se „trefit“ v Normal, pak Link.'
HELP = {'manley.elop': {'source': 'THE ELOP OWNERS MANUAL (3.31.11cd), s. 4, 6–8, 11, 13–14 (' + URL_MAN + '); ' + URL_WEB, 'controls': H}}
DB_NEW = [
    {'id': 'manley.elop', 'manufacturer': 'Manley', 'model': 'Stereo ELOP (bez +, 2000–2016)', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.elop hotový – běh 2. 1. 2027 17:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'THE ELOP OWNERS MANUAL (3.31.11cd), ' + URL_MAN + '; ' + URL_WEB,
     'note': '11 ovladačů; verze MELOPB566+ se sidechain filtrem; starší kusy (do MELOPB564) mají místo filtru STEREO ADJUST – zatím bez profilu. Attack/release pevné.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [elop()]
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
        print(p['id'], len(ids_c), 'bez napovedy:', [x for x in ids_c if x not in h], 'navic:', [x for x in h if x not in ids_c], 'dup:', len(ids_c) - len(set(ids_c)))
