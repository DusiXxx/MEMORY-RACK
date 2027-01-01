# Vlastni kresba panelu + profil (beh 1. 1. 2027, 16:16 UTC = 17:16 Praha): Drawmer 1974 a Drawmer 1976.
# Hodnoty VYHRADNE podle Operator's Manual (Drawmer Electronics Ltd.):
#  - 1974 Stereo Parametric Equaliser, (c) 2019, schema "1974 ver 01 A 25/04/19", Control Description ~s. 8-10,
#    kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1974-eq-manual.pdf
#  - 1976 Stereo 3 Band Saturation and Width Processor, (c) 2019, schema "1976 ver 01 A 04/04/19",
#    Control Description s. 6-7, Quick Setup s. 8, kopie u prodejce vintageking.com/cdn/shop/files/drawmer-1976-manual.pdf
# Oba manualy: 19" 1U, jedna sada ovladacu pro oba kanaly (stereo). Rozmisteni ani typ ovladacu neuvadeji
# -> layoutVerified=False, verified=False, fotka kresbu necte. Cisla stran odvozena z textu PDF (+-1).
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01k.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import save, OUT, vu
from build_gear_2027_01_01j import Panel

URL_74 = 'vintageking.com/cdn/shop/files/drawmer-1974-eq-manual.pdf'
URL_76 = 'vintageking.com/cdn/shop/files/drawmer-1976-manual.pdf'
SRC_74 = ('Drawmer 1974 – „Stereo Parametric Equaliser Operator\'s Manual“ (© 2019 Drawmer Electronics Ltd., schéma „1974 ver 01 A 25/04/19“), Control Description s. 8–10 (±1), Tips, oficiální manuál, kopie u prodejce ' +
          URL_74 + ' (čteno 1. 1. 2027)')
SRC_76 = ('Drawmer 1976 – „Stereo 3 Band Saturation and Width Processor Operator\'s Manual“ (© 2019 Drawmer Electronics Ltd., schéma „1976 ver 01 A 04/04/19“), Control Description s. 6–7, Quick Setup s. 8, Tips s. 9–11, oficiální manuál, kopie u prodejce ' +
          URL_76 + ' (čteno 1. 1. 2027)')
LOW_SLOPE = ['6 dB', '9 dB', '12 dB', 'Peak']
HIGH_SLOPE = ['6 dB', '12 dB']


def d1974():
    p = Panel('DRAWMER 1974')
    p.kn('input_gain', 'Input Gain', 'Input', 300, 'INPUT GAIN: −15 až +15 dB, přizpůsobí úroveň předchozího přístroje vstupu EQ (Control Description).', '-15 dB', '+15 dB', '0')
    g = 'Low Cut'
    p.kn('lowcut_freq', 'Low Cut Freq', g, 400, 'LOW CUT FREQUENCY: 10 Hz–225 Hz, plynule; strmost nastavuje Low Slope.', '10 Hz', '225 Hz')
    p.sw('lowcut_in', 'Low Cut In', g, 480, ['Off', 'In'], 'LOW CUT IN: stisknuté = filtr v cestě, svítí LED.')
    g = 'Low'
    p.kn('low_freq', 'Low Freq', g, 580, 'LOW FREQUENCY: 35 Hz–700 Hz, plynule; kmitočet dolního pásma.', '35 Hz', '700 Hz')
    p.st('low_slope', 'Low Slope', g, 670, LOW_SLOPE, 'LOW SLOPE: 6 / 9 / 12 dB na oktávu pro Low Cut; PEAK přidá k 12 dB/okt. úzký zdvih na kmitočtu zlomu (kopák).')
    p.kn('low_gain', 'Low Cut/Boost', g, 760, 'LOW CUT/BOOST: −12 až +12 dB, nelineární stupnice.', '-12 dB', '+12 dB', '0')
    g = 'Low-Mid'
    p.kn('lowmid_freq', 'Low-Mid Freq', g, 860, 'LOW-MID FREQUENCY: 55 Hz–2,1 kHz.', '55 Hz', '2.1 kHz')
    p.kn('lowmid_bw', 'Low-Mid Bandwidth', g, 950, 'LOW-MID BANDWIDTH: 0,33 až 3,3 oktávy, plně parametrické.', '0.33 oct', '3.3 oct')
    p.kn('lowmid_gain', 'Low-Mid Cut/Boost', g, 1040, 'LOW-MID CUT/BOOST: −12 až +12 dB.', '-12 dB', '+12 dB', '0')
    g = 'High-Mid'
    p.kn('highmid_freq', 'High-Mid Freq', g, 1140, 'HIGH-MID FREQUENCY: 400 Hz–14 kHz.', '400 Hz', '14 kHz')
    p.kn('highmid_bw', 'High-Mid Bandwidth', g, 1230, 'HIGH-MID BANDWIDTH: 0,33 až 3,3 oktávy.', '0.33 oct', '3.3 oct')
    p.kn('highmid_gain', 'High-Mid Cut/Boost', g, 1320, 'HIGH-MID CUT/BOOST: −12 až +12 dB.', '-12 dB', '+12 dB', '0')
    g = 'High'
    p.kn('high_freq', 'High Freq', g, 1420, 'HIGH FREQUENCY: 1,2 kHz–20 kHz.', '1.2 kHz', '20 kHz')
    p.st('high_slope', 'High Slope', g, 1510, HIGH_SLOPE, 'HIGH SLOPE: 6 / 12 dB na oktávu pro High Cut.')
    p.kn('high_gain', 'High Cut/Boost', g, 1600, 'HIGH CUT/BOOST: −12 až +12 dB.', '-12 dB', '+12 dB', '0')
    g = 'High Cut'
    p.kn('highcut_freq', 'High Cut Freq', g, 1700, 'HIGH CUT FREQUENCY: 4 kHz–32 kHz, plynule; strmost nastavuje High Slope.', '4 kHz', '32 kHz')
    p.sw('highcut_in', 'High Cut In', g, 1780, ['Off', 'In'], 'HIGH CUT IN: stisknuté = filtr v cestě, svítí LED.')
    p.sw('bypass', 'Bypass', 'Output', 1900, ['Off', 'On'], 'POWER BYPASS: Off – On, hard-wire bypass celého 1974.')
    save(p.img, 'drawmer_1974.jpg')
    return dict(id='drawmer.1974', name='Drawmer 1974', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='eq', category='mixing',
                w=p.W, h=p.H, image='drawmer_1974.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1974 (2019), rozmístění a pořadí orientační – z fotky se nečte. LED O/L a Power se neukládají.',
                sources=[SRC_74],
                openQuestions=['Rozmístění a pořadí manuál neuvádí (čísla popisků v PDF nejdou přiřadit). Pošli fotku zepředu.',
                               'Manuál zmiňuje „21 position indented“ potenciometry, ale neříká, které ovladače; uloženo jako plynulé knoby.',
                               'Typy ovladačů Low/High Slope a Power Bypass neuvedeny (uloženo jako přepínače).',
                               'Směr stupnic neuveden (uloženo vlevo = min).'],
                controls=p.c)


def d1976():
    p = Panel('DRAWMER 1976')
    p.kn('input_trim', 'Input', 'Input', 300, 'INPUT LEVEL TRIM: OFF až +15 dB; víc = víc budí saturační pásma (s. 6).', 'Off', '+15 dB')
    vu(p.d, 360, 80, 460, 160, (120, 200, 90), (20, 20, 20), 'IN')
    p.kn('xover_low', 'Low X-Over', 'Crossover', 540, 'LOW X-OVER FREQUENCY: 70 Hz–1,5 kHz, dělicí kmitočet Low/Mid, 6 dB/okt. (s. 6).', '70 Hz', '1.5 kHz')
    p.kn('xover_high', 'High X-Over', 'Crossover', 630, 'HIGH X-OVER FREQUENCY: 800 Hz–15 kHz, dělicí kmitočet Mid/High (s. 6).', '800 Hz', '15 kHz')
    x = 750
    for band in ('Low', 'Mid', 'High'):
        b = band.lower() + '_'
        p.kn(b + 'saturate', band + ' Saturate', band, x, 'SATURATE (' + band + '): 0–10, doprava víc harmonického zkreslení (s. 7).', '0', '10')
        p.kn(b + 'width', band + ' Width', band, x + 90, 'WIDTH (' + band + '): −5 (MONO) až +5 (WIDE), 0 = beze změny (s. 7).', '-5', '+5', '0')
        p.kn(b + 'level', band + ' Level', band, x + 180, 'LEVEL (' + band + '): OFF až +6 (jednotka neuvedena), vyrovná změnu úrovně po Saturate/Width (s. 7).', 'Off', '+6')
        p.sw(b + 'bypass', band + ' Bypass', band, x + 260, ['Off', 'On'], 'BYPASS (' + band + '): ON = pásmo jde do součtu bez saturace, šířky a zisku (s. 7).')
        p.sw(b + 'mute', band + ' Mute', band, x + 320, ['Off', 'On'], 'MUTE (' + band + '): ON = pásmo na výstupu umlčeno (s. 7).')
        x += 400
    p.kn('output_trim', 'Output', 'Output', 1980, 'OUTPUT LEVEL TRIM: OFF až +12 dB, výstupní úroveň po sečtení pásem (s. 7).', 'Off', '+12 dB')
    p.sw('mono', 'Mono', 'Output', 2080, ['Off', 'On'], 'MONO: ON sečte L a P – kontrola mono kompatibility, ne nástroj pro nahrávání (s. 7).')
    p.sw('bypass', 'Bypass', 'Output', 2160, ['Off', 'On'], 'BYPASS: ON = hard-wire bypass celého přístroje (s. 7).')
    save(p.img, 'drawmer_1976.jpg')
    return dict(id='drawmer.1976', name='Drawmer 1976', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='other', category='mixing',
                w=p.W, h=p.H, image='drawmer_1976.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1976 (2019), rozmístění a pořadí orientační – z fotky se nečte. Vstupní LED měřidlo, výstupní 16-LED VU a Power LED se neukládají.',
                sources=[SRC_76],
                openQuestions=['Rozmístění a pořadí manuál neuvádí. Pošli fotku zepředu.',
                               'Level pásem: rozsah „OFF – +6“ bez jednotky; Quick Setup přitom mluví o „0dB“ ve svislé poloze – ověř stupnici.',
                               'Zda jsou knoby aretované a kolik mají poloh, manuál neuvádí (uloženo jako plynulé).',
                               'Typy přepínačů Bypass/Mute/Mono neuvedeny (manuál jen „ON – OFF“).'],
                controls=p.c)


C74 = {
    'input_gain': 'Input Gain: −15 až +15 dB. Přizpůsobí úroveň vstupu – příliš nízko a pásma musí víc zdvihat, příliš vysoko a ubude rezervy. Když svítí O/L, stáhni Input Gain.',
    'lowcut_freq': 'Low Cut Freq: dolní propust 10–225 Hz (plynule), strmost dává Low Slope. Manuál: na zpěv kolem 100 Hz při 12 dB/okt.',
    'lowcut_in': 'Low Cut In: zapne dolní propust (svítí LED).',
    'low_freq': 'Low Freq: 35–700 Hz, kmitočet dolního pásma.',
    'low_slope': 'Low Slope: strmost Low Cut 6 / 9 / 12 dB na oktávu; Peak = 12 dB/okt. s úzkým zdvihem na kmitočtu zlomu. Manuál: Peak zkus na kopák.',
    'low_gain': 'Low Cut/Boost: ±12 dB v dolním pásmu (nelineární stupnice – jemnější kolem nuly).',
    'lowmid_freq': 'Low-Mid Freq: 55 Hz–2,1 kHz, plně parametrické pásmo.',
    'lowmid_bw': 'Low-Mid Bandwidth: šířka 0,33–3,3 oktávy. Manuál: úzká na potlačení problému, široká s mírným zdvihem na tvarování barvy.',
    'lowmid_gain': 'Low-Mid Cut/Boost: ±12 dB.',
    'highmid_freq': 'High-Mid Freq: 400 Hz–14 kHz. Manuál: kytara 1,2 / 2 / 3 kHz, začni s šířkou kolem 1 oktávy.',
    'highmid_bw': 'High-Mid Bandwidth: šířka 0,33–3,3 oktávy. Hledání problému: úzká šířka, velký zdvih, projeď kmitočet a pak ho potlač.',
    'highmid_gain': 'High-Mid Cut/Boost: ±12 dB.',
    'high_freq': 'High Freq: 1,2–20 kHz, kmitočet horního pásma.',
    'high_slope': 'High Slope: strmost High Cut 6 nebo 12 dB na oktávu.',
    'high_gain': 'High Cut/Boost: ±12 dB v horním pásmu.',
    'highcut_freq': 'High Cut Freq: horní propust 4–32 kHz (plynule), strmost dává High Slope. Manuál: na zpěv kolem 10 kHz při 12 dB/okt.',
    'highcut_in': 'High Cut In: zapne horní propust (svítí LED).',
    'bypass': 'Bypass (Power Bypass): hard-wire bypass celého přístroje – porovnání s/bez EQ.',
}
C76 = {
    'input_trim': 'Input: OFF až +15 dB. Víc vstupu = víc saturace ve všech pásmech. Manuál: nastav, aby většinu času svítila prostřední žlutá LED; přednostně dolaď vstup, ne tři Saturate.',
    'xover_low': 'Low X-Over: 70 Hz–1,5 kHz, hranice mezi pásmy Low a Mid (6 dB/okt.). Manuál: začni úplně vlevo a posouvej podle materiálu, pásma poslouchej přes Mute a Bypass.',
    'xover_high': 'High X-Over: 800 Hz–15 kHz, hranice mezi pásmy Mid a High. Manuál: začni úplně vpravo.',
    'output_trim': 'Output: OFF až +12 dB, výstupní úroveň po sečtení pásem.',
    'mono': 'Mono: sečte L a P – jen kontrola, co se v mono ztratí; manuál doporučuje ho na konci zapnout a zase vypnout.',
    'bypass': 'Bypass: hard-wire bypass celého přístroje – porovnání s/bez zpracování. Výstupní VU pak ukazuje vstup.',
}
for band in ('Low', 'Mid', 'High'):
    b = band.lower() + '_'; k = ' (pásmo ' + band + ')'
    C76.update({
        b + 'saturate': 'Saturate' + k + ': 0–10, 0 = žádná saturace. Přidávej, až je slyšet, a trochu uber; pak vyrovnej Level.',
        b + 'width': 'Width' + k + ': −5 (mono) až +5 (široké), 0 = beze změny. Užší zvedá úroveň pásma, širší ji snižuje.' + (' Manuál: basy drž v mono (Low úplně vlevo), důležité hlavně pro vinyl.' if band == 'Low' else ''),
        b + 'level': 'Level' + k + ': OFF až +6, vyrovná změnu hlasitosti po Saturate a Width.',
        b + 'bypass': 'Bypass' + k + ': ON = pásmo jde do součtu nezpracované (bez saturace, šířky a zisku).',
        b + 'mute': 'Mute' + k + ': ON = pásmo se umlčí – poslech ostatních pásem při hledání dělicích kmitočtů.',
    })
HELP = {
    'drawmer.1974': {'source': 'Drawmer 1974 Operator\'s Manual (© 2019), Control Description a Tips (' + URL_74 + ')', 'controls': C74},
    'drawmer.1976': {'source': 'Drawmer 1976 Operator\'s Manual (© 2019), s. 6–11 (' + URL_76 + ')', 'controls': C76},
}

DB_NEW = [
    {'id': 'drawmer.1974', 'manufacturer': 'Drawmer', 'model': '1974', 'kind': 'eq', 'format': '19" 1U',
     'status': 'profil drawmer.1974 hotový – běh 1. 1. 2027 17:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1974 Operator\'s Manual (© 2019), kopie u prodejce ' + URL_74,
     'note': 'stereo parametrický EQ, 4 pásma + Low/High Cut, 18 ovladačů; „21 position“ aretace nepřiřazená (openQuestions).'},
    {'id': 'drawmer.1976', 'manufacturer': 'Drawmer', 'model': '1976', 'kind': 'other', 'format': '19" 1U',
     'status': 'profil drawmer.1976 hotový – běh 1. 1. 2027 17:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1976 Operator\'s Manual (© 2019), kopie u prodejce ' + URL_76,
     'note': 'stereo 3pásmová saturace a šířka, 21 ovladačů; jednotka Level pásem neuvedena.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1974(), d1976()]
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
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        extra = [k for k in h if k not in {x['id'] for x in p['controls']}]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss, 'navic:', extra)
