# Vlastni kresba panelu + profil (beh 2. 1. 2027, 14:16 UTC = 15:16 Praha): Manley SLAM! – Mastering verze.
# Hodnoty VYHRADNE podle oficialniho Manley "OWNER'S MANUAL – MANLEY SLAM!" rev4/21/11ts - 7/29/22cd,
#   manley.com/s/MSLAM_manual-2012-v2.pdf: dodatek k Mastering verzi s. 25-27, standardni panel s. 7-9 (pro ovladace, ktere dodatek nemeni).
# Pocty poloh rotacnich prepinacu dodatek NEUVADI -> Input/Opto/FET/Output/Release jako nataceni knobu.
# Poradi zleva doprava z textu manualu nejde -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02i.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'manley.com/s/MSLAM_manual-2012-v2.pdf'
SRC_MAN = ('Manley – „OWNER\'S MANUAL – MANLEY SLAM! Stereo Limiter And Micpre“, rev4/21/11ts – 7/29/22cd, dodatek „Mastering version“ s. 25–27, '
           'standardní přední panel s. 7–9 (ovladače, které dodatek nemění), oficiální manuál: ' + URL_MAN + ' (čteno 2. 1. 2027)')

RATIO = ['10:1', '5:1', '3:1', '2:1', 'AUTO HF']   # s. 25, poradi na panelu neovereno
FETM = ['1', '2', '3', '4', '5']                   # 5 rezimu, s. 25; pojmenovane NORM, LP LIM, 50%, CLIP, paty nejmenovany
SC = ['Flat', '100', '200']
ATT = ['VF', 'F', 'M']


def slam_m():
    p = Panel2U('MANLEY  SLAM!  –  MASTERING')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (90, y), 'CH %d' % ch, font(14), p.ink)
        p.kn(k + 'input', 'Input', g, 280, y, 'INPUT: v Mastering verzi rotační přepínač s aretací místo potenciometru (s. 25); počet poloh manuál neuvádí – ukládá se natočení. Mic/DI vstup chybí.', 'min', 'max', '12:00')
        p.st(k + 'ratio', 'Opto Ratio', g, 420, y, RATIO, 'OPTO RATIO: 10:1, 5:1, 3:1, 2:1 a AUTO HF (s. 25); spolu s režimem FET nahrazuje přepínač vstupu. Pořadí poloh na panelu neověřeno.')
        p.kn(k + 'opto', 'Opto', g, 580, y, 'OPTO (ELOP): práh, rotační přepínač (s. 25); značení stupnice platí pro 10:1; u standardu úplně doprava (+26) = vypnuto (s. 8). Počet poloh neuveden.', 'more', '+26 = out')
        p.st(k + 'sc_hz', 'SC Hz', g, 720, y, SC, 'SC HZ: filtr postranního řetězce Opto – Flat / 100 / 200 Hz (standard s. 8; dodatek s. 26 zmiňuje 200 Hz).')
        p.kn(k + 'fet', 'FET', g, 880, y, 'FET LIMITER: práh, rotační přepínač (s. 25); nastavení +18 pomáhá proti „overům“ (s. 25). Počet poloh neuveden.', 'more', 'min')
        p.st(k + 'fet_mode', 'FET Mode', g, 1020, y, FETM, 'FET MODE: 5 režimů (s. 25) – manuál jmenuje NORM, LP LIM, 50 % a CLIP, pátý nepojmenuje; pořadí neuvedeno → ukládá se číslo polohy 1–5.')
        p.st(k + 'attack', 'Attack', g, 1160, y, ATT, 'ATTACK (FET): u standardu VF 0,1 ms / F 1 ms / M 10 ms (s. 8); časy Mastering verze manuál neuvádí (s. 26).')
        p.kn(k + 'release', 'Release', g, 1300, y, 'RELEASE (FET): u standardu 11 poloh od 2 s po 10 ms (s. 9, 24); pro Mastering verzi neuvedeno – ukládá se natočení.', '2 s', '10 ms')
        p.kn(k + 'output', 'Output', g, 1460, y, 'OUTPUT: rotační přepínač (s. 25); u standardu −20 až +20 dB, jednotkový zisk kolem 12 h (s. 7). Podle s. 27 spíš další vstupní úroveň před FET než make-up gain.', '-20 dB', '+20 dB', 'unity')
    y1, y2 = p.ROWS
    g = 'Global'
    p.sw('bypass', 'Bypass', g, 1640, y1, ['In', 'Bypass'], 'BYPASS (dřívější levý): celkový „hard-wire“ bypass, stereo (s. 25).')
    p.sw('limiter_bypass', 'Limiter Bypass', g, 1640, y2, ['In', 'Bypass'], 'LIMITER BYPASS (dřívější pravý): obejde limitery, elektronky a transformátory zůstávají v cestě (s. 25).')
    p.sw('stereo_link', 'Stereo Link', g, 1840, y1, ['Stereo Link', 'Dual Mono', 'Both & Ext'], 'STEREO LINK: jako u standardu (s. 9); dodatek změnu neuvádí.')
    p.sw('led', 'LED', g, 1840, y2, ['GR', 'Peak'], 'LED: nahoře GR, uprostřed Peak; dolní pružinová poloha se neukládá (standard s. 9–10).')
    p.sw('vu_select', 'VU', g, 2040, y1, ['I/P', 'O/P', 'GR'], 'VU: vstup / výstup / stažení (standard s. 9, 12).')
    p.sw('vu_att', 'VU Attenuate', g, 2040, y2, ['0', '-3 dB', '-6 dB'], 'VU ATTENUATE: 0 / −3 dB / −6 dB (standard s. 9, 12).')
    save(p.img, 'manley_slam_mastering.jpg')
    return dict(id='manley.slam.mastering', name='Manley SLAM! Mastering', manufacturer='Manley Laboratories', formFactor='19" 2U',
                kind='compressor', category='mastering', w=p.W, h=p.H, image='manley_slam_mastering.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle dodatku Mastering verze v Owner\'s Manual SLAM! (s. 25–27), ostatní podle standardního panelu; rozmístění orientační – z fotky se nečte. Vypínač, trimr LED, VU a LED měřidla a zadní přepínač vstupů XLR/1/4" se neukládají.',
                sources=[SRC_MAN],
                openQuestions=['Rozmístění ovladačů neověřeno – pošli fotku zepředu.',
                               'Dodatek jen říká, že potenciometry jsou rotační přepínače; počet poloh a hodnoty kroků (Input, Opto, FET, Output, Release) neuvádí → uloženo jako natočení.',
                               'FET Mode: 5 režimů, pojmenované jen NORM, LP LIM, 50 % a CLIP, pořadí neuvedeno → ukládá se číslo polohy 1–5.',
                               'Opto Ratio: pořadí poloh (10:1, 5:1, 3:1, 2:1, AUTO HF) na panelu neověřeno.',
                               'Attack, Release, SC Hz, Stereo Link, LED a VU převzaty ze standardní verze – dodatek jejich změnu ani zachování výslovně neuvádí.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'input'] = 'Input' + s + ': vstupní úroveň, v Mastering verzi krokový přepínač s aretací – nastavení jde přesně zopakovat. Mic předzesilovač ani DI tu nejsou; vstup XLR nebo 1/4" (nesymetrický, bez transformátoru) se volí vzadu.'
    H[k + 'ratio'] = 'Opto Ratio' + s + ': poměr opto limiteru 10:1, 5:1, 3:1, 2:1 nebo AUTO HF (výšky silnější poměr, basy slabší – nejjemnější režim). Při nižším poměru možná musíš snížit práh Opto, aby stažení zůstalo podobné. Značení prahu platí pro 10:1.'
    H[k + 'opto'] = 'Opto' + s + ': práh ELOP opto limiteru (krokový). Úplně doprava (+26) = bez limitace, doleva víc. Manuál radí raději 2–3 kompresory po pár dB než jeden na 10 dB.'
    H[k + 'sc_hz'] = 'SC Hz' + s + ': filtr postranního řetězce Opto – Flat / 100 / 200 Hz, basy pak kompresi řídí méně. Pozor: u jasných mixů může 200 Hz limitovat ještě víc (zdůrazňuje výšky).'
    H[k + 'fet'] = 'FET' + s + ': práh FET limiteru (krokový). Nastavení +18 má pomoct proti digitálním „overům“; u převodníků s 14 dB rezervy je +18 dobrý začátek.'
    H[k + 'fet_mode'] = 'FET Mode' + s + ': 5 režimů FET limiteru (pořadí v manuálu neuvedeno): NORM; LP LIM – pomáhá v extrémních případech, kdy jde hlavně o hlasitost (ověř Bypassem, kolik dynamiky přibylo); 50 % – zvedne tiché pasáže bez zabití všech transientů; CLIP – ořezávání těsně pod maximem. Ukládá se číslo polohy 1–5.'
    H[k + 'attack'] = 'Attack' + s + ' (FET): napodobuje chování attacku u kompresorů, ale stejně chytá většinu rychlých špiček. Při pomalejším nastavení možná musíš snížit práh FET.'
    H[k + 'release'] = 'Release' + s + ' (FET): návrat po limitaci, od pomalého (2 s) po rychlý (10 ms) podle standardní verze. Velmi rychlé časy zkreslují basy.'
    H[k + 'output'] = 'Output' + s + ': krokový výstup, asi −20 až +20 dB, jednotkový zisk kolem 12 h. Není to make-up gain – ber ho jako další vstupní úroveň za Opto a před FET.'
H['bypass'] = 'Bypass: skutečný „hard-wire“ bypass celého přístroje (stereo, oba kanály najednou) – v Mastering verzi není zvlášť pro L a P. Použij k porovnání před/po.'
H['limiter_bypass'] = 'Limiter Bypass: vypne jen limitery, elektronky a transformátory zůstávají v cestě – slyšíš „zvuk“ přístroje bez limitace.'
H['stereo_link'] = 'Stereo Link: nahoře Stereo Link (oba kanály stahují stejně), uprostřed Dual Mono, dole Both & Ext. Na vážný mastering je podle manuálu obvykle nejlepší Both & Ext.'
H['led'] = 'LED: co ukazuje LED měřidlo – nahoře stažení (GR), uprostřed špičky (Peak). Dolní poloha je pružinová (reset špiček / menu).'
H['vu_select'] = 'VU: co ukazují VU měřidla – I/P vstup, O/P výstup, GR stažení zisku.'
H['vu_att'] = 'VU Attenuate: posune VU měřidla – 0 (0 VU = +4 dBu), −3 dB, −6 dB. Na mastering manuál doporučuje −3 dB.'
HELP = {'manley.slam.mastering': {'source': 'Manley SLAM! Owner\'s Manual rev4/21/11 – 7/29/22, dodatek Mastering s. 25–27, standard s. 7–10, 12 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.slam.mastering', 'manufacturer': 'Manley', 'model': 'SLAM! Mastering', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.slam.mastering hotový – běh 2. 1. 2027 15:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley SLAM! Owner\'s Manual rev4/21/11 – 7/29/22, dodatek s. 25–27, ' + URL_MAN,
     'note': '24 ovladačů; bez mic pre a DI, Opto Ratio + FET Mode místo Source, hard-wire bypass; počty poloh krokových přepínačů v manuálu chybí.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [slam_m()]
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
