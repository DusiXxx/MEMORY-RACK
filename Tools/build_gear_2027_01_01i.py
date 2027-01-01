# Vlastni kresba panelu + profil (beh 1. 1. 2027, 12:16 UTC = 13:16 Praha): Drawmer 1968 MkII
# (dvoukanalovy elektronkovy kompresor, 19" 1U).
# Hodnoty VYHRADNE podle Drawmer 1968 MkII Operator's Manual (c) 2011 Drawmer Electronics Ltd.
# (blokove schema "1968mkII ver 02 A 03/05/11"), uvod s. 4, Control Description s. 7-8, Quick Setup,
# www.drawmer.com/uploads/manuals/1968mkii_operators_manual.pdf
# Manual nepopisuje rozmisteni; zdvojeni meter/mode po kanalech odvozene
# -> layoutVerified=False, ovladace neovereno, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01i.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, vu
from build_pro_panels import knob, rotary, knob_ticks

URL_M = 'www.drawmer.com/uploads/manuals/1968mkii_operators_manual.pdf'
SRC = ('Drawmer 1968 MkII – „Dual Channel Vacuum Tube Compressor Operator\'s Manual“ (© 2011 Drawmer Electronics Ltd., schéma „1968mkII ver 02 A 03/05/11“), úvod s. 4, Control Description s. 7–8, Quick Setup, Technical Specification, oficiální PDF ' +
       URL_M + ' (čteno 1. 1. 2027)')
ATT = ['2 ms', '8 ms', '15 ms', '25 ms', '30 ms', '50 ms']
REL = ['100 ms', '500 ms', '1 s', '200 ms-2 s', '500 ms-5 s', '1-10 s']


def toggle(cid, name, grp, x, y, opts, note):
    n = len(opts)
    pts = [[x, y - 26 + i * (52 // (n - 1))] for i in range(n)]
    return dict(id=cid, name=name, group=grp, type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=pts, colour='#d8d8d8'))


def d1968():
    W, H = 2400, 221
    col, ink = (30, 30, 34), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (150, 40), 'DRAWMER 1968', font(20), ink)
    c = []

    def kn(cid, name, grp, x, note, mn, mx, ce=''):
        y, r = 125, 20
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        text_c(d, (x - 24, y + r + 16), mn, font(9), ink); text_c(d, (x + 24, y + r + 16), mx, font(9), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False), group=grp))

    def st(cid, name, grp, x, opts, note):
        y, r = 125, 18
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 24), name.upper(), font(11), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120, verified=False), group=grp))

    def sw(cid, name, grp, x, opts, note):
        d.rectangle((x - 8, 95, x + 8, 155), outline=ink, width=1); text_c(d, (x, 72), name.upper(), font(9), ink)
        for i, o in enumerate(opts):
            text_c(d, (x + 36, 99 + i * (52 // (len(opts) - 1))), o.upper(), font(8), ink)
        c.append(toggle(cid, name, grp, x, 125, opts, note))

    for ch, x0 in ((1, 300), (2, 1320)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 - 30, 200), 'CH %d' % ch, font(13), ink)
        kn(p + 'threshold', 'Threshold', g, x0, 'THRESHOLD: −30 dB až „infinity“, úroveň, nad kterou začíná redukce zisku (s. 7). Směr stupnice neuveden.', '∞', '-30 dB')
        sw(p + 'big', 'Big', g, x0 + 90, ['Off', 'Big', 'Bigger'], 'BIG / BIGGER: sníží citlivost postranního řetězce na basy, Bigger víc (s. 4, 7). Počet a popisky poloh neuvedeny.')
        st(p + 'attack', 'Attack', g, x0 + 200, ATT, 'ATTACK: 6 poloh 2 / 8 / 15 / 25 / 30 / 50 ms (úvod uvádí 9 ms u polohy 2); skutečný čas mění i Release (s. 7).')
        st(p + 'release', 'Release', g, x0 + 290, REL, 'RELEASE: 1–3 pevné 100 ms / 500 ms / 1 s, 4–5 semi-auto 200 ms–2 s a 500 ms–5 s, 6 automatic 1–10 s (s. 7).')
        kn(p + 'output', 'Output', g, x0 + 380, 'OUTPUT (Gain): zesílení nebo zeslabení až o 20 dB (s. 8).', '-20 dB', '+20 dB', '0')
        vu(d, x0 + 470, 70, x0 + 630, 165, (235, 205, 80), (20, 20, 20), 'VU %d' % ch)
        sw(p + 'meter', 'Meter', g, x0 + 700, ['VU +10 dB', 'VU', 'GR'], 'METER: VU +10 dB / VU / GR – výstupní úroveň, posunutá o 10 dB, nebo redukce zisku (s. 8).')
        sw(p + 'mode', 'Mode', g, x0 + 800, ['Side Chain', 'Norm', 'Bypass'], 'SIDE CHAIN / NORM / BYPASS: poslech postranního řetězce, normální provoz, nebo vyřazení kompresoru i elektronek (s. 8).')
    sw('stereo_link', 'Stereo Link', 'Stereo', 2250, ['Off', 'On'], 'STEREO LINK: kanál 1 se stane masterem, kompresní stupeň kanálu 2 se vypne (s. 8). Typ ovladače neuveden.')
    save(img, 'drawmer_1968.jpg')
    return dict(id='drawmer.1968', name='Drawmer 1968 MkII', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='compressor', category='mixing',
                w=W, h=H, image='drawmer_1968.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer 1968 MkII (2011), rozmístění a pořadí orientační – z fotky se nečte. VU měřidla se neukládají.',
                sources=[SRC],
                openQuestions=['Rozmístění manuál neuvádí. Pošli fotku zepředu.',
                               'Přepínač Meter a Side Chain/Norm/Bypass manuál popisuje v jednotném čísle; uloženo zvlášť pro každý kanál (dva měřidla, dual mono) – ověř.',
                               'Big/Bigger: počet a popisky poloh neuvedeny, uloženo Off / Big / Bigger.',
                               'Threshold: manuál uvádí jen „−30 dB to infinity“, směr stupnice neuveden; Attack poloha 2 = 8 ms (tabulka) × 9 ms (úvod).',
                               'Typ ovladače Stereo Link (páčka / tlačítko) neuveden.'],
                controls=c)


HELP_C = {'stereo_link': 'Stereo Link: kanál 1 se stane masterem pro oba kanály (ovladače kanálu 2 se neuplatní, jeho kompresní stupeň se vypne). Pro stereo bus nebo mix.'}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'threshold': 'Threshold' + k + ': práh −30 dB až „nekonečno“ (bez komprese), nad kterým začíná redukce zisku. Manuál: nastav ho tak, aby měřidlo v režimu GR ukazovalo požadovanou redukci.',
        p + 'big': 'Big / Bigger' + k + ': postranní řetězec méně reaguje na basy (Bigger ještě víc). Na mixu dovolí víc komprese s menším „pumpováním“ od kopáku a basy.',
        p + 'attack': 'Attack' + k + ': 6 poloh 2, 8, 15, 25, 30 a 50 ms; skutečný čas ovlivňuje i Release. Manuál doporučuje začít na 3 (15 ms, střed).',
        p + 'release': 'Release' + k + ': 1–3 pevně 100 ms, 500 ms, 1 s; 4 a 5 poloautomatika 200 ms–2 s a 500 ms–5 s; 6 automatika 1–10 s podle signálu. Manuál doporučuje začít na 6.',
        p + 'output': 'Output' + k + ': výstupní zisk ±20 dB – vrátí úroveň ztracenou kompresí.',
        p + 'meter': 'Meter' + k + ': VU = výstupní úroveň, VU +10 dB = 0 na stupnici znamená +10 dB, GR = redukce zisku. Při nastavování manuál doporučuje GR.',
        p + 'mode': 'Side Chain / Norm / Bypass' + k + ': Side Chain = na výstupu slyšíš signál postranního řetězce (např. de-esser s EQ zasunutým do side chain), Norm = normální provoz, Bypass = kompresor i elektronky mimo cestu.',
    })
HELP = {'drawmer.1968': {'source': 'Drawmer 1968 MkII Operator\'s Manual (© 2011), s. 4, 7–8 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'drawmer.1968', 'manufacturer': 'Drawmer', 'model': '1968 MkII', 'kind': 'compressor', 'format': '19" 1U',
          'status': 'profil drawmer.1968 hotový – běh 1. 1. 2027 13:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Drawmer 1968 MkII Operator\'s Manual (© 2011), oficiální PDF ' + URL_M,
          'note': '2 kanály × 7 ovladačů + Stereo Link = 15; zdvojení Meter/Mode a popisky Big odvozené (openQuestions).'}


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [d1968()]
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
