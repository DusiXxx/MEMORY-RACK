# Vlastni kresba panelu + profil (beh 2. 1. 2027, 06:16 UTC = 07:16 Praha): Manley SLAM! (Stereo Limiter And Micpre).
# Hodnoty VYHRADNE podle:
#  - Manley "OWNER'S MANUAL – MANLEY SLAM! Stereo Limiter And Micpre", rev4/21/11ts - 7/29/22cd, oficialni web Manley:
#    manley.com/s/MSLAM_manual-2012-v2.pdf – front panel s. 8-10, VU s. 12, tipy s. 4, 15-16, kalibrace s. 18-20, specifikace s. 24
# Rozmisteni neovereno (poradi zleva doprava manual neuvadi) -> layoutVerified=False, verified=False, fotka kresbu necte.
# Mastering verze (rotacni prepinace misto potenciometru, jine ratio) zatim NE.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'manley.com/s/MSLAM_manual-2012-v2.pdf'
SRC_MAN = ('Manley – „OWNER\'S MANUAL – MANLEY SLAM! Stereo Limiter And Micpre“, rev4/21/11ts – 7/29/22cd, přední panel s. 8–10, VU s. 12, tipy s. 4 a 15–16, '
           'kalibrace s. 18–20, specifikace s. 24, oficiální manuál: ' + URL_MAN + ' (čteno 2. 1. 2027)')

SOURCE = ['Line', 'DI', 'Mic', 'Mic ø', 'Mic 100 Hz']
SC = ['Flat', '100', '200']
ATT = ['VF', 'F', 'M']


def slam():
    p = Panel2U('MANLEY  SLAM!')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (90, y), 'CH %d' % ch, font(14), p.ink)
        p.st(k + 'source', 'Source', g, 300, y, SOURCE, 'SOURCE (Input Selector): Line / DI / Mic / Mic ø (otočená polarita) / Mic 100 Hz (filtr pod 100 Hz) (s. 8). Typ ovladače a pořadí poloh na panelu manuál neuvádí. Fantom je vzadu.')
        p.kn(k + 'input', 'Input', g, 440, y, 'INPUT: první ovladač hlasitosti; Mic a DI asi 60 dB rozsahu, Line −20 až +20, u Line obvykle 12 h (s. 8, 18).', 'min', 'max', '12:00')
        p.kn(k + 'opto', 'Opto', g, 620, y, 'OPTO (ELOP) LIMITER: práh; úplně ve směru hodin (+26) = vypnuto, proti směru víc limitace; 9 h ≈ 4 dB stažení (s. 8, 19).', 'more', '+26 = out')
        p.st(k + 'sc_hz', 'SC Hz', g, 760, y, SC, 'SC HZ: filtr postranního řetězce jen pro Opto – Flat / 100 / 200 Hz; 200 navíc zvedá asi 4 dB na 6 kHz (de-ess) (s. 8). Typ ovladače neuveden.')
        p.kn(k + 'fet', 'FET', g, 940, y, 'FET LIMITER: práh FET limiteru; začíná se úplně ve směru hodin, kalibrace 9 h (s. 4, 8, 19). Stupnice v manuálu neuvedena.', 'more', 'min')
        p.st(k + 'attack', 'Attack', g, 1080, y, ATT, 'ATTACK (FET): VF 0,1 ms, F 1 ms, M 10 ms (s. 8).')
        p.kn(k + 'release', 'Release', g, 1220, y, 'RELEASE (FET): přepínač s 11 polohami od 2 s (nejpomalejší) po 10 ms (nejrychlejší), na stejném přepínači i CLIP (s. 9). Mezipolohy manuál nevypisuje – ukládá se jako natočení.', '2 s', '10 ms')
        p.kn(k + 'output', 'Output', g, 1400, y, 'OUTPUT: poslední ovladač hlasitosti, asi −20 až +20 dB, jednotkový zisk kolem 12 h (s. 8).', '-20 dB', '+20 dB', 'unity')
        p.sw(k + 'limit', 'Limit', g, 1560, y, ['Off', 'Limit'], 'LIMIT: tlačítko zapne oba limitery a OUTPUT, svítí modře; vypnuto není tvrdý bypass (s. 9).')
    y1, y2 = p.ROWS
    g = 'Global'
    p.sw('stereo_link', 'Stereo Link', g, 1760, y1, ['Stereo Link', 'Dual Mono', 'Both & Ext'], 'STEREO LINK: nahoře Stereo Link, uprostřed Dual Mono, dole Both & Ext; CLIP se nelinkuje (s. 9).')
    p.sw('led', 'LED', g, 1760, y2, ['GR', 'Peak'], 'LED: nahoře GR, uprostřed Peak; dolní poloha je pružinová (Mode & Reset) a neukládá se (s. 9–10).')
    p.sw('vu_select', 'VU', g, 2000, y1, ['I/P', 'O/P', 'GR'], 'VU: co ukazují VU měřidla – vstup, výstup, stažení (s. 9, 12).')
    p.sw('vu_att', 'VU Attenuate', g, 2000, y2, ['0', '-3 dB', '-6 dB'], 'VU ATTENUATE: 0 (kalibrováno na +4 dBu) / −3 dB / −6 dB, v režimu GR bez vlivu (s. 9, 12).')
    save(p.img, 'manley_slam.jpg')
    return dict(id='manley.slam', name='Manley SLAM!', manufacturer='Manley Laboratories', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='manley_slam.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual SLAM! (rev4/21/11 – 7/29/22), rozmístění orientační – z fotky se nečte. Vypínač, trimr LED, VU a LED měřidla se neukládají.',
                sources=[SRC_MAN],
                openQuestions=['Rozmístění ovladačů neověřeno (manuál neuvádí pořadí zleva doprava) – pošli fotku zepředu.',
                               'Ovladače kanálů jsou podle manuálu „L&R“ – zdvojení po kanálech odvozené.',
                               'RELEASE má 11 poloh (2 s … 10 ms) + CLIP, mezipolohy a směr stupnice manuál nevypisuje; uloženo jako natočení knobu.',
                               'Typ ovladače SOURCE a SC HZ neuveden (uloženo jako otočný přepínač), pořadí poloh SOURCE na panelu neověřeno.',
                               'VU a VU Attenuate: manuál píše „dva přepínače pro VU“ – není jasné, zda jsou společné, nebo na kanál.',
                               'Jen standardní verze. Mastering verze (rotační přepínače, Opto ratio 10:1–2:1/Auto HF, hard-wire bypass) zatím ne.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'source'] = 'Source' + s + ': vstup – Line (+4 dBu, s Input naplno i −10 dBV), DI (nástroj přes mic předzesilovač), Mic (60 dB zisku, dalších 20 dB Outputem), Mic ø (otočená polarita), Mic 100 Hz (ořízne basy pod 100 Hz). Fantom 48 V je vzadu a platí jen v polohách Mic – zapínej jen když je potřeba.'
    H[k + 'input'] = 'Input' + s + ': první hlasitost (zisk). U Mic a DI asi 60 dB rozsahu – začni stažený; u Line −20 až +20, normálně 12 h. Nastav jako první: VU na I/P, Attenuate 0, a Input na 0 VU.'
    H[k + 'opto'] = 'Opto' + s + ': práh ELOP opto limiteru. Úplně doprava (+26) = bez limitace, doleva víc. 9 h ≈ 4 dB stažení. Na zpěv Opto obvykle s filtrem SC 100 (200, když syčí „s“). Většina lidí chce do 6 dB, na mix 2–6 dB.'
    H[k + 'sc_hz'] = 'SC Hz' + s + ': filtr v postranním řetězci Opto limiteru – Flat vypnuto, 100 / 200 = basy pod kmitočtem řídí kompresi méně (nepumpuje). 200 navíc zdůrazní výšky kolem 6 kHz → zkrotí výšky a trochu de-essuje. Na FET nepůsobí.'
    H[k + 'fet'] = 'FET' + s + ': práh rychlého FET limiteru (za Opto). Začni úplně doprava a stahuj, dokud nelimituje tolik, kolik chceš. Po změně Attack ho možná musíš doladit.'
    H[k + 'attack'] = 'Attack' + s + ' (FET): VF 0,1 ms, F 1 ms, M 10 ms. VF nejlíp chytá „overy“ a zní nejčistěji, ale méně průrazně.'
    H[k + 'release'] = 'Release' + s + ' (FET): 11 poloh od 2 s (nejpomalejší) po 10 ms (nejrychlejší) + CLIP. Pomalejší než 100 ms je bezpečné, na mix 1 s až 0,1 s (0,1 s už je na hraně). 10 a 25 ms zaručeně zkreslí basy. CLIP = ořezávání, hodí se na mírně zkreslenou kytaru nebo „ztučnění“ synthu.'
    H[k + 'output'] = 'Output' + s + ': poslední hlasitost, asi −20 až +20 dB, jednotkový zisk kolem 12 h; většinou mezi 12 h a 3 h. Není to klasický make-up gain.'
    H[k + 'limit'] = 'Limit' + s + ': zapne oba limitery (Opto + FET) a Output, svítí modře. Vypnuto není tvrdý bypass – signál dál jde přes předzesilovač.'
H['stereo_link'] = 'Stereo Link: nahoře Stereo Link (oba kanály stahují stejně), uprostřed Dual Mono (každý zvlášť), dole Both & Ext. Podle manuálu na nástroje stačí Stereo Link, na vážný mastering je obvykle nejlepší Both & Ext. CLIP se nelinkuje.'
H['led'] = 'LED: co ukazuje LED měřidlo – nahoře stažení (GR), uprostřed špičky (Peak). Dolní poloha je pružinová: krátce = reset držené špičky, déle než 0,5 s = menu režimů.'
H['vu_select'] = 'VU: co ukazují VU měřidla – I/P vstup, O/P výstup, GR stažení zisku. V bypassu ručka Opto GR spadne pod nulu.'
H['vu_att'] = 'VU Attenuate: posune VU měřidla – 0 (0 VU = +4 dBu), −3 dB, −6 dB. V GR bez vlivu. Manuál doporučuje na mastering −3 dB.'
HELP = {'manley.slam': {'source': 'Manley SLAM! Owner\'s Manual rev4/21/11 – 7/29/22, s. 4, 8–10, 12, 15–19 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.slam', 'manufacturer': 'Manley', 'model': 'SLAM!', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.slam hotový – běh 2. 1. 2027 07:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley SLAM! Owner\'s Manual rev4/21/11 – 7/29/22, ' + URL_MAN,
     'note': 'stereo elektronkový Opto + FET limiter s mic předzesilovačem, 22 ovladačů. Mastering verze zatím ne.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [slam()]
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
