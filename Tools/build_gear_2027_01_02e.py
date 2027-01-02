# Vlastni kresba panelu + profil (beh 2. 1. 2027, 08:16 UTC = 09:16 Praha): Manley VOXBOX Reference Channel Strip.
# Hodnoty VYHRADNE podle:
#  - Manley "OWNER'S MANUAL – MANLEY VOXBOX REFERENCE CHANNEL STRIP", rev Aug 2021, (c) 2021 Manley Laboratories,
#    kopie u prodejce: api.meleven.de/out/sea/ef.63.32.ef.63.32.ef.63.32.ef.63.32.ef.63.32.MVBXmanualen.PDF
#    Quick Start s. 4, Mic Pre s. 6 (A-I), Compressor s. 7 (J-N), EQ & De-esser s. 8 (O-Z), tipy s. 12-13
#  - kontrola starsich revizi: barryrudolph.com/recall/manuals/manley_mvbx.pdf (rev3/15/2011), manualmachine.com (rev4/2015)
# Rozmisteni neovereno -> layoutVerified=False, verified=False, fotka kresbu necte.
# Kde manual nevypisuje polohy (kmitocty EQ, De-Ess Select, Gain), uklada se natoceni knobu s krajnimi hodnotami z manualu.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_02b import Panel3U

URL_MAN = 'api.meleven.de/out/sea/ef.63.32.ef.63.32.ef.63.32.ef.63.32.ef.63.32.MVBXmanualen.PDF'
SRC_MAN = ('Manley – „OWNER\'S MANUAL – MANLEY VOXBOX REFERENCE CHANNEL STRIP“, rev Aug 2021, © 2021 Manley Laboratories, Quick Start s. 4, '
           'Mic Pre s. 6, Compressor s. 7, EQ & De-esser s. 8, tipy s. 12–13, kopie u prodejce: ' + URL_MAN + ' (čteno 2. 1. 2027)')
SRC_OLD = ('Starší revize téhož manuálu pro kontrolu: rev3/15/2011 (barryrudolph.com/recall/manuals/manley_mvbx.pdf) a rev4/2015 '
           '(manualmachine.com/manley/voxbox/20863553-owners-manual) – Low Peak tam „až 10 dB“ (čteno 2. 1. 2027)')


def voxbox():
    p = Panel3U('MANLEY  VOXBOX  REFERENCE CHANNEL STRIP')
    y1, y2 = p.ROWS
    g = 'Mic Pre'
    text_c(p.d, (150, y1 - 100), 'MIC PRE', font(14), p.ink)
    p.sw('phantom', 'Phantom', g, 150, y1, ['Off', '48V'], 'PHANTOM POWER: 48 V, svítí LED (s. 6). Jen pro FET kondenzátory.')
    p.sw('phase', 'Phase', g, 280, y1, ['0', 'Line', '180'], 'PHASE: třípolohový – 0 / LINE (uprostřed, odpojí mic transformátor; i pro nástrojový vstup) / 180 (s. 4, 6).')
    p.st('low_filter', 'Low Filter', g, 420, y1, ['Flat', '80 Hz', '120 Hz'], 'LOW FILTER: horní propust 6 dB/okt.; FLAT = bypass, manuál zmiňuje řez na 80 nebo 120 Hz (s. 6, 13). Popisky poloh na panelu neověřeny.')
    p.kn('input', 'Input', g, 150, y2, 'INPUT: atenuátor (ne hlasitost) před předzesilovačem i kompresorem, výchozí úplně doprava (s. 6, 13). Stupnice neuvedena.', 'min', 'max')
    p.kn('gain', 'Gain', g, 300, y2, 'GAIN: nastavuje zápornou zpětnou vazbu, není to pad; manuál uvádí 40, 50 a 60 dB (s. 6, 13). Počet poloh neověřen – ukládá se natočení.', '40 dB', '60 dB')
    g = 'Compressor'
    text_c(p.d, (760, y1 - 100), 'COMPRESSOR', font(14), p.ink)
    p.sw('comp_in', 'Compressor', g, 620, y1, ['Bypass', 'In'], 'COMPRESSOR BYPASS: nahoru = kompresor zapnutý, přepíná se bez lupnutí (s. 7).')
    p.kn('comp_threshold', 'Threshold', g, 760, y1, 'COMPRESSOR THRESHOLD: doprava víc komprese; ratio závisí na signálu, zhruba 3:1; make-up gain nemá (s. 7). Stupnice neuvedena.', 'min', 'more')
    p.sw('link', 'Link', g, 900, y1, ['Off', 'Link'], 'LINK: nahoru spojí s druhým VOXBOXem přes zadní RCA Link (kompresor i de-esser) (s. 7).')
    p.st('attack', 'Attack', g, 690, y2, ['Fast', 'Medium', 'Slow'], 'ATTACK: manuál jmenuje Fast / Medium / Slow, časy ani počet poloh neuvádí (s. 7).')
    p.st('release', 'Release', g, 850, y2, ['Fast', 'Med Fast', 'Med', 'Med Slow', 'Slow'], 'RELEASE: Fast / Med Fast / Med / Med Slow / Slow (s. 7). Časy v manuálu (ověřené části) neuvedeny.')
    g = 'EQ'
    text_c(p.d, (1400, y1 - 100), 'EQUALIZER', font(14), p.ink)
    p.sw('eq_in', 'EQ', g, 1080, y1, ['Bypass', 'In'], 'EQ BYPASS: nahoru = EQ zapnutý (pasivní EQ ve stylu Pultec) (s. 8).')
    p.st('eq_input', 'EQ Input', g, 1080, y2, ['Line In', 'Pre O/P', 'Insert'], 'EQ INPUT: tři vstupy EQ – Line In / Pre O/P / Insert, přepíná relé (s. 4, 8). Pořadí poloh neověřeno.')
    p.kn('low_freq', 'Low Peak Freq', g, 1240, y1, 'LOW PEAK FREQUENCY: 11 poloh mezi 20 Hz a 1 kHz (s. 8). Jednotlivé polohy manuál nevypisuje – ukládá se natočení.', '20 Hz', '1 kHz')
    p.kn('low_peak', 'Low Peak', g, 1240, y2, 'LOW PEAK: zdvih basů od 0 (rovně) obvykle až do 14 dB (rev 2021; starší revize „až 10 dB“) (s. 8).', '0', '14 dB')
    p.kn('mid_freq', 'Mid Dip Freq', g, 1400, y1, 'MID DIP FREQUENCY: 11 pásem 200 Hz – 7 kHz („1k5“ = 1 500 Hz) (s. 8). Polohy manuál nevypisuje – ukládá se natočení.', '200 Hz', '7 kHz')
    p.kn('mid_dip', 'Mid Dip', g, 1400, y2, 'MID DIP: útlum od 0 (rovně) do −12 dB (s. 8).', '0', '-12 dB')
    p.kn('high_freq', 'High Peak Freq', g, 1560, y1, 'HIGH PEAK FREQUENCY: 11 poloh 1,5 kHz (1k5) – 20 kHz (s. 8). Polohy manuál nevypisuje – ukládá se natočení.', '1k5', '20 kHz')
    p.kn('high_peak', 'High Peak', g, 1560, y2, 'HIGH PEAK: zdvih výšek od 0 (rovně) až do 10 dB (s. 8).', '0', '10 dB')
    g = 'De-Esser'
    text_c(p.d, (1900, y1 - 100), 'DE-ESSER / LIMITER', font(14), p.ink)
    p.sw('deess_in', 'De-Ess', g, 1760, y1, ['Bypass', 'In'], 'DE-ESS BYPASS: nahoru = de-esser / limiter zapnutý, lze přepínat za chodu (s. 8).')
    p.kn('deess_select', 'De-Ess Select', g, 1900, y1, 'DE-ESS SELECT: otočný přepínač pásma de-esseru, mimo jiné 3 kHz; poloha LIMIT = plochý opto limiter jako LA-2A (s. 8). Ostatní polohy a jejich pořadí v ověřeném textu nejsou – ukládá se natočení.', '', '')
    p.kn('deess_threshold', 'Threshold', g, 1900, y2, 'THRESHOLD (de-esser): doprava víc de-essingu; v poloze LIMIT nastav proti přebuzení (s. 8). Stupnice neuvedena.', 'min', 'more')
    save(p.img, 'manley_voxbox.jpg')
    return dict(id='manley.voxbox', name='Manley VOXBOX', manufacturer='Manley Laboratories', formFactor='19" 3U', kind='preamp', category='tracking',
                w=p.W, h=p.H, image='manley_voxbox.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Owner\'s Manual VOXBOX (rev Aug 2021), rozmístění orientační – z fotky se nečte. Nástrojový jack, vypínač, VU a přepínač měřidla se neukládají.',
                sources=[SRC_MAN, SRC_OLD],
                openQuestions=['Rozmístění ovladačů neověřeno (manuál neuvádí pořadí zleva doprava) – pošli fotku zepředu.',
                               'Výška 3U jen ze specifikací (nečteno doslovně) – ověřit.',
                               'Polohy kmitočtových přepínačů EQ (3 × 11 poloh), De-Ess Select (kromě 3 kHz a LIMIT) a Gain (kromě 40/50/60 dB) ověřený text nevypisuje – uloženo jako natočení.',
                               'Attack: počet a pořadí poloh neuvedeny (uloženo Fast/Medium/Slow). Low Filter: popisky poloh odvozeny z „FLAT = BYPASS“ a „80 nebo 120 Hz“.',
                               'Low Peak: rev 2021 „až 14 dB“, starší revize „až 10 dB“ – záleží na výrobní sérii.',
                               'Přepínač měřidla (Meter Select) vynechán: ověřené jsou jen polohy EQ Out a Pre O/P; zvuk neovlivňuje.'],
                controls=p.c)


H = {
 'phantom': 'Phantom: fantomové napájení 48 V (svítí LED). Jen pro FET kondenzátorové mikrofony – nikdy pro dynamické, elektronkové, páskové, PZM ani bateriové (páskové a PZM se můžou poškodit). Před přepnutím ztlum monitory.',
 'phase': 'Phase (vlastně polarita): 0 / 180 pro mikrofon, uprostřed LINE – odpojí mic transformátor, použij pro linkový i nástrojový vstup vpředu. 180 se hodí na spodní mikrofon virblu nebo když zpěvák slyší ve sluchátkách „mimo fázi“. Bez linkového vstupu funguje LINE jako mute.',
 'low_filter': 'Low Filter: jemná horní propust 6 dB/okt. na mikrofonu, lince i nástroji. FLAT = vypnuto; basy můžeš seříznout na 80 nebo 120 Hz (proti dunění a hluku).',
 'input': 'Input: atenuátor, ne hlasitost – ubírá úroveň před předzesilovačem a kompresorem. Výchozí poloha úplně doprava; ubírej, když je signál moc silný.',
 'gain': 'Gain: zisk přes zpětnou vazbu (není to pad). 40 dB = nejčistší a nejméně šumu, 50 = normální nastavení, 60 = skoro bez zpětné vazby, „horké“. Počet poloh na panelu neověřen.',
 'comp_in': 'Compressor: nahoru = opto kompresor zapnutý, dolů obejitý. Přepíná se bez lupnutí, klidně během hudby.',
 'comp_threshold': 'Threshold (kompresor): doprava víc komprese. Ratio zhruba 3:1 podle signálu. Make-up gain nemá – úroveň doženeš jinde (Input / Gain).',
 'attack': 'Attack: Fast / Medium / Slow. Na zpěv střední nasazení; jako LA-2A Fast, jako LA-3A Slow nebo Medium. Slow + Release Slow = jako „jezdit fejdrem“.',
 'release': 'Release: Fast (jako Manley ELOP, nejlépe 3–8 dB stažení), Med Fast (jako staré LA-2A, laděno na bicí a basu), Med a Med Slow (obvyklá volba na zpěv), Slow (nejméně slyšitelný).',
 'link': 'Link: nahoru = spojí kompresor i de-esser s druhým VOXBOXem přes zadní RCA Link, oba pak stahují stejně. Nastav na obou stejně.',
 'eq_in': 'EQ: nahoru = pasivní EQ ve stylu Pultec zapnutý, dolů obejitý.',
 'eq_input': 'EQ Input: co jde do EQ – Line In (zadní linkový vstup), Pre O/P (výstup předzesilovače a kompresoru, běžně), Insert (externí procesor, třeba gate, nebo jiná stopa). Umožní porovnat bez poklesu úrovně.',
 'low_freq': 'Low Peak Freq: kmitočet zdvihu basů, 11 poloh mezi 20 Hz a 1 kHz (polohy pod 200 Hz jsou navíc proti původnímu Pultecu).',
 'low_peak': 'Low Peak: zdvih basů od 0 (rovně) obvykle až do 14 dB (starší kusy do 10 dB).',
 'mid_freq': 'Mid Dip Freq: kmitočet útlumu středů, 11 pásem 200 Hz – 7 kHz („1k5“ = 1 500 Hz).',
 'mid_dip': 'Mid Dip: útlum středů od 0 do −12 dB. Manuál radí spíš ubírat než přidávat; lehký řez na 5 nebo 7 kHz zkrotí rezonanci některých mikrofonů.',
 'high_freq': 'High Peak Freq: kmitočet zdvihu výšek, 11 poloh 1,5 kHz – 20 kHz (nad 5 kHz navíc proti Pultecu). Některé kmitočty můžou zvýraznit sykavky.',
 'high_peak': 'High Peak: zdvih výšek od 0 do 10 dB. Na „vzduch“ a jas zkus 16 nebo 20 kHz.',
 'deess_in': 'De-Ess: nahoru = de-esser (nebo limiter v poloze LIMIT) zapnutý. Pasivní, lze přepínat během hudby.',
 'deess_select': 'De-Ess Select: pásmo, které de-esser tlumí – např. 3 kHz (tam je sluch nejcitlivější). LIMIT = bez volby kmitočtu, plochý opto limiter podobný LA-2A.',
 'deess_threshold': 'Threshold (de-esser): doprava víc de-essingu. V poloze LIMIT ho nastav tak, aby nic nepřebudilo – sleduj špičkové měřidlo nahrávání.',
}
HELP = {'manley.voxbox': {'source': 'Manley VOXBOX Owner\'s Manual rev Aug 2021, s. 4, 6–8, 12–13 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'manley.voxbox', 'manufacturer': 'Manley', 'model': 'VOXBOX', 'kind': 'preamp', 'format': '19" 3U',
     'status': 'profil manley.voxbox hotový – běh 2. 1. 2027 09:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Manley VOXBOX Owner\'s Manual rev Aug 2021, ' + URL_MAN,
     'note': 'kanálový pás: elektronkový mic pre, opto kompresor, pasivní EQ (Pultec styl), de-esser/limiter, 21 ovladačů.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [voxbox()]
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
