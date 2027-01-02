# Vlastni kresba panelu + profil (beh 2. 1. 2027, 12:16 UTC = 13:16 Praha): Manley Stereo Variable Mu – Mastering verze.
# Hodnoty VYHRADNE podle oficialniho Manley "Owner's Manual – Manley Stereo Variable Mu Limiter Compressor" (rev Oct 2023,
#   © 2023 Manley Laboratories), manley.com/s/MSLCHP_manual_2023-v1.pdf: predni panel s. 6, nastaveni s. 9, provozni poznamky s. 10,
#   Mastering verze s. 11, specifikace s. 14 (2U).
# Poradi zleva doprava z textu manualu nejde -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02h.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'manley.com/s/MSLCHP_manual_2023-v1.pdf'
SRC_MAN = ('Manley – „Owner\'s Manual – Manley Stereo Variable Mu Limiter Compressor“ (rev Oct 2023, © 2023 Manley Laboratories, Inc.; '
           'Regular i Mastering verze), přední panel s. 6, nastavení s. 9, provozní poznámky s. 10, Mastering verze s. 11, specifikace s. 14 (19" × 3,5", 2U), '
           'oficiální manuál ' + URL_MAN + ' (čteno 2. 1. 2027)')

REC = ['0.2 s', '0.4 s', '0.6 s', '4 s', '8 s']
ATT = ['90 ms', '80 ms', '70 ms', '60 ms', '50 ms', '40 ms', '35 ms', '30 ms', '25 ms', '20 ms', '15 ms']   # CCW (slow) -> CW (fast), s. 11
INP = ['-4 dB', '-2 dB', '0', '+2 dB', '+4 dB']   # 5 poloh po 2 dB na obe strany od „0“, s. 11
THR = [str(i) for i in range(1, 25)]              # 24 kroku, cislovani poloh (ne dB), s. 10-11
OUTP = ['%s dB' % (('%.1f' % (-11.5 + 0.5 * i)).rstrip('0').rstrip('.') if i < 23 else '0') for i in range(24)]  # -11.5 … 0 po 0,5 dB, s. 11
OUTP = [o.replace('-0 dB', '0 dB') for o in OUTP]


def varimu_m():
    p = Panel2U('MANLEY  STEREO VARIABLE MU  –  MASTERING')
    for side, y, nm in (('l_', p.ROWS[0], 'Left'), ('r_', p.ROWS[1], 'Right')):
        g = nm
        text_c(p.d, (90, y), nm.upper(), font(14), p.ink)
        p.sw(side + 'bypass', 'IN / BYPASS', g, 300, y, ['IN', 'BYPASS'], 'IN / BYPASS: dole = BYPASS, „hard-wire“ – obejde celý limiter (s. 6, 14).')
        p.sw(side + 'mode', 'COMP / LIMIT', g, 450, y, ['COMP', 'LIMIT'], 'COMPRESS 1,5:1 / LIMIT 4:1, nad 12 dB redukce až 20:1 (s. 6).')
        p.st(side + 'recovery', 'RECOVERY', g, 640, y, REC, 'RECOVERY: 5polohový přepínač 200 ms / 400 ms / 600 ms / 4 s / 8 s (s. 11). Pořadí na panelu neověřeno.')
        p.st(side + 'threshold', 'THRESHOLD', g, 860, y, THR, 'THRESHOLD: 24 kroků, v LIMIT po 0,5 dB (rozsah 12 dB), v COMPRESS asi po 0,25 dB (6 dB) (s. 10–11). Ukládá se číslo kroku 1–24; směr neověřen.')
        p.st(side + 'output', 'OUTPUT', g, 1080, y, OUTP, 'OUTPUT ATTENUATE: krokový po 0,5 dB, zcela doleva −11,5 dB, zcela doprava 0 dB; referenční jednotkový zisk −11,5 (s. 11). Počet kroků (24) odvozen z rozsahu.')
        p.st(side + 'attack', 'ATTACK', g, 1300, y, ATT, 'ATTACK: 11 kroků, doprava (fast) 15 ms, 20, 25, 30, 35, 40, 50, 60, 70, 80, 90 ms (slow) doleva (s. 11).')
        p.st(side + 'input', 'INPUT', g, 1520, y, INP, 'INPUT LEVEL: 5polohový přepínač, každý krok na obě strany 2 dB; poloha „0“ ubírá 4 dB (s. 11). Seznam na s. 14 (−8…+8 dB) je pro Regular verzi.')
    y1, y2 = p.ROWS
    p.sw('link', 'LINK', 'Stereo', 1800, y1, ['SEP', 'LINK'], 'LINK: SEP = kanály samostatně, LINK = oba kanály stáhne o stejný počet dB; měřidla zůstávají samostatná (s. 6, 9, 15).')
    p.sw('hp_sc', 'HP SC', 'Stereo', 1800, y2, ['OUT', 'IN'], 'HP SC IN/OUT: horní propust 6 dB/okt. v postranním řetězci, typicky −1 až −3 dB na 100 Hz, −4 až −6 dB na 50 Hz (s. 6).')
    save(p.img, 'manley_varimu_mastering.jpg')
    return dict(id='manley.varimu.mastering', name='Manley Stereo Variable Mu Mastering', manufacturer='Manley Laboratories', formFactor='19" 2U',
                kind='compressor', category='mastering', w=p.W, h=p.H, image='manley_varimu_mastering.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty Mastering verze podle Owner\'s Manual rev Oct 2023 (s. 11), rozmístění orientační – z fotky se nečte. Vypínač, GR měřidla a trimr METER se neukládají.',
                sources=[SRC_MAN],
                openQuestions=['Rozmístění ovladačů neověřeno (z textu manuálu nejde pořadí zleva doprava) – pošli fotku zepředu.',
                               'INPUT: s. 11 „5 poloh po 2 dB“ × s. 14 seznam −8…+8 dB (9 hodnot, bez uvedení verze) – uloženo podle s. 11; popisky poloh relativně k „0“.',
                               'OUTPUT: krok 0,5 dB a rozsah 0 až −11,5 dB z manuálu, počet kroků 24 jen dopočten.',
                               'THRESHOLD: hodnoty v dB závisí na COMP/LIMIT → ukládá se číslo kroku 1–24; směr stupnice neověřen.',
                               'IN/BYPASS a COMP/LIMIT: manuál neříká, zda jsou na kanál – uloženo na kanál jako u standardní verze (manley.varimu); HP SC „these switches“ (možná 2).',
                               'Pořadí poloh RECOVERY na panelu neověřeno; T-bar a M/S úprava nejsou v profilu.'],
                controls=p.c)


H = {}
for side, s in (('l_', ' (levý kanál)'), ('r_', ' (pravý kanál)')):
    H[side + 'bypass'] = 'In / Bypass' + s + ': dole = BYPASS, signál jde drátem mimo limiter („hard-wire“). Manuál radí začít v BYPASS a pak porovnávat se zapnutým.'
    H[side + 'mode'] = 'Comp / Limit' + s + ': COMPRESS = 1,5:1 s měkkým kolenem, LIMIT = 4:1 ostřeji, nad 12 dB stažení až 20:1. Začni v COMPRESS. Při LINK musí mít oba kanály stejný režim.'
    H[side + 'recovery'] = 'Recovery' + s + ': návrat po stažení – 200 ms, 400 ms, 600 ms, 4 s nebo 8 s. Pomalejší Recovery bývá nejméně slyšet.'
    H[side + 'threshold'] = 'Threshold' + s + ': práh ve 24 krocích – v LIMIT po 0,5 dB (12 dB), v COMPRESS asi po 0,25 dB (6 dB), takže se dá přesně opakovat. Na limitaci: Threshold u MIN, Attack u FAST a vstupem nastav 2–4 dB.'
    H[side + 'output'] = 'Output Attenuate' + s + ': výstup po 0,5 dB, zcela doprava 0 dB, zcela doleva −11,5 dB (referenční jednotkový zisk −11,5). Použij k dorovnání hlasitosti proti Bypass.'
    H[side + 'attack'] = 'Attack' + s + ': 11 kroků od 90 ms (doleva, pomalý) po 15 ms (doprava, rychlý): 90, 80, 70, 60, 50, 40, 35, 30, 25, 20, 15 ms. Začni ve 12 h.'
    H[side + 'input'] = 'Input' + s + ': vstup ve 5 polohách, každý krok na obě strany 2 dB (poloha „0“ ubírá 4 dB). Nastav jím 3–6 dB stažení na měřidle; obvykle 2–6 dB.'
H['link'] = 'Link: SEP = každý kanál sám, LINK = oba kanály se stáhnou o stejný počet dB – u sterea zůstane střed ve středu. Nastav podobně obě strany; měřidla zůstávají samostatná.'
H['hp_sc'] = 'HP SC: horní propust 6 dB/okt. v postranním řetězci (asi −1 až −3 dB na 100 Hz, −4 až −6 dB na 50 Hz) – basy méně řídí kompresi, méně pumpování.'
HELP = {'manley.varimu.mastering': {'source': 'Manley Stereo Variable Mu Owner\'s Manual rev Oct 2023, s. 6, 9–11, 14 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.varimu.mastering', 'manufacturer': 'Manley', 'model': 'Stereo Variable Mu Mastering', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.varimu.mastering hotový – běh 2. 1. 2027 13:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley Stereo Variable Mu Owner\'s Manual rev Oct 2023 (oficiální), ' + URL_MAN,
     'note': 'krokové Threshold/Attack/Output/Input, 16 ovladačů; rozpor Input s. 11 × s. 14 v openQuestions.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [varimu_m()]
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
        print([c.get('options') for c in p['controls'] if c['id'] == 'l_output'])
