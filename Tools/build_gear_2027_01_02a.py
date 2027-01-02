# Vlastni kresba panelu + profil (beh 2. 1. 2027, 00:16 UTC = 01:16 Praha): Drawmer 1960.
# Hodnoty VYHRADNE podle "Drawmer 1960 Operators' Manual" (c) 1993 Drawmer Electronics Ltd.,
# Compressor s. 5-7, Microphone Pre-amplifier s. 7, Auxiliary Input s. 7-8, Quick Set-up s. 9,
# kopie u prodejce r2.gear4music.com/media/18/182814/download_182814.pdf
# 19" 2U, dva kanaly ("With the exception of the Aux preamp section, both channels of the 1960 are identical").
# Rozmisteni manual neuvadi -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02a.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT, vu
from build_gear_2027_01_01l import Panel2U

URL_60 = 'r2.gear4music.com/media/18/182814/download_182814.pdf'
SRC_60 = ('Drawmer 1960 – „1960 Operators\' Manual“, Dual Vacuum Tube Compressor (© 1993 Drawmer Electronics Ltd.), Compressor s. 5–7, Microphone Pre-amplifier s. 7, Auxiliary Input s. 7–8, Quick Set-up s. 9, oficiální manuál, kopie u prodejce ' +
          URL_60 + ' (čteno 2. 1. 2027)')
SRC_SEL_60 = ['Line', 'Mic', 'Mic +48V', 'Aux']
ATT_60 = ['Fast', 'Medium', 'Slow']
REL_60 = ['400 ms', '1 s', '2 s', '4 s', 'Auto 400 ms-2 s', 'Auto 200 ms-20 s']


def d1960():
    p = Panel2U('DRAWMER 1960')
    g = 'Aux'
    y = p.ROWS[0]
    p.kn('aux_bass', 'Aux Bass', g, 300, y, 'BASS (Aux): pasivní EQ, až 15 dB zdvihu basů na 40 Hz (s. 8).', '0', 'max')
    p.kn('aux_treble', 'Aux Treble', g, 390, y, 'TREBLE (Aux): pasivní EQ, až 18 dB zdvihu výšek na 16 kHz (s. 8).', '0', 'max')
    p.kn('aux_gain', 'Aux Gain', g, 480, y, 'GAIN (Aux): až 30 dB zisku v poloze Low, 40 dB v poloze High (s. 8).', '0', 'max')
    y = p.ROWS[1]
    p.sw('aux_sens', 'Low/High', g, 300, y, ['Low', 'High'], 'LOW / HIGH (Aux): citlivost, High přidá 10 dB (s. 8).')
    p.sw('aux_eq', 'Flat/EQ', g, 390, y, ['Flat', 'EQ'], 'FLAT / EQ (Aux): Flat vyřadí Bass a Treble – rovná odezva nebo porovnání A/B (s. 8).')
    p.sw('aux_bright', 'Norm/Bright', g, 480, y, ['Norm', 'Bright'], 'NORM / BRIGHT (Aux): Bright přidá 10 dB na 2 kHz, jen je-li Flat/EQ v poloze EQ (s. 8).')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch; x = 600
        text_c(p.d, (560, y + 60), 'CH %d' % ch, font(12), p.ink)
        p.st(k + 'source', 'Source', g, x, y, SRC_SEL_60, 'SOURCE SELECT: otočný volič vstupu – Line a Mic ze zadních XLR, Aux z předního panelu, dvě polohy Mic (bez / s +48V), při +48V svítí červená LED (s. 5). Pořadí poloh manuál nevypisuje.')
        p.kn(k + 'mic_gain', 'Mic Gain', g, x + 100, y, 'MIC INPUT GAIN: plynule 0 až 60 dB; vedle LED Clip (s. 7).', '0 dB', '60 dB')
        p.sw(k + 'hpf', 'High Pass', g, x + 190, y, ['Off', '50 Hz', '100 Hz'], 'HIGH-PASS: 50 Hz / 100 Hz / Off – potlačí rumble a otřesy pódia (s. 5). Pořadí poloh na panelu neuvedeno.')
        p.kn(k + 'threshold', 'Threshold', g, x + 300, y, 'THRESHOLD: −24 dB až „infinity“; měkké koleno, proto bez Ratio (s. 5). Směr stupnice neuveden.', '-24 dB', '∞')
        p.st(k + 'attack', 'Attack', g, x + 400, y, ATT_60, 'ATTACK: 3 polohy Fast / Medium / Slow, časy v ms neuvedeny; skutečný čas mění i Release (s. 6).')
        p.st(k + 'release', 'Release', g, x + 490, y, REL_60, 'RELEASE: 1–4 pevně 400 ms / 1 s / 2 s / 4 s, 5 automatika 400 ms–2 s, 6 automatika 200 ms–20 s podle signálu (s. 6).')
        p.kn(k + 'output', 'Output', g, x + 590, y, 'OUTPUT (Gain): zesílení nebo zeslabení až o 20 dB – vyrovná změnu úrovně kompresí (s. 6).', '-20 dB', '+20 dB', '0')
        vu(p.d, x + 680, y - 55, x + 840, y + 45, (235, 205, 80), (20, 20, 20), 'VU %d' % ch)
        p.sw(k + 'meter', 'VU/GR', g, x + 910, y, ['VU', 'GR'], 'VU / GR: měřidlo ukazuje výstupní úroveň (−10 až +10 dB vůči +4 dBu) nebo redukci zisku (s. 6).')
        p.sw(k + 'mode', 'Norm/Bypass', g, x + 1000, y, ['Norm', 'Bypass'], 'NORM / BYPASS: Bypass vyřadí kompresor, elektronkový stupeň zůstává v cestě, výstup se bere z insert return (s. 6–7).')
        p.sw(k + 'sc_listen', 'S/C Listen', g, x + 1090, y, ['Off', 'On'], 'S/C LISTEN: pustí signál postranního řetězce přímo na výstup – kontrola EQ v side chain (s. 7).')
    p.sw('stereo_link', 'Stereo Link', 'Stereo', 2100, p.ROWS[0], ['Off', 'On'], 'STEREO LINK: zprůměruje nastavení obou kanálů a použije stejnou redukci zisku na oba – stereo obraz neujíždí (s. 7, s. 5).')
    save(p.img, 'drawmer_1960.jpg')
    return dict(id='drawmer.1960', name='Drawmer 1960', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='compressor', category='mixing',
                w=p.W, h=p.H, image='drawmer_1960.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle 1960 Operators\' Manual (1993), rozmístění a pořadí orientační – z fotky se nečte. VU měřidla, LED +48V a Clip se neukládají.',
                sources=[SRC_60],
                openQuestions=['Rozmístění a pořadí ovladačů manuál neuvádí. Pošli fotku zepředu.',
                               'Source Select: manuál jmenuje Line, Mic bez / s +48V a Aux, nevypisuje počet ani pořadí poloh (uloženo 4 polohy).',
                               'Aux předzesilovač: manuál neříká, u kolika kanálů je – uloženo jednou.',
                               'Stupnice Aux Bass/Treble/Gain neuvedeny (uloženo 0 – max); časy Attack v ms neuvedeny.',
                               'Typy ovladačů Threshold, Output, High-Pass a S/C Listen neuvedeny; směr stupnice Threshold neuveden.'],
                controls=p.c)


H60 = {
    'aux_bass': 'Aux Bass: pasivní zdvih basů až o 15 dB na 40 Hz (jen s Flat/EQ v poloze EQ).',
    'aux_treble': 'Aux Treble: pasivní zdvih výšek až o 18 dB na 16 kHz (jen s EQ).',
    'aux_gain': 'Aux Gain: zisk nástrojového vstupu (2,2 MΩ, kytara, klávesy) až 30 dB (Low), 40 dB (High). Víc Gain přebudí vstupní stupeň jako elektronkové kombo.',
    'aux_sens': 'Low / High: citlivost Aux vstupu, High = o 10 dB víc.',
    'aux_eq': 'Flat / EQ: Flat vyřadí Bass a Treble – rovná odezva nebo porovnání A/B.',
    'aux_bright': 'Norm / Bright: Bright přidá 10 dB kolem 2 kHz (jen s EQ). Tip z manuálu pro Aux: Bright, Attack Medium, Release 6 a Threshold na ~5 dB redukce ve špičkách.',
    'stereo_link': 'Stereo Link: oba kanály dostanou stejnou redukci zisku (průměr nastavení obou) – obraz neujíždí. Manuál: na stereo zapni a oba kanály nastav stejně, jinak nech Off.',
}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H60.update({
        k + 'source': 'Source' + s + ': vstup Line, Mic, Mic +48V nebo Aux (přední jack). +48V jen pro mikrofony, které ho potřebují (svítí LED). Při Aux i Mic zároveň manuál radí mikrofon do horního kanálu a Aux do dolního (menší přeslech).',
        k + 'mic_gain': 'Mic Gain' + s + ': zisk mikrofonního předzesilovače plynule 0–60 dB. Když svítí Clip, uber.',
        k + 'hpf': 'High Pass' + s + ': Off / 50 Hz / 100 Hz – odřízne rumble a otřesy pódia.',
        k + 'threshold': 'Threshold' + s + ': −24 dB až „nekonečno“ (bez komprese). Ratio nemá, kompresor má měkké koleno. Manuál: s hrající hudbou točíš, až měřidlo v GR ukáže požadovanou redukci.',
        k + 'attack': 'Attack' + s + ': Fast / Medium / Slow; skutečný čas ovlivňuje i Release. Manuál: začni na Medium.',
        k + 'release': 'Release' + s + ': 1–4 pevně 400 ms, 1 s, 2 s, 4 s; 5 automatika 400 ms–2 s; 6 automatika 200 ms–20 s podle signálu. Manuál: začni na 6.',
        k + 'output': 'Output' + s + ': výstupní zisk ±20 dB – po nastavení Threshold jím vrať úroveň ztracenou kompresí.',
        k + 'meter': 'VU / GR' + s + ': VU = výstupní úroveň (−10 až +10 dB vůči +4 dBu, nereaguje na krátké špičky), GR = redukce zisku. Při nastavování manuál doporučuje GR.',
        k + 'mode': 'Norm / Bypass' + s + ': Norm = přes kompresor, Bypass = kompresor mimo, elektronkový stupeň ale zůstává (výstup z insert return).',
        k + 'sc_listen': 'S/C Listen' + s + ': poslech postranního řetězce – kontrola EQ zasunutého do side chain (např. de-esser).',
    })
HELP = {
    'drawmer.1960': {'source': 'Drawmer 1960 Operators\' Manual (© 1993), s. 5–9 (' + URL_60 + ')', 'controls': H60},
}
DB_NEW = [
    {'id': 'drawmer.1960', 'manufacturer': 'Drawmer', 'model': '1960', 'kind': 'compressor', 'format': '19" 2U',
     'status': 'profil drawmer.1960 hotový – běh 2. 1. 2027 01:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1960 Operators\' Manual (© 1993), kopie u prodejce ' + URL_60,
     'note': 'dvoukanálový elektronkový kompresor s mic předzesilovačem a Aux nástrojovým vstupem, 27 ovladačů.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1960()]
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
