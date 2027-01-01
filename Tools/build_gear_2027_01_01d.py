# Vlastni kresba panelu + profil (beh 1. 1. 2027, 06:16 UTC = 07:16 Praha): dbx 266xs
# (dvoukanalovy kompresor/gate, 19" 1U).
# Hodnoty VYHRADNE podle User Manual dbx 266xs „Dual Compressor/Gate“ (tiskove cislo 18-0806-C), s. 5-8 a 10,
# kopie www.adorama.com/col/productManuals/DBX266XS.pdf.
# Rozmisteni na panelu manual neuvadi -> kresba orientacni, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

URL_M = 'www.adorama.com/col/productManuals/DBX266XS.pdf'
SRC = ('dbx 266xs – User Manual „Dual Compressor/Gate“ (Harman, tiskové číslo 18-0806-C), kap. 2.2 Front Panel s. 5–8, Specifications s. 10, kopie ' +
       URL_M + ' (čteno 1. 1. 2027)')


def dbx266():
    W, H = 2400, 221
    col, ink = (22, 22, 24), (230, 230, 230)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (170, 40), 'dbx 266xs', font(22), ink)
    c = []

    def kn(cid, name, grp, x, note, mn='', mx=''):
        y, r = 120, 24
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 22), name.upper(), font(12), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, verified=False), group=grp))

    def bt(cid, name, grp, x, note, colour='#ff3b2a'):
        push(d, x, 120, '', ink, w=34, h=26); text_c(d, (x, 160), name.upper(), font(11), ink)
        b = button(cid, name, x, 120, note, colour=colour, group=grp, w=34, h=26); b['verified'] = False
        c.append(b)

    for ch, x0 in ((1, 260), (2, 1290)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 + 20, 190), 'CH %d' % ch, font(14), ink)
        kn(p + 'gate_threshold', 'Gate Threshold', g, x0 + 60, 'Expander/Gate THRESHOLD: úplně vlevo OFF (gate propouští vše), vpravo tlumí signál pod +15 dBu (s. 7; specifikace s. 10: −60 až +10 dBu).', mn='Off', mx='+15 dBu')
        kn(p + 'gate_ratio', 'Gate Ratio', g, x0 + 150, 'Expander/Gate RATIO: od mírné expanze po tvrdé gatování, vpravo MAX (s. 7–8; specifikace s. 10: 1:1 až 4:1).', mn='1:1', mx='Max')
        kn(p + 'comp_threshold', 'Threshold', g, x0 + 260, 'Compressor THRESHOLD: −40 až +20 dB (s. 6; specifikace s. 10 −40 až +20 dBu). LED BELOW/OVEREASY/ABOVE se neukládají.', mn='-40 dB', mx='+20 dB')
        bt(p + 'overeasy', 'OverEasy', g, x0 + 350, 'OVEREASY: stisknuto = měkké koleno OverEasy, vysunuto = tvrdé koleno (s. 6).', colour='#ffb000')
        kn(p + 'ratio', 'Ratio', g, x0 + 440, 'Compressor RATIO: 1:1 (bez komprese) až ∞:1 (s. 6, 10).', mn='1:1', mx='∞:1')
        kn(p + 'attack', 'Attack', g, x0 + 530, 'ATTACK: FAST až SLOW, hodnoty v ms neuvedeny (s. 7).', mn='Fast', mx='Slow')
        kn(p + 'release', 'Release', g, x0 + 620, 'RELEASE: FAST až SLOW, hodnoty v ms neuvedeny (s. 7).', mn='Fast', mx='Slow')
        bt(p + 'auto', 'Auto', g, x0 + 705, 'AUTO: vyřadí knoby Attack/Release a zapne programově závislé časy AutoDynamic (s. 7).', colour='#ffb000')
        kn(p + 'output_gain', 'Output Gain', g, x0 + 790, 'OUTPUT GAIN: −20 až +20 dB (s. 5).', mn='-20 dB', mx='+20 dB')
        bt(p + 'bypass', 'Bypass', g, x0 + 875, 'BYPASS: vyřadí kompresi, gate i zisk, signál jde beze změny; ve stereu ovládá obě strany Bypass kanálu 1 (s. 5).')
        d.rectangle((x0 + 920, 95, x0 + 990, 145), fill=(10, 10, 10), outline=ink, width=1); text_c(d, (x0 + 955, 160), 'GR', font(11), ink)
    bt('stereo_couple', 'Stereo Couple', 'Stereo', 2270, 'STEREO COUPLE: stisknuto = stereo, kanál 1 řídí oba kanály (ovladače kanálu 2 nefungují kromě měřidla GR); svítí červeně (s. 5).')
    save(img, 'dbx266xs.jpg')
    return dict(id='dbx.266xs', name='dbx 266xs', manufacturer='dbx (Harman)', formFactor='19" 1U', kind='compressor', category='mixing',
                w=W, h=H, image='dbx266xs.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle User Manual dbx 266xs, rozmístění orientační – z fotky se nečte. Měřidla GAIN REDUCTION a LED prahů se neukládají.',
                sources=[SRC],
                openQuestions=['Rozmístění na panelu manuál neuvádí (pořadí v kresbě = pořadí popisu v manuálu, zrcadleně neověřeno). Pošli fotku zepředu.',
                               'Stereo Couple: manuál neříká, zda je na panelu jednou, nebo u každého kanálu (uloženo jednou).',
                               'Gate Threshold: text s. 7 vpravo „+15 dBu“ × specifikace s. 10 „−60 až +10 dBu“. Gate Ratio: text „MAX“ × specifikace „1:1 až 4:1“.',
                               'Attack a Release: jen FAST–SLOW, milisekundy v manuálu nejsou.'],
                controls=c)


HELP_C = {'stereo_couple': 'STEREO COUPLE: zapnuto (svítí červeně) = stereo, kanál 1 řídí oba kanály a ovladače kanálu 2 jsou vyřazené (kromě měřidla stažení). Vypnuto = dva nezávislé mono kompresory/gaty. Na stereo bus nebo stereo stopy.'}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'gate_threshold': 'Gate Threshold' + k + ': práh expanderu/gatu. Úplně vlevo OFF = gate propouští vše (prakticky vyřazen); doprava tlumí signál pod prahem až do +15 dBu (specifikace: −60 až +10 dBu). Červená LED = pod prahem, zelená = nad.',
        p + 'gate_ratio': 'Gate Ratio' + k + ': jak silně se tlumí signál pod prahem – od jemné expanze po tvrdé gatování (MAX; specifikace 1:1 až 4:1).',
        p + 'comp_threshold': 'Threshold' + k + ': práh kompresoru −40 až +20 dB. Zelená LED = pod prahem, červená = nad, žlutá = v oblasti OverEasy (jen se zapnutým OverEasy).',
        p + 'overeasy': 'OverEasy' + k + ': zapnuto = měkké koleno dbx OverEasy (komprese nastupuje postupně), vypnuto = tvrdé koleno.',
        p + 'ratio': 'Ratio' + k + ': poměr komprese od 1:1 (bez komprese) po ∞:1 (limiter). Doprava víc komprese.',
        p + 'attack': 'Attack' + k + ': náběh komprese od FAST po SLOW (hodnoty v ms manuál neuvádí). Manuál: 12 hodin ≈ klasický zvuk dbx. Nepůsobí, když je zapnuté Auto.',
        p + 'release': 'Release' + k + ': uvolnění od FAST po SLOW (bez hodnot v ms). Manuál: pro basu kolem 14 hodin a pomaleji. Nepůsobí, když je zapnuté Auto.',
        p + 'auto': 'Auto' + k + ': AutoDynamic – vyřadí knoby Attack a Release a časy se řídí podle vstupního signálu.',
        p + 'output_gain': 'Output Gain' + k + ': výstupní zisk −20 až +20 dB. Tip z manuálu: přidej tolik, kolik je průměrné stažení (např. 10 dB stažení → +10 dB).',
        p + 'bypass': 'Bypass' + k + ': vyřadí kompresi, gate i Output Gain, signál jde beze změny (svítí červeně). Ve stereu ovládá obě strany Bypass kanálu 1.',
    })
HELP = {'dbx.266xs': {'source': 'dbx 266xs User Manual (18-0806-C), s. 5–8, 10 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'dbx.266xs', 'manufacturer': 'dbx', 'model': '266xs', 'kind': 'compressor', 'format': '19" 1U',
          'status': 'profil dbx.266xs hotový – běh 1. 1. 2027 07:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'User Manual dbx 266xs (18-0806-C), kopie ' + URL_M,
          'note': '2 kanály × 10 ovladačů + Stereo Couple; Attack/Release bez ms, rozpory gate threshold/ratio (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [dbx266()]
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
