# Vlastni kresba panelu + profil (beh 2. 1. 2027, 04:16 UTC = 05:16 Praha): Manley Stereo ELOP+.
# Hodnoty VYHRADNE podle:
#  - Manley "Owner's Manual – Electro-Optical Vacuum Tube Limiter / Compressor" (ELOP+), (c) 2015 Manley Laboratories,
#    Rev. 1.5 ZF 2017, front panel s. 3-4, pouziti s. 6-8, specifikace s. 12; oficialni evropsky web Manley:
#    manley.eu.com/s/ELOP-MANUAL-REV-15_WEB.pdf
#  - oficialni stranka manley.com/pro/melpp (Gain z vodiveho plastu, 3:1 rezim, mereni)
#  - Manley CORE Reference Channel Strip Owner's Manual (c) 2014, Rev. 4.7 ZF 2018, s. 4-6, 14, kopie u prodejce adorama.com/col/productManuals/MLMCORE.pdf
# Rozmisteni neovereno (diagram v manualu je obrazek) -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02c.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'manley.eu.com/s/ELOP-MANUAL-REV-15_WEB.pdf'
URL_WEB = 'manley.com/pro/melpp'
SRC_MAN = ('Manley – „Owner\'s Manual, Electro-Optical Vacuum Tube Limiter / Compressor“ (ELOP+), © 2015 Manley Laboratories, Inc., Rev. 1.5 ZF 2017, přední panel s. 3–4, použití s. 6–8, specifikace s. 12, oficiální manuál: ' +
           URL_MAN + ' (čteno 2. 1. 2027)')
SRC_WEB = 'Manley Laboratories – oficiální stránka produktu Stereo ELOP+, popis ovladačů 1–9, režim 3:1: ' + URL_WEB + ' (čteno 2. 1. 2027)'


def elop():
    p = Panel2U('MANLEY  STEREO ELOP+')
    for ch, y, nm in ((1, p.ROWS[0], 'Left'), (2, p.ROWS[1], 'Right')):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (90, y), nm.upper(), font(14), p.ink)
        p.kn(k + 'gain', 'Gain', g, 520, y, 'GAIN: vstupní zisk kanálu, plynule (vodivý plast), jednotkový zisk asi na 7. značce = 1 hodina, max. 13 dB (manuál s. 3, 12).', 'min', 'max', '1:00 = 0 dB')
        p.kn(k + 'reduction', 'Reduction', g, 700, y, 'REDUCTION: míra limitace/komprese („threshold“), ve směru hodin víc, vlevo MIN (manuál s. 3, 11). Stupnice bez dB.', 'min', 'max')
        p.sw(k + 'hp_sc', 'HP SC', g, 1500, y, ['Off', 'On'], 'HP SC: horní propust 80 Hz v postranním řetězci – kompresi řídí jen to nad 80 Hz (interní jumper 150 Hz) (manuál s. 3).')
        p.sw(k + 'in', 'In/Bypass', g, 1620, y, ['Bypass', 'In'], 'IN / BYPASS: In svítí; Bypass = signál dál jde přes elektronky, ale s jednotkovým ziskem, bez limitace (manuál s. 3, 12).')
        p.sw(k + 'mode', 'Compress/Limit', g, 1740, y, ['Limit', 'Compress'], 'COMPRESS / LIMIT: rozsvíceno = komprese cca 3:1 (náběh 75 ms), zhasnuto = limitace cca 10:1 (náběh 15 ms), doběh 200 ms (manuál s. 3, 12).')
        p.sw(k + 'meter', 'Meter Select', g, 1860, y, ['GR', 'Output'], 'METER SELECT: rozsvíceno = VU ukazuje výstupní úroveň, zhasnuto = stažení zisku v dB (manuál s. 3–4; stránka manley.com uvádí opačně).')
    p.sw('link', 'Link', 'Global', 2100, p.ROWS[0], ['Off', 'Link'], 'LINK / STEREO: rozsvíceno = oba kanály stejné stažení zisku; ovladače kanálů dál fungují samostatně, oba kanály musí mít stejný režim Compress/Limit (manuál s. 4).')
    save(p.img, 'manley_elop_plus.jpg')
    return dict(id='manley.elopplus', name='Manley Stereo ELOP+', manufacturer='Manley Laboratories', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='manley_elop_plus.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual ELOP+ (Rev. 1.5, 2017) a stránky manley.com, rozmístění orientační – z fotky se nečte. Vypínač a VU měřidla se neukládají.',
                sources=[SRC_MAN, SRC_WEB],
                openQuestions=['Rozmístění ovladačů neověřeno (diagram v manuálu je obrázek) – pošli fotku zepředu.',
                               'METER SELECT: manuál (s. 3–4) píše rozsvíceno = výstup, stránka manley.com opačně – uloženo podle manuálu.',
                               'HP SC, In/Bypass a Compress/Limit jsou podle popisků diagramu na kanál; manuál to v textu výslovně neuvádí.',
                               'Jen ELOP+ (od 2015). Starý ELOP (1991) nemá přepínač Compress/Limit – případně samostatný profil.',
                               'Stupnice Gain a Reduction bez čísel v dB, manuál uvádí jen „7. značka = 1 hodina = jednotkový zisk“.'],
                controls=p.c)


URL_CORE = 'adorama.com/col/productManuals/MLMCORE.pdf'
SRC_CORE = ('Manley – „CORE Reference Channel Strip Owner\'s Manual“, © 2014 Manley Laboratories, Inc., Rev. 4.7 ZF 2018, přední panel s. 4–6, použití s. 6–10, specifikace s. 14, oficiální manuál, kopie u prodejce ' +
            URL_CORE + ' (čteno 2. 1. 2027)')


def core():
    p = Panel2U('MANLEY  CORE')
    y1, y2 = p.ROWS
    g = 'Preamp'   # signal tece zprava doleva (manual s. 4) -> predzesilovac vpravo
    p.kn('input_level', 'Input Level', g, 2150, y1, 'INPUT LEVEL: atenuátor (proměnný pad) pro DI, Mic i Line; vlevo = vypnuto, vpravo max. – asi 40 dB zisku mic při Gain Low, 20 dB u Line (s. 4, 10).', 'off', 'max')
    p.sw('source', 'Mic/Line', g, 2000, y2, ['Line', 'Mic'], 'MIC / LINE: volí vstup MIC XLR, nebo LINE XLR / DI jack; DI jen v poloze Line (s. 4).')
    p.sw('hpf', '120Hz HPF', g, 2100, y2, ['Off', 'On'], '120Hz: horní propust 120 Hz, 6 dB/okt., proti „pop“ (s. 4, 14).')
    p.sw('gain', 'Hi/Low Gain', g, 2200, y2, ['Low', 'High'], 'HI / LOW GAIN: High přidá 10 dB (interním jumperem 20 dB) (s. 4).')
    p.sw('phantom', '48V Phantom', g, 2300, y2, ['Off', '48V'], '48V PHANTOM: fantomové napájení mikrofonu (s. 4, 9).')
    p.sw('phase', 'Phase', g, 2300, y1, ['0', '180'], '0 / 180: otočení fáze o 180° (s. 4).')
    g = 'Compressor'
    p.kn('comp', 'Compression', g, 1500, y1, 'COMPRESSION (threshold) ELOP: ve směru hodin víc stažení, max. 16 dB GR (s. 5, 14).', 'min', 'max')
    p.kn('comp_attack', 'Attack', g, 1620, y1, 'ATTACK: 60 ms vlevo (slow), 30 ms ve 12 h, 5 ms vpravo (fast), při 6 dB komprese (s. 14).', 'slow', 'fast', '30 ms')
    p.kn('comp_release', 'Release', g, 1740, y1, 'RELEASE: 1,5 s vlevo (slow), 1 s ve 12 h, 100 ms vpravo (fast) (s. 14).', 'slow', 'fast', '1 s')
    p.sw('comp_in', 'In/Bypass', g, 1620, y2, ['Bypass', 'In'], 'IN / BYPASS: tiché vyřazení kompresoru (s. 5). Typ přepínače v manuálu neuveden.')
    g = 'EQ'
    p.kn('eq_low', 'Low', g, 900, y1, 'LOW: šelf Baxandall kolem 90 Hz, −12 až +12 dB, ve 12 h rovně (s. 5).', '-12 dB', '+12 dB', '0')
    p.kn('eq_mid', 'Mid Boost/Cut', g, 1040, y1, 'MID: zdvih/útlum asi ±10 dB (s. 5).', '-10 dB', '+10 dB', '0')
    p.kn('eq_hi', 'Hi', g, 1180, y1, 'HI: šelf Baxandall kolem 12 kHz, −12 až +12 dB, ve 12 h rovně (s. 5).', '-12 dB', '+12 dB', '0')
    p.sw('eq_mid_range', 'Freq Range', g, 960, y2, ['100Hz-1kHz', '1kHz-10kHz'], 'FREQUENCY RANGE: páčka rozsahu středů 100 Hz–1 kHz / 1–10 kHz (s. 5).')
    p.kn('eq_mid_freq', 'Frequency', g, 1100, y2, 'FREQUENCY: plynulé ladění kmitočtu středů ve zvoleném rozsahu (s. 5).', 'min', 'max')
    g = 'Limiter / Output'
    p.kn('limit', 'Limiting', g, 380, y1, 'LIMITING: práh FET limiteru, MIN = +20 dBu (LED pak hlásí přebuzení), MAX = +3,5 dBu (s. 6, 14).', 'min', 'max')
    p.kn('limit_release', 'Release', g, 500, y1, 'RELEASE (limiter): 300 ms vlevo, 150 ms ve 12 h, 2,3 ms vpravo (s. 14).', 'slow', 'fast', '150 ms')
    p.kn('output', 'Output Gain', g, 620, y1, 'OUTPUT GAIN: aktivní výstupní zisk za limiterem −6 až +4 dB, jednotkový zisk mezi ryskami kolem 12 h (s. 6).', '-6 dB', '+4 dB', 'unity')
    p.st('meter', 'Meter', 'Meter', 500, y2, ['O/P 1', 'GR', 'O/P 2'], 'METER: 3 polohy – O/P 1 (přímý výstup za kompresorem/EQ), GR (stažení kompresoru), O/P 2 (hlavní výstup) (s. 6).')
    save(p.img, 'manley_core.jpg')
    return dict(id='manley.core', name='Manley CORE', manufacturer='Manley Laboratories', formFactor='19" 2U', kind='preamp', category='tracking',
                w=p.W, h=p.H, image='manley_core.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle CORE Owner\'s Manual (Rev. 4.7, 2018), rozmístění orientační (signál teče zprava doleva) – z fotky se nečte. VU měřidlo, LED Limit a DI jack se neukládají.',
                sources=[SRC_CORE],
                openQuestions=['Rozmístění ovladačů neověřeno – pošli fotku zepředu.',
                               'Typ přepínačů (tlačítko / páčka) u Mic/Line, 120Hz, Hi/Low, 48V, Phase a Bypass manuál výslovně neuvádí.',
                               'Mic/Line: která poloha svítí, odvozeno z kalibrace („Out = LINE“).',
                               'Stupnice Frequency středů bez čísel; stupnice Compression a Limiting jen MIN–MAX.',
                               'Manuál si odporuje, zda se DI zapíná sám zasunutím jacku, nebo až v poloze Line.'],
                controls=p.c)


HC = {
    'input_level': 'Input Level: atenuátor vstupu (ne hlasitost) pro Mic, Line i DI. Vlevo vypnuto. Nejnižší šum: Input Level hodně doprava a Gain na Low.',
    'source': 'Mic / Line: volí mikrofonní XLR, nebo linkový XLR / DI jack vpředu. DI funguje jen v poloze Line. Tip z manuálu: linka do mic vstupu = saturace.',
    'hpf': '120Hz: horní propust 120 Hz, mírná (6 dB/okt.) – ubere „pop“ z dechu a rumble.',
    'gain': 'Hi / Low Gain: High přidá 10 dB (interně 20 dB). Manuál: nech na Low, High jen když nestačí Input Level naplno.',
    'phantom': '48V Phantom: napájení kondenzátorových mikrofonů. Nezapínej s mikrofonem, který fantom nechce.',
    'phase': '0 / 180: otočí fázi signálu o 180° (např. dva mikrofony na jednom zdroji).',
    'comp': 'Compression: práh ELOP opto kompresoru – doprava víc stažení (max. 16 dB). Sleduj na měřidle v poloze GR. Start: Attack a Release ve 12 h a 1–3 dB stažení, na zpěv pár dB.',
    'comp_attack': 'Attack (kompresor): 60 ms vlevo, 30 ms ve 12 h, 5 ms vpravo. Start doporučený manuálem: 12 h.',
    'comp_release': 'Release (kompresor): 1,5 s vlevo, 1 s ve 12 h, 100 ms vpravo. Start doporučený manuálem: 12 h.',
    'comp_in': 'In / Bypass: tiché vyřazení kompresoru (porovnání s/bez).',
    'eq_low': 'Low: basový šelf (Baxandall, kolem 90 Hz) ±12 dB. Ve 12 h je rovně.',
    'eq_mid': 'Mid: zdvih nebo útlum středů asi ±10 dB na kmitočtu z Frequency.',
    'eq_hi': 'Hi: výškový šelf (Baxandall, kolem 12 kHz) ±12 dB. Ve 12 h je rovně.',
    'eq_mid_range': 'Freq Range: rozsah středů 100 Hz–1 kHz, nebo 1–10 kHz.',
    'eq_mid_freq': 'Frequency: plynule naladí kmitočet středů ve zvoleném rozsahu – zdvihni Mid a „vylaď“, kde to zní.',
    'limit': 'Limiting: práh FET limiteru za EQ. MIN = +20 dBu (LED Limit pak jen hlásí přebuzení), MAX = +3,5 dBu. LED svítí, když signál přejde práh.',
    'limit_release': 'Release (limiter): 300 ms vlevo, 150 ms ve 12 h, 2,3 ms vpravo. Velmi rychlý doběh zkresluje – když to vadí, otoč doleva.',
    'output': 'Output Gain: výstupní zisk −6 až +4 dB na hlavním výstupu (O/P 2). Jednotkový zisk je mezi ryskami kolem 12 h.',
    'meter': 'Meter: co ukazuje VU – O/P 1 (přímý výstup), GR (stažení kompresoru), O/P 2 (hlavní výstup). V DAW drž špičky kolem −6 dBFS.',
}


H = {}
for ch, nm in ((1, 'levý'), (2, 'pravý')):
    k = 'ch%d_' % ch; s = ' (kanál %d, %s)' % (ch, nm)
    H[k + 'gain'] = 'Gain' + s + ': vstupní zisk (buzení) kanálu. Jednotkový zisk je zhruba na 1 hodině (7. značka), maximum +13 dB. Limitace obvykle chce trochu dorovnat zisk – porovnávej s In/Bypass.'
    H[k + 'reduction'] = 'Reduction' + s + ': kolik se limituje/komprimuje (vlastně threshold). Doprava víc stažení; kolem 20 dB už je horní mez, při velmi hlubokém stažení je slyšet zkreslení.'
    H[k + 'hp_sc'] = 'HP SC' + s + ': horní propust 80 Hz jen v postranním řetězci – kopák a basa pak „nepumpují“ celou kompresi. Zvuk samotný se nefiltruje.'
    H[k + 'in'] = 'In / Bypass' + s + ': In (svítí) = limiter aktivní. Bypass = bez limitace, ale signál pořád jde přes elektronky s jednotkovým ziskem (není to tvrdý bypass).'
    H[k + 'mode'] = 'Compress / Limit' + s + ': svítí = komprese asi 3:1 (náběh 75 ms), nesvítí = limitace asi 10:1 (náběh 15 ms); doběh vždy 200 ms, jinak se časy nastavit nedají. Při Link nastav oba kanály stejně.'
    H[k + 'meter'] = 'Meter Select' + s + ': co ukazuje VU měřidlo – svítí = výstupní úroveň, nesvítí = stažení zisku v dB (podle manuálu; web výrobce to píše obráceně). Na čistou nahrávku do digitálu sleduj raději špičkové měřidlo v DAW.'
H['link'] = 'Link / Stereo: svítí = oba kanály dostanou stejné stažení zisku (stereo stopy). Ovladače kanálů dál fungují každý zvlášť, tak je nastav stejně a oba na stejný režim Compress/Limit. Trik z manuálu: s Linkem jeden kanál jako kompresor a druhý jako de-esser.'
HELP = {'manley.core': {'source': 'Manley CORE Owner\'s Manual Rev. 4.7 (2018), s. 4–14 (' + URL_CORE + ')', 'controls': HC},
        'manley.elopplus': {'source': 'Manley ELOP+ Owner\'s Manual Rev. 1.5 (2017), s. 3–4, 6–8, 12 (' + URL_MAN + '); ' + URL_WEB, 'controls': H}}
DB_NEW = [
    {'id': 'manley.core', 'manufacturer': 'Manley', 'model': 'CORE', 'kind': 'preamp', 'format': '19" 2U',
     'status': 'profil manley.core hotový – běh 2. 1. 2027 05:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley CORE Reference Channel Strip Owner\'s Manual Rev. 4.7 ZF 2018, kopie u prodejce ' + URL_CORE,
     'note': 'kanálový pás: elektronkový předzesilovač, ELOP kompresor, 3pásmový EQ, FET limiter, 19 ovladačů.'},
    {'id': 'manley.elopplus', 'manufacturer': 'Manley', 'model': 'Stereo ELOP+', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.elopplus hotový – běh 2. 1. 2027 05:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley ELOP+ Owner\'s Manual Rev. 1.5 ZF 2017, ' + URL_MAN + '; ' + URL_WEB,
     'note': 'stereo elektronkový opto limiter/kompresor, pevné časy, 13 ovladačů. Starý ELOP (1991) zatím ne.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [elop(), core()]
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
