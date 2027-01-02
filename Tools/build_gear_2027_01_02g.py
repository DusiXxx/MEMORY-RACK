# Vlastni kresba panelu + profil (beh 2. 1. 2027, 10:16 UTC = 11:16 Praha): Manley NU MU (stereo elektronkovy limiter/kompresor).
# Hodnoty VYHRADNE podle Manley "Owner's Manual – NU MU" (© 2016 Manley Laboratories, Rev. 1.3 ZF 2017):
#   predni panel s. 3-4 (Diagram 1, odkazy 1-13), provozni poznamky s. 6-7, kalibrace s. 11-13, specifikace a recall s. 14-15.
#   Kopie u prodejce vintageking.com/cdn/shop/files/manley-nu-mu-manual.pdf; 2U z oficialni stranky manley.com/pro/mnumu.
# Poradi zleva doprava manual neuvadi -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'vintageking.com/cdn/shop/files/manley-nu-mu-manual.pdf'
URL_WEB = 'manley.com/pro/mnumu'
SRC_MAN = ('Manley – „Owner\'s Manual – NU MU“ (© 2016 Manley Laboratories, Inc., Rev. 1.3 ZF 2017), přední panel s. 3–4, provozní poznámky s. 6–7, '
           'kalibrace s. 11–13, specifikace s. 14–15, oficiální manuál, kopie u prodejce ' + URL_MAN + ' (čteno 2. 1. 2027)')
SRC_WEB = 'Manley – oficiální stránka NU MU, ' + URL_WEB + ' (rozměry 19" × 3,5", 2U; čteno 2. 1. 2027)'

REC = ['0.1 s', '0.16 s', '0.32 s', '0.64 s', '1.7 s']
INP = ['+3 dB', '0 dB', '-3 dB']


def numu():
    p = Panel2U('MANLEY  NU MU')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (90, y), 'CH %d' % ch, font(14), p.ink)
        p.sw(k + 'input', 'Input Level', g, 300, y, INP, 'INPUT LEVEL: páčka +3 / 0 / −3 dB; max. vstup +18 / +21 / +25 dBu, jednotkový zisk v 0 dB (s. 4, 15).')
        p.kn(k + 'threshold', 'Threshold', g, 480, y, 'THRESHOLD: úroveň, od které začne limitace/komprese; MIN až MAX, číselný rozsah manuál neuvádí (s. 3).', 'Min', 'Max')
        p.kn(k + 'attack', 'Attack', g, 680, y, 'ATTACK: plynulý knob se značkami SLOW / MID / FAST; při 63 % GR 0,13 / 0,07 / 0,013 s (s. 4, 15). Směr stupnice neověřen.', 'Slow', 'Fast', 'Mid')
        p.st(k + 'recovery', 'Recovery', g, 880, y, REC, 'RECOVERY: 5polohový přepínač – 0,1 / 0,16 / 0,32 / 0,64 / 1,7 s (63 %) (s. 4, 15). Pořadí na panelu neověřeno.')
        p.kn(k + 'output', 'Output', g, 1080, y, 'OUTPUT: výstupní atenuátor / make-up; MIN −40 dB, MAX +10 dB, jednotkový zisk asi v 11 h (s. 3, 7, 15).', '-40 dB', '+10 dB')
        p.sw(k + 'mode', 'Compress/Limit', g, 1260, y, ['Limit', 'Compress'], 'COMPRESS / LIMIT: svítí = Compress (~3:1, 1,2:1–3:1), nesvítí = Limit (~10:1, 1,5:1–12:1) (s. 3, 15). Na kanál odvozeno ze s. 6.')
    y1, y2 = p.ROWS
    g = 'Global'
    p.sw('bypass', 'In/Bypass', g, 1500, y1, ['Bypass', 'In'], 'IN / BYPASS: svítí = IN; „hardwire“ bypass (s. 3).')
    p.sw('hip', 'HIP', g, 1500, y2, ['Off', 'On'], 'HIP: zvedne tiché pasáže bez mačkání hlasitých (s. 3, 6, 15). Typ ovladače v manuálu nejednoznačný.')
    p.sw('meter', 'Meter Select', g, 1720, y1, ['GR', 'Output'], 'METER SELECT: společné tlačítko; svítí = VU ukazují výstup, jinak stažení (s. 4, 12).')
    p.sw('link', 'Link', g, 1720, y2, ['Off', 'Link'], 'LINK: levý kanál řídí Threshold, Attack a Recovery obou kanálů; Output se nelinkuje (s. 4, 6; manley.com FAQ).')
    p.sw('hp_sc', 'HP SC', g, 1940, y1, ['Off', 'On'], 'HP SC: horní propust 100 Hz (6 dB/okt.) v postranním řetězci, pevně (s. 4, 15).')
    save(p.img, 'manley_nu_mu.jpg')
    return dict(id='manley.numu', name='Manley NU MU', manufacturer='Manley Laboratories', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='manley_nu_mu.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual NU MU (Rev. 1.3 2017), rozmístění orientační – z fotky se nečte. Vypínač a VU měřidla se neukládají.',
                sources=[SRC_MAN, SRC_WEB],
                openQuestions=['Rozmístění ovladačů neověřeno (manuál uvádí jen číslované odkazy 1–13, ne pořadí zleva doprava) – pošli fotku zepředu.',
                               'COMPRESS/LIMIT: text je v jednotném čísle, ale s. 6 píše, že Link s jedním kanálem v Limit a druhým v Compress nejde → uloženo na kanál.',
                               'IN/BYPASS a HIP: manuál neříká, zda jsou společné, nebo na kanál; HIP jednou „control“, jednou „switch“ – uloženo jako společný vypínač.',
                               'ATTACK: směr stupnice (kde je SLOW a FAST) a RECOVERY: pořadí poloh na panelu neověřeny.',
                               'RECOVERY druhá řada časů (0,227–3,87 s) je na s. 4 „90 %“, na s. 15 „30 %“ – rozpor; ukládají se časy pro 63 %.',
                               'OUTPUT minimum: s. 9 „mínus nekonečno“ × s. 15 „−40 dB“.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'input'] = 'Input Level' + s + ': páčka +3 / 0 / −3 dB – přizpůsobí vstup (max. +18 / +21 / +25 dBu). Jednotkový zisk: 0 dB. Na mix manuál radí doladit vstup tak, aby limitace byla 2–4 dB.'
    H[k + 'threshold'] = 'Threshold' + s + ': od jaké úrovně začne stahovat. Doleva (MIN) = stahuje víc. Nejčistší nastavení na mix podle manuálu: Threshold blízko MIN, Attack blízko FAST a vstupem nastavit 2–4 dB. S HIP nastav práh tak, aby komprimoval častěji než obvykle.'
    H[k + 'attack'] = 'Attack' + s + ': jak dlouho musí špička trvat, než začne stažení – SLOW 0,13 s, MID 0,07 s, FAST 0,013 s (při 63 % stažení). Střední Attack a Recovery drží hlasitost a málo mění vyvážení mixu.'
    H[k + 'recovery'] = 'Recovery' + s + ': návrat po stažení, 5 poloh 0,1 / 0,16 / 0,32 / 0,64 / 1,7 s (63 %). Střední hodnoty jsou na mix nejbezpečnější.'
    H[k + 'output'] = 'Output' + s + ': výstup a dorovnání hlasitosti (make-up), −40 až +10 dB. Jednotkový zisk asi v 11 h (kolem 9. značky). Porovnej s Bypass, než přidáš hlasitost.'
    H[k + 'mode'] = 'Compress / Limit' + s + ': svítí = Compress (jemně, kolem 3:1), nesvítí = Limit (kolem 10:1). Při Link musí mít oba kanály stejný režim.'
H['bypass'] = 'In / Bypass: svítí = přístroj v cestě. Bypass je „hardwire“ – signál teče i s vypnutým přístrojem. Použij na porovnání zpracovaného a původního zvuku.'
H['hip'] = 'HIP: zvedne tiché pasáže a hlasité nemačká (jako „upward“ komprese). S HIP nastav Threshold tak, aby v tichých místech uvolňoval a v hlasitých stále komprimoval.'
H['meter'] = 'Meter Select: společné pro oba VU – svítí = výstup, nesvítí = stažení (GR, 0 VU = bez stažení). Typicky 2–6 dB stažení.'
H['link'] = 'Link: levý kanál řídí Threshold, Attack a Recovery obou kanálů (stereo, obraz se neposouvá). Output každý kanál zvlášť. Oba kanály musí být ve stejném režimu Compress/Limit.'
H['hp_sc'] = 'HP SC: basy pod 100 Hz méně ovládají kompresi (pevný filtr 6 dB/okt. v postranním řetězci) – méně pumpování od kopáku a basy.'
HELP = {'manley.numu': {'source': 'Manley NU MU Owner\'s Manual © 2016, Rev. 1.3 2017, s. 3–7, 11–15 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.numu', 'manufacturer': 'Manley', 'model': 'NU MU', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil manley.numu hotový – běh 2. 1. 2027 11:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley NU MU Owner\'s Manual © 2016 Rev. 1.3 2017, kopie u prodejce ' + URL_MAN,
     'note': 'stereo elektronkový limiter/kompresor s HIP, 17 ovladačů; společné/na kanál u Compress/Limit, Bypass a HIP v openQuestions.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [numu()]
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
