# Vlastni kresba panelu + profil (beh 1. 1. 2027, 22:16 UTC = 23:16 Praha): Drawmer 1961.
# Hodnoty VYHRADNE podle "Drawmer 1961 Vacuum Tube Equaliser Operators Manual" (c) 1995 Drawmer Electronics Ltd.,
# popis ovladacu s. 5-7 ("From left to right"), tipy s. 7-9, kopie u prodejce r2.gear4music.com/media/18/182858/download_182858.pdf
# 19" 2U, 2 identicke kanaly (manual: "Both channels of the 1961 are identical"), ovladace popsane jednou.
# Presne rozmisteni manual v textu neuvadi -> layoutVerified=False, verified=False, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01n.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_new_panels import font, text_c, save, OUT
from build_gear_2027_01_01l import Panel2U

URL_61 = 'r2.gear4music.com/media/18/182858/download_182858.pdf'
SRC_61 = ('Drawmer 1961 – „Vacuum Tube Equaliser Operators Manual“ (© 1995 Drawmer Electronics Ltd.), popis ovladačů s. 5–7, tipy s. 7–9, oficiální manuál, kopie u prodejce ' +
          URL_61 + ' (čteno 1. 1. 2027)')
OFFON = ['Off', 'On']
BANDS = (
    ('bass', 'Bass', ['20 Hz', '32 Hz', '50 Hz', '80 Hz', '125 Hz', '200 Hz']),
    ('lowmid', 'Low-Mid', ['100 Hz', '160 Hz', '250 Hz', '400 Hz', '650 Hz', '1 kHz']),
    ('highmid', 'High-Mid', ['500 Hz', '800 Hz', '1.2 kHz', '2 kHz', '3.2 kHz', '5 kHz']),
    ('treble', 'Treble', ['2.5 kHz', '4 kHz', '6 kHz', '10 kHz', '15 kHz', '25 kHz']),
)


def d1961():
    p = Panel2U('DRAWMER 1961')
    for ch, y in ((1, p.ROWS[0]), (2, p.ROWS[1])):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (300, y + 60), 'CH %d' % ch, font(12), p.ink)
        p.kn(k + 'input', 'Input', g, 360, y, 'INPUT: vstupní zisk −20 dB až +20 dB; 5-LED měřidlo −10 až +10 dB (s. 5).', '-20 dB', '+20 dB', '0')
        p.kn(k + 'hpf_freq', 'High-Pass', g, 460, y, 'HIGH-PASS: plynule 15 Hz – 500 Hz, 12 dB/okt. (s. 5).', '15 Hz', '500 Hz')
        p.sw(k + 'hpf_in', 'In', g, 530, y, OFFON, 'HIGH-PASS IN: tlačítko, zamáčknuté = filtr v cestě, svítí červená LED (s. 5).')
        x = 640
        for b, nm, freqs in BANDS:
            p.st(k + b + '_freq', nm + ' Hz', g, x, y, freqs, '%s Hz: přepínač 6 poloh %s (s. 6).' % (nm.upper(), ', '.join(freqs)))
            p.kn(k + b + '_oct', 'Octave', g, x + 90, y, 'OCTAVE (%s): šířka pásma plynule 0,3 – 3 oktávy; úplně vlevo nejužší (s. 6).' % nm, '0.3 oct', '3 oct')
            p.kn(k + b + '_gain', 'Cut/Boost', g, x + 185, y, 'CUT/BOOST (%s): ±18 dB (s. 6).' % nm, '-18 dB', '+18 dB', '0')
            p.sw(k + b + '_in', 'In', g, x + 250, y, OFFON, '%s IN: tlačítko, zamáčknuté = sekce v cestě, svítí červená LED (s. 6).' % nm.upper())
            x += 340
        p.kn(k + 'lpf_freq', 'Low-Pass', g, 2030, y, 'LOW-PASS: plynule 2,5 kHz – 56 kHz, 12 dB/okt. (s. 6).', '2.5 kHz', '56 kHz')
        p.sw(k + 'lpf_in', 'In', g, 2100, y, OFFON, 'LOW-PASS IN: tlačítko, zamáčknuté = filtr v cestě, svítí červená LED (s. 6).')
        p.sw(k + 'eq_out', 'EQ Out', g, 2210, y, OFFON, 'EQ OUT: hlavní bypass; zamáčknuté = všechny sekce EQ včetně filtrů mimo cestu, svítí LED Out; elektronkový výstupní stupeň zůstává (s. 6).')
    save(p.img, 'drawmer_1961.jpg')
    return dict(id='drawmer.1961', name='Drawmer 1961 Vacuum Tube Equaliser', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='eq', category='mixing',
                w=p.W, h=p.H, image='drawmer_1961.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operators Manual Drawmer 1961 (1995), pořadí zleva doprava podle manuálu, přesné rozmístění orientační – z fotky se nečte. LED měřidla, O/L, Soft a Power se neukládají.',
                sources=[SRC_61],
                openQuestions=['Přesné rozmístění manuál v textu neuvádí (jen pořadí zleva doprava). Pošli fotku zepředu.',
                               'Ovladače jsou popsané jednou pro oba identické kanály – ověř, zda je EQ Out a Input na každém kanálu zvlášť (uloženo na kanál).',
                               'Typ ovladače Input (plynulý × s aretací) manuál neuvádí (uloženo jako plynulý, střed 0 dB).',
                               'Směr stupnic neuveden (uloženo vlevo = min).'],
                controls=p.c)


H61 = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H61.update({
        k + 'input': 'Input' + s + ': −20 až +20 dB. Tip z manuálu: přidávej, dokud se nerozsvítí žlutá LED Soft – tím řídíš míru elektronkového zabarvení. Červená O/L = už slyšitelné zkreslení.',
        k + 'hpf_freq': 'High-Pass' + s + ': dolní propust 15–500 Hz, 12 dB/okt. Pomůže i proti brumu.',
        k + 'hpf_in': 'High-Pass In' + s + ': zařadí filtr High-Pass (svítí LED).',
        k + 'lpf_freq': 'Low-Pass' + s + ': horní propust 2,5–56 kHz, 12 dB/okt. Tip: po velkém zdvihu výšek ořízni nevyužitý vršek, ubere šum pásky.',
        k + 'lpf_in': 'Low-Pass In' + s + ': zařadí filtr Low-Pass (svítí LED).',
        k + 'eq_out': 'EQ Out' + s + ': hlavní bypass celého EQ i filtrů. Tip z manuálu: s EQ Out a vypnutými sekcemi dostaneš jen zabarvení elektronkového výstupu.',
    })
    for b, nm, freqs in BANDS:
        H61.update({
            k + b + '_freq': nm + ' Hz' + s + ': 6 poloh – ' + ', '.join(freqs) + '. Tip: zapni jednu sekci, dej Cut/Boost na maximum a přepínej Hz, až najdeš problémové místo.',
            k + b + '_oct': nm + ' Octave' + s + ': šířka 0,3–3 oktávy. Úplně vlevo nejužší (na vyříznutí, třeba brum 50/100 Hz); úzká šířka při zdvihu může znít „nosově“.',
            k + b + '_gain': nm + ' Cut/Boost' + s + ': ±18 dB.',
            k + b + '_in': nm + ' In' + s + ': zařadí tuto sekci (svítí LED).',
        })
HELP = {
    'drawmer.1961': {'source': 'Drawmer 1961 Operators Manual (© 1995), s. 5–9 (' + URL_61 + ')', 'controls': H61},
}
DB_NEW = [
    {'id': 'drawmer.1961', 'manufacturer': 'Drawmer', 'model': '1961', 'kind': 'eq', 'format': '19" 2U',
     'status': 'profil drawmer.1961 hotový – běh 1. 1. 2027 23:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'Drawmer 1961 Operators Manual (© 1995), kopie u prodejce ' + URL_61,
     'note': 'dvoukanálový elektronkový 4pásmový EQ (stupňované kmitočty), 44 ovladačů.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1961()]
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
