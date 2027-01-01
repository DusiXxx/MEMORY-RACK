# Vlastni kresba panelu + profil (beh 1. 1. 2027, 12:16 UTC = 13:16 Praha): Drawmer 1973
# (trojpasmovy stereo FET kompresor, 19" 2U).
# Hodnoty VYHRADNE podle Drawmer 1973 Operator's Manual (c) 2014 Drawmer Electronics Ltd.
# (blokove schema "1973 ver 01 D 23/05/23"), Control Description s. 7-9, Quick Setup s. 10,
# Technical Specification s. 11, www.drawmer.com/uploads/manuals/1973_operator_manual.pdf
# Manual rika jen: pasma Low/Mid/High vlevo, knoby X-Over mezi nimi, vpravo merice a vystup,
# Bypass vpravo dole. Presne poradi a popisky poloh Attack/Release (jen v obrazku) neovereny
# -> layoutVerified=False, ovladace neovereno, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01h.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, vu
from build_pro_panels import knob, rotary, knob_ticks

URL_M = 'www.drawmer.com/uploads/manuals/1973_operator_manual.pdf'
SRC = ('Drawmer 1973 – „Three-Band Stereo FET Compressor Operator\'s Manual“ (© 2014 Drawmer Electronics Ltd., schéma „1973 ver 01 D 23/05/23“), Control Description s. 7–9, Quick Setup s. 10, Technical Specification s. 11, oficiální PDF ' +
       URL_M + ' (čteno 1. 1. 2027)')

ATT = ['1', '2', '3', '4', '5', '6']
REL = ['1', '2', '3', 'F', 'M', 'S']


def toggle(cid, name, grp, x, y, opts, note):
    n = len(opts)
    pts = [[x, y - 26 + i * (52 // (n - 1))] for i in range(n)]
    return dict(id=cid, name=name, group=grp, type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=pts, colour='#d8d8d8'))


def d1973():
    W, H = 2400, 442
    col, ink = (28, 30, 34), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (170, 40), 'DRAWMER 1973', font(22), ink)
    c = []

    def kn(cid, name, grp, x, y, note, mn, mx, ce=''):
        r = 26
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 24), name.upper(), font(12), ink)
        text_c(d, (x - 30, y + r + 16), mn, font(10), ink); text_c(d, (x + 30, y + r + 16), mx, font(10), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False), group=grp))

    def st(cid, name, grp, x, y, opts, note):
        r = 22
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 24), name.upper(), font(12), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=False), group=grp))

    def sw(cid, name, grp, x, y, opts, note):
        d.rectangle((x - 8, y - 30, x + 8, y + 30), outline=ink, width=1); text_c(d, (x, y - 48), name.upper(), font(10), ink)
        for i, o in enumerate(opts):
            text_c(d, (x + 36, y - 26 + i * (52 // (len(opts) - 1))), o.upper(), font(9), ink)
        c.append(toggle(cid, name, grp, x, y, opts, note))

    bands = (('low', 'Low Band', 230), ('mid', 'Mid Band', 760), ('high', 'High Band', 1290))
    for key, g, x0 in bands:
        p = key + '_'
        text_c(d, (x0 + 160, 75), g.upper(), font(14), ink)
        kn(p + 'threshold', 'Threshold', g, x0, 170, 'THRESHOLD (%s): „infinity“ až −32 dB, úroveň, pod kterou začíná komprese; poměr (Ratio) přístroj nemá (s. 8).' % g, '∞', '-32 dB')
        st(p + 'attack', 'Attack', g, x0 + 110, 170, ATT, 'ATTACK (%s): přepínač se 6 polohami, časy jen nominální a uvedené v obrázku manuálu (s. 8). Popisky poloh 1–6 neověřené.' % g)
        st(p + 'release', 'Release', g, x0 + 220, 170, REL, 'RELEASE (%s): první tři polohy pevné (stále delší), F/M/S = programově závislé časy (s. 8). Počet a popisky poloh odvozené.' % g)
        kn(p + 'gain', 'Gain', g, x0 + 330, 170, 'GAIN (%s): −10 až +20 dB, úroveň pásma (s. 8).' % g, '-10 dB', '+20 dB')
        sw(p + 'status', 'Status', g, x0 + 110, 330, ['Mute', 'On', 'Bypass'], 'STATUS (%s): Mute / On / Bypass – ztlumení, normální provoz nebo obejití pásma (s. 9).' % g)
        d.rectangle((x0 + 190, 300, x0 + 380, 360), outline=ink, width=1); text_c(d, (x0 + 285, 290), 'GAIN REDUCTION', font(9), ink)
    sw('low_big', 'Big', 'Low Band', 230, 330, ['Off', 'On'], 'BIG (jen Low Band): Off / On, sníží citlivost postranního řetězce na nízké kmitočty (s. 9).')
    sw('high_air', 'Air', 'High Band', 1290, 330, ['Off', 'On'], 'AIR (jen High Band): Off / On, znovu přidá vysoké kmitočty (s. 9).')
    kn('xover_low', 'Low X-Over', 'X-Over', 645, 250, 'LOW X-OVER FREQUENCY: 50 Hz až 1,3 kHz, dělicí bod mezi pásmy Low a Mid, strmost 6 dB/okt (s. 4, 7).', '50 Hz', '1.3 kHz')
    kn('xover_high', 'High X-Over', 'X-Over', 1175, 250, 'HIGH X-OVER FREQUENCY: 1 kHz až 14 kHz, dělicí bod mezi pásmy Mid a High (s. 7).', '1 kHz', '14 kHz')
    vu(d, 1720, 70, 1890, 190, (235, 215, 160), (20, 20, 20), 'VU'); vu(d, 1930, 70, 2100, 190, (235, 215, 160), (20, 20, 20), 'VU')
    sw('meter_pad', 'Pad', 'Meters', 2170, 130, ['VU', '+10 dB'], 'PAD: VU / +10 dB – měřidla ukazují normální výstupní úroveň, nebo o 10 dB posunutou (s. 9).')
    sw('meter_peak', 'Peak VU', 'Meters', 2265, 130, ['Peak VU', 'VU'], 'PEAK VU / VU: Peak VU dává přesnější údaj u rychlých dynamických signálů (s. 9).')
    kn('mix', 'Mix', 'Output', 1830, 330, 'MIX: plynule WET – DRY (paralelní komprese), číselná stupnice neuvedena; Quick Setup: „Mix at 0 (Wet)“ (s. 9–10).', 'Wet', 'Dry')
    kn('output_gain', 'Output Gain', 'Output', 1990, 330, 'OUTPUT GAIN: −12 až +12 dB, úroveň sečteného stereo výstupu (s. 9).', '-12 dB', '+12 dB', '0')
    sw('bypass', 'Bypass', 'Output', 2220, 340, ['Off', 'On'], 'BYPASS: Off / On, tvrdý (hard-wire) bypass celého přístroje – vstup přímo na výstup; vpravo dole (s. 9–10).')
    save(img, 'drawmer_1973.jpg')
    return dict(id='drawmer.1973', name='Drawmer 1973', manufacturer='Drawmer Electronics', formFactor='19" 2U', kind='compressor', category='mixing',
                w=W, h=H, image='drawmer_1973.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1973 (2014); manuál uvádí jen hrubé rozložení (pásma vlevo, X-Over mezi nimi, měřidla a výstup vpravo, Bypass vpravo dole), přesné pořadí orientační – z fotky se nečte. Měřidla GR a VU a vypínač Power se neukládají.',
                sources=[SRC],
                openQuestions=['Attack: 6 poloh, ale popisky a časy jsou jen v obrázku manuálu (text je nemá); uloženo jako 1–6. Ověř na fotce.',
                               'Release: manuál píše „první tři polohy pevné“ a polohy F, M, S; celkem 6 poloh a popisky 1/2/3 jsou odvozené.',
                               'Přesné pořadí ovladačů v pásmu a poloha Big/Air/Status na panelu neověřená (obrázek panelu bez textu). Pošli fotku zepředu.',
                               'Typ přepínačů Status, Big, Air, Pad, Peak VU a Bypass (páčka / tlačítko) manuál neuvádí.'],
                controls=c)


HELP_C = {
    'xover_low': 'Low X-Over: dělicí kmitočet mezi basovým a středovým pásmem, 50 Hz až 1,3 kHz (strmost 6 dB/okt). Tip z manuálu: začni zcela vlevo, pak přitahuj a pásma poslouchej přes Mute/Bypass.',
    'xover_high': 'High X-Over: dělicí kmitočet mezi středovým a výškovým pásmem, 1 kHz až 14 kHz. Tip z manuálu: začni zcela vpravo a pak přitahuj.',
    'low_big': 'Big (jen basové pásmo): sníží citlivost postranního řetězce na nízké kmitočty – kompresor basů tolik „nepumpuje“ a spodek zní plnější.',
    'high_air': 'Air (jen výškové pásmo): znovu přidá vysoké kmitočty, které komprese výšek ubrala – jas a „vzduch“.',
    'meter_pad': 'Pad: přepne VU měřidla na normální výstupní úroveň (VU), nebo posunutou o 10 dB (+10 dB) pro hlasité signály. Při Bypass ukazují vstup.',
    'meter_peak': 'Peak VU / VU: Peak VU ukazuje přesněji rychlé dynamické signály (bicí), VU je klasická průměrná balistika.',
    'mix': 'Mix: poměr zpracovaného (Wet) a čistého (Dry) signálu – paralelní komprese přímo v přístroji. Manuál při nastavení začíná na Wet.',
    'output_gain': 'Output Gain: výstupní úroveň sečteného sterea, −12 až +12 dB. Manuál: nakonec nastav Output Gain a Mix tak, aby VU ukazovala 0 dB (víc v režimu +10 dB).',
    'bypass': 'Bypass: tvrdé (hard-wire) obejití celého přístroje – vstup jde rovnou na výstup. Tip z manuálu: s Bypass zapnutým nastav vstupní úroveň na 0 VU, pak přepínáním porovnávej.',
}
for key, nm in (('low', 'basové pásmo'), ('mid', 'středové pásmo'), ('high', 'výškové pásmo')):
    p = key + '_'; k = ' (' + nm + ')'
    HELP_C.update({
        p + 'threshold': 'Threshold' + k + ': práh komprese od „nekonečna“ (zcela vlevo = bez komprese) po −32 dB. Přístroj nemá Ratio – hloubku určuje práh. Manuál: rozumná redukce je do −10 dB.',
        p + 'attack': 'Attack' + k + ': 6 poloh nástupu komprese (časy jen nominální). Manuál doporučuje začít ve střední poloze (2 nebo 3).',
        p + 'release': 'Release' + k + ': první tři polohy pevné (stále delší doba uvolnění), F/M/S = rychlá/střední/pomalá programově závislá doba. Manuál doporučuje začít na F.',
        p + 'gain': 'Gain' + k + ': úroveň pásma −10 až +20 dB – vyrovná ztlumení kompresí nebo slouží jako jednoduchý ekvalizér. Začni na 0 dB.',
        p + 'status': 'Status' + k + ': Mute = pásmo ztlumit (poslech ostatních), On = normální provoz, Bypass = pásmo bez komprese. Hodí se při hledání dělicích kmitočtů.',
    })
HELP = {'drawmer.1973': {'source': 'Drawmer 1973 Operator\'s Manual (© 2014), s. 4, 7–10 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'drawmer.1973', 'manufacturer': 'Drawmer', 'model': '1973', 'kind': 'compressor', 'format': '19" 2U',
          'status': 'profil drawmer.1973 hotový – běh 1. 1. 2027 13:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Drawmer 1973 Operator\'s Manual (© 2014), oficiální PDF ' + URL_M,
          'note': '3 pásma × 5 ovladačů + Big, Air, 2 × X-Over, Pad, Peak VU, Mix, Output Gain, Bypass = 24; polohy Attack/Release odvozené (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1973()]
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
        db['devices'] = [x for x in db['devices'] if x['id'] != DB_NEW['id']] + [DB_NEW]
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
