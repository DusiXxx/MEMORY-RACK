# Vlastni kresba panelu + profil (beh 1. 1. 2027, 10:16 UTC = 11:16 Praha): Drawmer DS201
# (dvoukanalovy noise gate, 19" 1U).
# Hodnoty VYHRADNE podle Drawmer DS201 Dual Noise Gate Operator's Manual (c) 2008 Drawmer Electronics Ltd.,
# Control Descriptions s. 6-7, Installation s. 3, Technical Specification s. 13,
# kopie vintageking.com/cdn/shop/files/drawmer-ds201-manual.pdf
# Manual nepopisuje rozmisteni ani zdvojeni ovladacu po kanalech (obrazek panelu bez textu)
# -> layoutVerified=False, ovladace neovereno, fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

URL_M = 'vintageking.com/cdn/shop/files/drawmer-ds201-manual.pdf'
SRC = ('Drawmer DS201 – „Dual Noise Gate Operator\'s Manual“ (© 2008 Drawmer Electronics Ltd.), Control Descriptions s. 6–7, Installation s. 3, Technical Specification s. 13, kopie ' +
       URL_M + ' (čteno 1. 1. 2027)')


def toggle(cid, name, grp, x, y, opts, note):
    n = len(opts)
    pts = [[x, y - 26 + i * (52 // (n - 1))] for i in range(n)]
    return dict(id=cid, name=name, group=grp, type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=pts, colour='#d8d8d8'))


def ds201():
    W, H = 2400, 221
    col, ink = (40, 40, 44), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (150, 40), 'DRAWMER DS201', font(20), ink)
    c = []

    def kn(cid, name, grp, x, note, mn, mx):
        y, r = 125, 18
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 26), name.upper(), font(11), ink)
        text_c(d, (x - 22, y + r + 18), mn, font(9), ink); text_c(d, (x + 22, y + r + 18), mx, font(9), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, verified=False), group=grp))

    def sw(cid, name, grp, x, opts, note):
        d.rectangle((x - 8, 95, x + 8, 155), outline=ink, width=1); text_c(d, (x, 72), name.upper(), font(9), ink)
        for i, o in enumerate(opts):
            text_c(d, (x + 34, 99 + i * (52 // (len(opts) - 1))), o.upper(), font(8), ink)
        c.append(toggle(cid, name, grp, x, 125, opts, note))

    for ch, x0 in ((1, 260), (2, 1290)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 - 20, 200), 'CH %d' % ch, font(13), ink)
        kn(p + 'lf', 'L.F.', g, x0 + 30, 'L.F. filtr (key): 25 Hz až 4 kHz, silně tlumí pod zvoleným kmitočtem (s. 6).', '25 Hz', '4 kHz')
        kn(p + 'hf', 'H.F.', g, x0 + 110, 'H.F. filtr (key): 250 Hz až 35 kHz, tlumí nad zvoleným kmitočtem (s. 6).', '250 Hz', '35 kHz')
        sw(p + 'key_listen', 'Key Listen', g, x0 + 190, ['Key Listen', 'Gate', 'Bypass'], 'KEY LISTEN / GATE / BYPASS: Key Listen = na výstupu je slyšet filtrovaný key, Gate = normální provoz, Bypass = vstup přímo na výstup (s. 6–7).')
        kn(p + 'threshold', 'Threshold', g, x0 + 300, 'THRESHOLD: −50 dB až „nekonečno“ (manuál píše −50 dBFs – infinate), úroveň otevření gatu (s. 6).', '-50 dB', 'inf')
        kn(p + 'attack', 'Attack', g, x0 + 380, 'ATTACK: 10 µs až 1 s, jak rychle gate otevře (s. 6).', '10 us', '1 s')
        kn(p + 'hold', 'Hold', g, x0 + 460, 'HOLD: 2 ms až 2 s, doba otevření po poklesu pod práh (s. 6).', '2 ms', '2 s')
        kn(p + 'decay', 'Decay', g, x0 + 540, 'DECAY: 2 ms až 4 s, rychlost zavírání po uplynutí Hold (s. 6).', '2 ms', '4 s')
        kn(p + 'range', 'Range', g, x0 + 620, 'RANGE: 0 až 90 dB, útlum při zavřeném gatu; platí pro každý kanál i ve stereu (s. 7).', '0 dB', '90 dB')
        sw(p + 'ext_int', 'Ext / Int', g, x0 + 700, ['Ext', 'Int'], 'EXT/INT: Int = gate řídí vlastní signál, Ext = řídí signál z key vstupu (s. 7).')
        sw(p + 'gate_duck', 'Gate / Duck', g, x0 + 790, ['Gate', 'Duck'], 'GATE/DUCK: normální gating, nebo ducking (s. 7).')
        for i, lc in enumerate(((230, 40, 30), (230, 170, 0), (40, 200, 60))):
            x = x0 + 880; yy = 100 + i * 25; d.ellipse((x - 6, yy - 6, x + 6, yy + 6), fill=lc)
    d.rectangle((2205, 100, 2235, 150), outline=ink, width=1); text_c(d, (2220, 72), 'STEREO LINK', font(9), ink)
    b = button('stereo_link', 'Stereo Link', 2220, 125, 'STEREO LINK: spojí kanály, kanál 1 je master a jeho spouštění řídí obě obálky (s. 7).', colour='#ff3b2a', group='Stereo', w=30, h=50)
    b['verified'] = False; c.append(b)
    save(img, 'drawmer_ds201.jpg')
    return dict(id='drawmer.ds201', name='Drawmer DS201', manufacturer='Drawmer Electronics', formFactor='19" 1U', kind='gate', category='mixing',
                w=W, h=H, image='drawmer_ds201.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle Operator\'s Manual Drawmer DS201 (2008), rozmístění a pořadí orientační – z fotky se nečte. Semafor (Gate Closed / Hold Time / Gate Open) se neukládá.',
                sources=[SRC],
                openQuestions=['Manuál popisuje ovladače jen jednou; že je má každý kanál zvlášť, je odvozeno z názvu „Dual“, ze Stereo Link (kanál 1 master) a z poznámky u Range. Ověř na fotce.',
                               'Rozmístění a pořadí na panelu manuál v textu neuvádí (obrázek panelu bez textu). Pošli fotku zepředu.',
                               'Threshold: manuál píše „−50 dBFs – infinate“; uloženo −50 dB až ∞, stupnice potisku neznámá.',
                               'Typ přepínačů (páčka / tlačítko) a počet a barvy LED semaforu manuál neuvádí; barvy v kresbě jen orientační.'],
                controls=c)


HELP_C = {'stereo_link': 'Stereo Link: spojí oba kanály pro stereo. Kanál 1 je master – jeho spouštěcí signál řídí obálky obou kanálů. Range ale dál platí pro každý kanál zvlášť.'}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'lf': 'L.F.' + k + ': filtr klíčovacího signálu 25 Hz až 4 kHz – silně potlačí basy pod nastaveným kmitočtem, aby gate nespouštěly (např. u virblu přeslech kopáku). S H.F. tvoří pásmo, na které gate reaguje.',
        p + 'hf': 'H.F.' + k + ': filtr klíčovacího signálu 250 Hz až 35 kHz – potlačí výšky nad nastaveným kmitočtem (např. přeslech činelů). Filtry mění jen to, co gate „slyší“, ne výstup (kromě Key Listen).',
        p + 'key_listen': 'Key Listen / Gate / Bypass' + k + ': Key Listen = na výstupu slyšíš signál po filtrech (pro nastavení L.F./H.F.; tak jde přístroj použít i jen jako filtr), Gate = normální provoz, Bypass = vstup jde beze změny na výstup.',
        p + 'threshold': 'Threshold' + k + ': práh, nad kterým se gate otevře, od −50 dB až po „nekonečno“ (gate se neotevře). Nastav těsně nad úroveň šumu nebo přeslechu.',
        p + 'attack': 'Attack' + k + ': jak rychle se gate otevře, 10 µs až 1 s. Nejrychlejší nastavení nezařízne náběh rychlých transientů (bicí); pomalejší dá měkký nástup.',
        p + 'hold': 'Hold' + k + ': jak dlouho gate zůstane otevřený po poklesu signálu pod práh, 2 ms až 2 s.',
        p + 'decay': 'Decay' + k + ': jak rychle se gate po uplynutí Hold zavře, 2 ms až 4 s. Delší decay = přirozený dozvuk nástroje.',
        p + 'range': 'Range' + k + ': o kolik se signál ztlumí, když je gate zavřený, 0 až 90 dB. Menší range nechá trochu prostoru/přeslechu, 90 dB = úplné ticho. Platí pro každý kanál i při Stereo Link.',
        p + 'ext_int': 'Ext / Int' + k + ': Int = gate řídí dynamika vlastního signálu, Ext = gate řídí signál z key vstupu (jack vzadu) – např. basu spouští kopák.',
        p + 'gate_duck': 'Gate / Duck' + k + ': Gate = normální gate, Duck = obráceně – signál se ztlumí, když key překročí práh (např. hudba pod mluveným slovem; manuál zmiňuje i odstranění lupanců).',
    })
HELP = {'drawmer.ds201': {'source': 'Drawmer DS201 Operator\'s Manual (© 2008), s. 3, 6–7, 13 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'drawmer.ds201', 'manufacturer': 'Drawmer', 'model': 'DS201', 'kind': 'gate', 'format': '19" 1U',
          'status': 'profil drawmer.ds201 hotový – běh 1. 1. 2027 11:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Drawmer DS201 Operator\'s Manual (© 2008), kopie ' + URL_M,
          'note': '2 kanály × 10 ovladačů + Stereo Link; zdvojení po kanálech a rozmístění odvozené (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [ds201()]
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
