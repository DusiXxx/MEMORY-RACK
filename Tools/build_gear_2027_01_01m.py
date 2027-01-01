# Vlastni kresba panelu + profil (beh 1. 1. 2027, 20:16 UTC = 21:16 Praha): Drawmer 1971 a Drawmer 1977.
# Hodnoty VYHRADNE podle Operator's Manual (Drawmer Electronics Ltd.):
#  - 1971 Dual Parametric Equaliser, (c) 2024, schema "1971 ver 01 B 25/3/24", Control Description s. 8-10,
#    kopie u prodejce api.meleven.de/out/sea/6d.f0.87.1971manualen.PDF
#  - 1977 Channel Strip, (c) 2023, schema "1977 ver 01 A 23/05/23", Control Description s. 6-9,
#    kopie u distributora www.soundhouse.co.jp/download/drawmer/1977operatorsmanual.pdf
# Oba 19" 2U. Rozmisteni ani typ vetsiny ovladacu manualy v textu neuvadeji
# -> layoutVerified=False, verified=False, fotka kresbu necte. Cisla stran odvozena z textu PDF (+-1).
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01m.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT, vu
from build_gear_2027_01_01l import Panel2U

URL_71 = 'api.meleven.de/out/sea/6d.f0.87.1971manualen.PDF'
URL_77 = 'www.soundhouse.co.jp/download/drawmer/1977operatorsmanual.pdf'
SRC_71 = ('Drawmer 1971 – „Dual Parametric Equaliser Operator\'s Manual“ (© 2024 Drawmer Electronics Ltd., schéma „1971 ver 01 B 25/3/24“), Control Description s. 8–10, Tips (±1), oficiální manuál, kopie u prodejce ' +
          URL_71 + ' (čteno 1. 1. 2027)')
SRC_77 = ('Drawmer 1977 – „Channel Strip Operator\'s Manual“ (© 2023 Drawmer Electronics Ltd., schéma „1977 ver 01 A 23/05/23“), Control Description s. 6–9 (±1), oficiální manuál, kopie u distributora ' +
          URL_77 + ' (čteno 1. 1. 2027)')
OFFON = ['Off', 'On']
SLOPE_LO = ['6 dB', '9 dB', '12 dB', 'Peak']
SLOPE_HI = ['6 dB', '12 dB']
GAIN12 = ['%d dB' % (6 * i) for i in range(12)]
SEL_77 = ['Mic +48V', 'Mic 200 Ω', 'Mic 600 Ω', 'Mic 2.4 kΩ', 'Line', 'Instrument']


def d1971():
    p = Panel2U('DRAWMER 1971')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (300, y + 60), 'CH %d' % ch, font(12), p.ink)
        x = 360
        p.kn(k + 'input_gain', 'Input', g, x, y, 'INPUT GAIN: −15 dB až +15 dB, přizpůsobí úroveň vstupu čtyřem pásmům (s. 8).', '-15 dB', '+15 dB', '0')
        p.kn(k + 'lowcut_freq', 'Low Cut', g, x + 85, y, 'LOW CUT FREQUENCY: plynule 10 Hz – 240 Hz, zeslabí vše pod nastaveným kmitočtem (s. 8).', '10 Hz', '240 Hz')
        p.sw(k + 'lowcut_in', 'In', g, x + 150, y, OFFON, 'LOW CUT IN: Off – On, zapnutý filtr ukazuje LED (s. 8).')
        x = 560; b = 'low'
        p.kn(k + b + '_freq', 'Low Freq', g, x, y, 'LOW FREQUENCY: plynule 35 Hz – 700 Hz (s. 8).', '35 Hz', '700 Hz')
        p.st(k + b + '_slope', 'Slope', g, x + 80, y, SLOPE_LO, 'LOW SLOPE: 6 dB / 9 dB / 12 dB / PEAK na oktávu; PEAK přidá úzký zvon na koleni 12dB filtru (s. 8).')
        p.kn(k + b + '_gain', 'Cut/Boost', g, x + 160, y, 'LOW CUT/BOOST: −12 dB až +12 dB, nelineární stupnice (s. 8).', '-12 dB', '+12 dB', '0')
        p.sw(k + b + '_crush', 'Crush', g, x + 225, y, OFFON, 'CRUSH: Off – On, kompresor s pevnými časy a automatickým dorovnáním zisku jen v tomto pásmu (s. 8).')
        p.sw(k + b + '_in', 'In', g, x + 280, y, OFFON, 'LOW IN: Off – On, zařadí pásmo; LED svítí, když je pásmo v cestě (s. 8).')
        for b, nm, x, fmn, fmx, pg in (('lowmid', 'Low-Mid', 900, '60 Hz', '2.1 kHz', 9), ('highmid', 'High-Mid', 1240, '450 Hz', '13.7 kHz', 9)):
            p.kn(k + b + '_freq', nm + ' Freq', g, x, y, '%s FREQUENCY: plynule %s – %s (s. %d).' % (nm.upper(), fmn, fmx, pg), fmn, fmx)
            p.kn(k + b + '_bw', 'Bandwidth', g, x + 80, y, '%s BANDWIDTH: 0,33 – 3,3 oktávy, plně plynule; šířka v oktávách, ne Q (s. %d).' % (nm.upper(), pg), '0.33 oct', '3.3 oct')
            p.kn(k + b + '_gain', 'Cut/Boost', g, x + 160, y, '%s CUT/BOOST: −12 dB až +12 dB (s. %d).' % (nm.upper(), pg), '-12 dB', '+12 dB', '0')
            p.sw(k + b + '_crush', 'Crush', g, x + 225, y, OFFON, 'CRUSH: Off – On, kompresor s automatickým dorovnáním zisku v pásmu (s. %d).' % pg)
            p.sw(k + b + '_in', 'In', g, x + 280, y, OFFON, '%s IN: Off – On, zařadí pásmo, svítí LED (s. %d).' % (nm.upper(), pg))
        x = 1580; b = 'high'
        p.kn(k + b + '_freq', 'High Freq', g, x, y, 'HIGH FREQUENCY: 1,2 kHz – 20 kHz (s. 9).', '1.2 kHz', '20 kHz')
        p.st(k + b + '_slope', 'Slope', g, x + 80, y, SLOPE_HI, 'HIGH SLOPE: 6 dB / 12 dB na oktávu (s. 9).')
        p.kn(k + b + '_gain', 'Cut/Boost', g, x + 160, y, 'HIGH CUT/BOOST: −12 dB až +12 dB (s. 9).', '-12 dB', '+12 dB', '0')
        p.sw(k + b + '_crush', 'Crush', g, x + 225, y, OFFON, 'CRUSH: Off – On, kompresor s automatickým dorovnáním zisku v pásmu (s. 9).')
        p.sw(k + b + '_in', 'In', g, x + 280, y, OFFON, 'HIGH IN: Off – On, zařadí pásmo, svítí LED (s. 9).')
        x = 1930
        p.kn(k + 'highcut_freq', 'High Cut', g, x, y, 'HIGH CUT FREQUENCY: plynule 4 kHz – 31 kHz, zeslabí vše nad nastaveným kmitočtem (s. 10).', '4 kHz', '31 kHz')
        p.sw(k + 'highcut_in', 'In', g, x + 65, y, OFFON, 'HIGH CUT IN: Off – On, zapnutý filtr ukazuje LED (s. 10).')
        p.kn(k + 'output_gain', 'Output', g, x + 150, y, 'OUTPUT GAIN: −15 dB až +15 dB, nastav podle měřidla (s. 10).', '-15 dB', '+15 dB', '0')
        p.sw(k + 'bypass', 'Bypass', g, x + 225, y, OFFON, 'BYPASS: Off – On, hard-wire bypass celého kanálu (s. 10).')
    save(p.img, 'drawmer_1971.jpg')
    return dict(id='drawmer.1971', name='Drawmer 1971', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='eq', category='mixing',
                w=p.W, h=p.H, image='drawmer_1971.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1971 (2024), rozmístění a pořadí orientační – z fotky se nečte. Měřidla, LED E.Q. O/L a Power se neukládají.',
                sources=[SRC_71],
                openQuestions=['Rozmístění a pořadí manuál v textu neuvádí (jen číslované popisky na obrázku). Pošli fotku zepředu.',
                               'Ovladače jsou v manuálu popsané jednou; zdvojení pro 2 kanály odvozeno z „2 channels of fully featured 4-band parametric EQ“ – ověř, zda má každý kanál vlastní Input, Output a Bypass.',
                               'Rozsahy Low Cut/High Cut: úvod manuálu 10–225 Hz a 4–32 kHz, Control Description 10–240 Hz a 4–31 kHz (uloženo podle Control Description).',
                               'Typy ovladačů (plynulé × s aretací) a směr stupnic manuál neuvádí (uloženo vlevo = min).'],
                controls=p.c)


def d1977():
    p = Panel2U('DRAWMER 1977')
    g = 'Preamp'; y = p.ROWS[0]
    p.st('select', 'Select', g, 330, y, SEL_77, 'SELECT: Mic +48V / Mic 200 Ω / Mic 600 Ω / Mic 2,4 kΩ / Line / Instrument – vstup a zátěž mikrofonu; při +48V svítí červená LED (s. 6).')
    p.st('gain', 'Gain', g, 430, y, GAIN12, 'GAIN: 12 poloh po 6 dB, 0 až +66 dB (Mic), −24 až +42 dB (Instrument); Line a Instrument mají automatický pad 24 dB (s. 6).')
    p.sw('phase', 'Phase', g, 520, y, OFFON, 'PHASE REVERSE: Off – On, otočí polaritu (s. 6).')
    p.kn('hpf_freq', 'High Pass', g, 610, y, 'HIGH PASS FILTER: plynule 16 Hz – 130 Hz, 12 dB/okt. (s. 6).', '16 Hz', '130 Hz')
    p.sw('hpf_in', 'HPF In', g, 690, y, OFFON, 'HIGH PASS FILTER Off – On: zapne filtr, pro porovnání A/B (s. 6).')
    p.sw('order', 'EQ>Comp', g, 770, y, ['EQ>Comp', 'Comp>EQ'], 'E.Q.>COMP / COMP>E.Q.: pořadí EQ a kompresoru; EQ před kompresorem zní tepleji, za ním čistěji (s. 6).')
    g = 'EQ'
    p.kn('low_freq', 'Low Freq', g, 900, y, 'LOW FREQUENCY: plynule 40 Hz – 725 Hz (s. 7).', '40 Hz', '725 Hz')
    p.st('low_slope', 'Slope', g, 990, y, SLOPE_LO, 'LOW SLOPE: 6 dB / 9 dB / 12 dB / PEAK; PEAK přidá úzký zvon na koleni 12dB filtru (s. 7).')
    p.kn('low_gain', 'Cut/Boost', g, 1080, y, 'LOW CUT/BOOST: −12 dB až +12 dB (s. 7).', '-12 dB', '+12 dB', '0')
    p.kn('mid_freq', 'Mid Freq', g, 1200, y, 'MID FREQUENCY: 140 Hz – 13 kHz (s. 7).', '140 Hz', '13 kHz')
    p.kn('mid_bw', 'Bandwidth', g, 1290, y, 'MID BANDWIDTH: 0,25 – 2,75 oktávy, plně parametrický (s. 7).', '0.25 oct', '2.75 oct')
    p.kn('mid_gain', 'Cut/Boost', g, 1380, y, 'MID CUT/BOOST: −12 dB až +12 dB (s. 7).', '-12 dB', '+12 dB', '0')
    p.kn('high_freq', 'High Freq', g, 1500, y, 'HIGH FREQUENCY: 530 Hz – 20 kHz (s. 7).', '530 Hz', '20 kHz')
    p.st('high_slope', 'Slope', g, 1590, y, SLOPE_HI, 'HIGH SLOPE: 6 dB / 12 dB (s. 7).')
    p.kn('high_gain', 'Cut/Boost', g, 1680, y, 'HIGH CUT/BOOST: −12 dB až +12 dB (s. 7).', '-12 dB', '+12 dB', '0')
    p.sw('eq_in', 'E.Q.', g, 1770, y, OFFON, 'E.Q. SWITCH: Off – On, hard-wire bypass celé sekce EQ (s. 7).')
    vu(p.d, 1900, y - 55, 2100, y + 45, (235, 205, 80), (20, 20, 20), 'VU')
    p.sw('vu_pad', '+10dB Pad', 'Output', 2200, y, ['VU', '+10 dB'], '+10dB PAD: VU – +10 dB, posune stupnici měřidla (s. 9).')
    g = 'Compressor'; y = p.ROWS[1]
    p.kn('threshold', 'Threshold', g, 330, y, 'THRESHOLD: −40 dB až +20 dB; měkké koleno začíná pár dB pod prahem (s. 8).', '-40 dB', '+20 dB')
    p.kn('ratio', 'Ratio', g, 420, y, 'RATIO: 1:1 až 10:1 (s. 8).', '1:1', '10:1')
    p.kn('attack', 'Attack', g, 510, y, 'ATTACK: 0,2 ms až 100 ms (s. 8).', '0.2 ms', '100 ms')
    p.kn('release', 'Release', g, 600, y, 'RELEASE: 0,05 s až 2 s (s. 8).', '0.05 s', '2 s')
    p.sw('big', 'Big', g, 680, y, OFFON, 'BIG: Off – On, postranní řetězec méně citlivý na basy (s. 8).')
    p.sw('air', 'Air', g, 750, y, OFFON, 'AIR: Off – On, vrátí výšky po silné kompresi (s. 8).')
    p.sw('pgm', 'PGM', g, 820, y, OFFON, 'PGM: Off – On, release se přizpůsobuje dynamice signálu (s. 8).')
    p.sw('comp_in', 'Comp.', g, 890, y, OFFON, 'COMP. SWITCH: Off – On, hard-wire bypass kompresoru (s. 9).')
    g = 'Saturate'
    p.kn('sat_level', 'Saturate', g, 1020, y, 'SATURATE LEVEL: 0 – 10 (s. 8).', '0', '10')
    p.sw('sat_type1', 'Type 1', g, 1100, y, OFFON, 'TYPE (1): Off – On, ubere basy před saturací (s. 8).')
    p.sw('sat_type2', 'Type 2', g, 1170, y, OFFON, 'TYPE (2): Off – On, ubere výšky za saturací (s. 8).')
    g = 'Output'
    p.kn('makeup_gain', 'Make Up Gain', g, 1320, y, 'MAKE UP GAIN: −10 dB až +20 dB (s. 9).', '-10 dB', '+20 dB', '0')
    p.kn('mix', 'Mix', g, 1420, y, 'MIX: Wet / Dry, paralelní komprese; číselná stupnice neuvedena (s. 9).', 'Dry', 'Wet')
    p.kn('fade', 'Fade', g, 1520, y, 'FADE: Off až +12 dB (s. 9).', 'Off', '+12 dB')
    p.sw('preamp_direct', 'Preamp Direct', g, 1620, y, OFFON, 'PREAMP DIRECT: Off – On, hard-wire cesta z předzesilovače na výstup mimo EQ, kompresor, Mix a Gain (s. 9).')
    save(p.img, 'drawmer_1977.jpg')
    return dict(id='drawmer.1977', name='Drawmer 1977 Channel Strip', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='preamp', category='mixing',
                w=p.W, h=p.H, image='drawmer_1977.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1977 (2023), rozmístění a pořadí orientační – z fotky se nečte. VU měřidlo, 8-LED GR měřidlo, LED +48V a EQ overload se neukládají.',
                sources=[SRC_77],
                openQuestions=['Rozmístění a pořadí manuál v textu neuvádí. Pošli fotku zepředu.',
                               'Saturate: dva přepínače Type jsou v textu bez vlastních popisků (1 = ubere basy před saturací, 2 = ubere výšky za ní) – ověř popisky na panelu.',
                               'Gain: popisky poloh uloženy v režimu Mic (0–66 dB); v Instrument/Line je o 24 dB méně.',
                               'Fade: význam rozsahu „Off – +12 dB“ manuál blíž nepopisuje.',
                               'Typy potenciometrů a směr stupnic manuál neuvádí (uloženo vlevo = min).'],
                controls=p.c)


H71 = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H71.update({
        k + 'input_gain': 'Input' + s + ': −15 až +15 dB. Při silném zdvihu EQ a svítící LED E.Q. O/L manuál radí ubrat Input.',
        k + 'lowcut_freq': 'Low Cut' + s + ': dolní propust 10–240 Hz. Tip z manuálu: zpěv ~100 Hz, kopák pod 20–30 Hz, el. kytara pod 80 Hz.',
        k + 'lowcut_in': 'Low Cut In' + s + ': zapne filtr Low Cut (svítí LED).',
        k + 'low_freq': 'Low Freq' + s + ': 35–700 Hz. Tip: kopák ~80 Hz pro sevřený rockový zvuk, 32 nebo 50 Hz pro dance.',
        k + 'low_slope': 'Low Slope' + s + ': 6 / 9 / 12 dB na oktávu nebo PEAK – úzký zvon na koleni 12dB křivky. Tip: PEAK na kopák.',
        k + 'low_gain': 'Low Cut/Boost' + s + ': ±12 dB, stupnice nelineární.',
        k + 'low_crush': 'Low Crush' + s + ': kompresor jen v basovém pásmu s pevnými časy a automatickým dorovnáním zisku – širší a hutnější zvuk s harmonickými.',
        k + 'low_in': 'Low In' + s + ': zařadí basové pásmo (svítí LED). Vypnuté pásmo je mimo cestu.',
        k + 'lowmid_freq': 'Low-Mid Freq' + s + ': 60 Hz – 2,1 kHz. Tip: akustická kytara – trochu ubrat na 100 nebo 160 Hz.',
        k + 'lowmid_bw': 'Low-Mid Bandwidth' + s + ': šířka 0,33–3,3 oktávy. Na odstranění brumu (50/100 Hz) manuál radí nejužší šířku.',
        k + 'lowmid_gain': 'Low-Mid Cut/Boost' + s + ': ±12 dB.',
        k + 'lowmid_crush': 'Low-Mid Crush' + s + ': kompresor jen v tomto pásmu s automatickým dorovnáním zisku.',
        k + 'lowmid_in': 'Low-Mid In' + s + ': zařadí pásmo (svítí LED).',
        k + 'highmid_freq': 'High-Mid Freq' + s + ': 450 Hz – 13,7 kHz. Tip: el. kytara 1,2 / 2 / 3 kHz, akustika zdvih 5–8 kHz.',
        k + 'highmid_bw': 'High-Mid Bandwidth' + s + ': 0,33–3,3 oktávy. Tip: u kytary začni na 1 oktávě.',
        k + 'highmid_gain': 'High-Mid Cut/Boost' + s + ': ±12 dB.',
        k + 'highmid_crush': 'High-Mid Crush' + s + ': kompresor jen v tomto pásmu s automatickým dorovnáním zisku.',
        k + 'highmid_in': 'High-Mid In' + s + ': zařadí pásmo (svítí LED).',
        k + 'high_freq': 'High Freq' + s + ': 1,2–20 kHz.',
        k + 'high_slope': 'High Slope' + s + ': 6 nebo 12 dB na oktávu.',
        k + 'high_gain': 'High Cut/Boost' + s + ': ±12 dB.',
        k + 'high_crush': 'High Crush' + s + ': kompresor jen ve výškovém pásmu s automatickým dorovnáním zisku.',
        k + 'high_in': 'High In' + s + ': zařadí výškové pásmo (svítí LED).',
        k + 'highcut_freq': 'High Cut' + s + ': horní propust 4–31 kHz. Tip z manuálu: zpěv a kytary ~10 kHz, kopák 10–12 kHz.',
        k + 'highcut_in': 'High Cut In' + s + ': zapne filtr High Cut (svítí LED).',
        k + 'output_gain': 'Output' + s + ': −15 až +15 dB, nastav podle měřidla; když svítí výstupní O/L LED, uber.',
        k + 'bypass': 'Bypass' + s + ': hard-wire bypass – signál jde mimo EQ. Na porovnání s/bez.',
    })
H77 = {
    'select': 'Select: Mic +48V / Mic 200 Ω / 600 Ω / 2,4 kΩ / Line / Instrument. Zátěž mikrofonu mění barvu. +48V jen pro mikrofon, který ho potřebuje.',
    'gain': 'Gain: 12 poloh po 6 dB, 0 až +66 dB pro mikrofon (Line a Instrument mají pad 24 dB, tedy −24 až +42 dB).',
    'phase': 'Phase: otočí polaritu. Hodí se, když se dva mikrofony na jednom zdroji ruší.',
    'hpf_freq': 'High Pass: dolní propust 16–130 Hz, 12 dB/okt. Platí jen se zapnutým HPF In.',
    'hpf_in': 'HPF In: zapne High Pass filtr – vypnutím porovnáš A/B.',
    'order': 'EQ>Comp / Comp>EQ: pořadí sekcí. EQ před kompresorem zní tepleji, za ním čistěji (podle manuálu záleží i na dalším).',
    'low_freq': 'Low Freq: 40–725 Hz.',
    'low_slope': 'Low Slope: 6 / 9 / 12 dB nebo PEAK – úzký zvon na koleni 12dB křivky.',
    'low_gain': 'Low Cut/Boost: ±12 dB. Když svítí overload LED u EQ, uber některý zdvih.',
    'mid_freq': 'Mid Freq: 140 Hz – 13 kHz.',
    'mid_bw': 'Mid Bandwidth: 0,25–2,75 oktávy.',
    'mid_gain': 'Mid Cut/Boost: ±12 dB.',
    'high_freq': 'High Freq: 530 Hz – 20 kHz.',
    'high_slope': 'High Slope: 6 nebo 12 dB.',
    'high_gain': 'High Cut/Boost: ±12 dB.',
    'eq_in': 'E.Q.: zapne sekci EQ; vypnutá = hard-wire bypass.',
    'vu_pad': '+10dB Pad: posune stupnici VU – 0 na měřidle = +10 dB. Pro hlasité signály.',
    'threshold': 'Threshold: −40 až +20 dB. Měkké koleno začíná pár dB pod prahem.',
    'ratio': 'Ratio: 1:1 až 10:1.',
    'attack': 'Attack: 0,2–100 ms.',
    'release': 'Release: 0,05–2 s.',
    'big': 'Big: postranní řetězec méně reaguje na basy – manuál ho doporučuje na bus kompresi.',
    'air': 'Air: vrátí výšky po silné kompresi.',
    'pgm': 'PGM: release se přizpůsobuje dynamice signálu.',
    'comp_in': 'Comp.: zapne kompresor; vypnutý = hard-wire bypass.',
    'sat_level': 'Saturate: 0–10, míra saturace. S oběma Type vypnutými běží přes celé pásmo a může znít ostře.',
    'sat_type1': 'Type 1: ubere basy před saturací – basy zůstanou čistší.',
    'sat_type2': 'Type 2: ubere výšky za saturací – méně ostrý zvuk.',
    'makeup_gain': 'Make Up Gain: −10 až +20 dB, výstupní úroveň po kompresi.',
    'mix': 'Mix: Dry–Wet, paralelní komprese – míchá suchý a zpracovaný signál.',
    'fade': 'Fade: Off až +12 dB (podrobnosti manuál neuvádí).',
    'preamp_direct': 'Preamp Direct: signál z předzesilovače jde rovnou na výstup mimo EQ, kompresor, Mix a Gain.',
}
HELP = {
    'drawmer.1971': {'source': 'Drawmer 1971 Operator\'s Manual (© 2024), s. 8–10 a Tips (' + URL_71 + ')', 'controls': H71},
    'drawmer.1977': {'source': 'Drawmer 1977 Operator\'s Manual (© 2023), s. 6–9 (' + URL_77 + ')', 'controls': H77},
}
DB_NEW = [
    {'id': 'drawmer.1971', 'manufacturer': 'Drawmer', 'model': '1971', 'kind': 'eq', 'format': '19" 2U',
     'status': 'profil drawmer.1971 hotový – běh 1. 1. 2027 21:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1971 Operator\'s Manual (© 2024), kopie u prodejce ' + URL_71,
     'note': 'dvoukanálový 4pásmový parametrický EQ s Crush v každém pásmu, 54 ovladačů; zdvojení po kanálech odvozené (openQuestions).'},
    {'id': 'drawmer.1977', 'manufacturer': 'Drawmer', 'model': '1977', 'kind': 'preamp', 'format': '19" 2U',
     'status': 'profil drawmer.1977 hotový – běh 1. 1. 2027 21:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1977 Operator\'s Manual (© 2023), kopie u distributora ' + URL_77,
     'note': 'jednokanálový channel strip (předzesilovač, 3pásmový EQ, FET kompresor, saturace), 32 ovladačů.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1971(), d1977()]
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
