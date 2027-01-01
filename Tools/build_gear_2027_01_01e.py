# Vlastni kresba panelu + profil (beh 1. 1. 2027, 08:16 UTC = 09:16 Praha): dbx 166xs
# (dvoukanalovy kompresor/limiter/gate, 19" 1U).
# Hodnoty VYHRADNE podle User Manual dbx 166xs (PN 5055035-A), s. 5-9, 14-19, 22,
# kopie r2.gear4music.com/media/47/478716/download_478716.pdf.
# Manual nema obrazek panelu -> kresba orientacni, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

URL_M = 'r2.gear4music.com/media/47/478716/download_478716.pdf'
SRC = ('dbx 166xs – User Manual „Dual Compressor/Limiter/Gate“ (Harman, 166XS Owner\'s Manual, PN 5055035-A, © 2015), kap. 2.2 Front Panel s. 5–9, Appendix A.1 Specifications s. 22, kopie ' +
       URL_M + ' (čteno 1. 1. 2027)')


def dbx166():
    W, H = 2400, 221
    col, ink = (22, 22, 24), (230, 230, 230)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (110, 110, 110))
    text_c(d, (150, 40), 'dbx 166xs', font(22), ink)
    c = []

    def kn(cid, name, grp, x, note, mn='', mx=''):
        y, r = 120, 17
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 22), name.upper(), font(11), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, verified=False), group=grp))

    def bt(cid, name, grp, x, note, colour='#ff3b2a'):
        push(d, x, 120, '', ink, w=30, h=24); text_c(d, (x, 160), name.upper(), font(10), ink)
        b = button(cid, name, x, 120, note, colour=colour, group=grp, w=30, h=24); b['verified'] = False
        c.append(b)

    for ch, x0 in ((1, 200), (2, 1200)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 + 20, 190), 'CH %d' % ch, font(14), ink)
        kn(p + 'gate_threshold', 'Gate Threshold', g, x0 + 50, 'EXPANDER/GATE THRESHOLD: úplně vlevo OFF (gate vyřazen), vpravo +15 dBu (s. 5, spec. s. 22). LED BELOW/ABOVE se neukládají.', mn='Off', mx='+15 dBu')
        bt(p + 'sc_enable', 'SC Enable', g, x0 + 120, 'SIDECHAIN ENABLE: zapne smyčku sidechain (TRS vzadu); LED svítí i bez zapojeného kabelu (s. 6).', colour='#ffb000')
        kn(p + 'gate_release', 'Gate Release', g, x0 + 190, 'Expander/Gate RELEASE: SLOW až FAST (s. 6); spec. 30 ms až 3 s (s. 22).', mn='Slow', mx='Fast')
        bt(p + 'contour', 'Contour', g, x0 + 260, 'CONTOUR: detektor méně citlivý na nízké kmitočty (s. 6).', colour='#ffb000')
        kn(p + 'comp_threshold', 'Threshold', g, x0 + 340, 'Compressor THRESHOLD: −40 dBu až +20 dBu (s. 6, spec. s. 22). LED BELOW/OVEREASY/ABOVE se neukládají.', mn='-40 dBu', mx='+20 dBu')
        bt(p + 'overeasy', 'OverEasy', g, x0 + 410, 'OVEREASY: stisknuto = měkké koleno OverEasy, vysunuto = tvrdé koleno (s. 7).', colour='#ffb000')
        kn(p + 'ratio', 'Ratio', g, x0 + 480, 'Compressor RATIO: 1:1 (bez komprese) až ∞:1 (s. 7, spec. s. 22).', mn='1:1', mx='∞:1')
        kn(p + 'attack', 'Attack', g, x0 + 550, 'ATTACK: FAST až SLOW (s. 7); spec. 3 až 340 ms pro 15 dB stažení (s. 22).', mn='Fast', mx='Slow')
        kn(p + 'release', 'Release', g, x0 + 620, 'RELEASE: FAST až SLOW (s. 7–8); spec. 200 dB/s až 3 dB/s (s. 22).', mn='Fast', mx='Slow')
        bt(p + 'auto', 'Auto', g, x0 + 685, 'AUTO: vyřadí knoby Attack/Release, časy programově závislé (s. 8).', colour='#ffb000')
        kn(p + 'output_gain', 'Output Gain', g, x0 + 755, 'OUTPUT GAIN: pevný zisk −20 až +20 dB, působí před PeakStop (s. 8).', mn='-20 dB', mx='+20 dB')
        kn(p + 'peakstop', 'PeakStop Level', g, x0 + 835, 'PEAKSTOP LEVEL: práh limiteru +0 až +20 dBu; LED svítí při omezování špiček (s. 9, spec. s. 22).', mn='0 dBu', mx='+20 dBu')
        bt(p + 'bypass', 'Bypass', g, x0 + 905, 'BYPASS: pevně zapojený bypass, pro každý kanál zvlášť (s. 8).')
        d.rectangle((x0 + 940, 95, x0 + 1000, 145), fill=(10, 10, 10), outline=ink, width=1); text_c(d, (x0 + 970, 160), 'GR', font(10), ink)
    bt('stereo_couple', 'Stereo Couple', 'Stereo', 2265, 'STEREO COUPLE: jedno tlačítko pro celý přístroj; stisknuto = stereo, kanál 1 řídí oba, ovladače kanálu 2 nefungují kromě Bypass, SC Enable, Contour a měřidla GR (s. 9).')
    save(img, 'dbx166xs.jpg')
    return dict(id='dbx.166xs', name='dbx 166xs', manufacturer='dbx (Harman)', formFactor='19" 1U', kind='compressor', category='mixing',
                w=W, h=H, image='dbx166xs.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle User Manual dbx 166xs, rozmístění orientační – z fotky se nečte. Měřidla GAIN REDUCTION, LED prahů a LED PeakStop se neukládají.',
                sources=[SRC],
                openQuestions=['Rozmístění na panelu manuál neuvádí (chybí obrázek panelu; pořadí v kresbě = pořadí popisu v manuálu). Pošli fotku zepředu.',
                               'Attack a Release: na panelu jen FAST–SLOW; milisekundy jen ve specifikaci (3–340 ms, 200–3 dB/s), poloha ↔ hodnota neznámá.',
                               'Kapitola 4 mluví o „Hard Knee On/Off“, na panelu je ale jen tlačítko OverEasy (vysunuto = tvrdé koleno).',
                               'Specifikace s. 22 uvádí u PeakStop „Gain Adjustment −20 až +20 dB“, text s. 8–9 dává zisk do Output Gain a PeakStop jen jako práh.'],
                controls=c)


HELP_C = {'stereo_couple': 'STEREO COUPLE: jedno tlačítko pro celý přístroj. Zapnuto = stereo, kanál 1 řídí oba kanály; u kanálu 2 dál fungují jen Bypass, SC Enable, Contour a měřidlo stažení. Na stereo bus nebo stereo stopy.'}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'gate_threshold': 'Gate Threshold' + k + ': práh expanderu/gatu. Úplně vlevo OFF = gate vyřazený, doprava až +15 dBu – signál pod prahem se tlumí (poměr 10:1, hloubka přes 60 dB). Červená LED BELOW = pod prahem, zelená ABOVE = nad.',
        p + 'sc_enable': 'SC Enable' + k + ': zapne sidechain smyčku (TRS konektor vzadu) – detektor pak poslouchá externí nebo upravený signál (např. de-essing přes EQ). LED svítí i bez zapojeného kabelu.',
        p + 'gate_release': 'Gate Release' + k + ': jak rychle gate zavírá, 30 ms až 3 s. SLOW pro šum za zpěvem, FAST pro bicí. Tip z manuálu: proti drnčení nastav delší než jedna perioda základního tónu.',
        p + 'contour': 'Contour' + k + ': detektor kompresoru méně reaguje na basy – komprese se tolik „nepumpuje“ od basových tónů. Manuál: u zpěvu, když hlas zeslábne/ztenčí se.',
        p + 'comp_threshold': 'Threshold' + k + ': práh kompresoru −40 dBu až +20 dBu. Zelená LED = pod prahem, červená = nad, žlutá = v oblasti OverEasy (jen se zapnutým OverEasy).',
        p + 'overeasy': 'OverEasy' + k + ': zapnuto = měkké koleno dbx OverEasy (komprese nastupuje postupně), vypnuto = tvrdé koleno. Manuál: nejhladší komprese = OverEasy + Auto.',
        p + 'ratio': 'Ratio' + k + ': poměr komprese 1:1 (bez komprese, např. jen gate) až ∞:1 (limiter). Tipy z manuálu: zpěv ~4:1, basa ~4:1, kopák 6:1, limitace 10:1 a víc.',
        p + 'attack': 'Attack' + k + ': náběh komprese FAST až SLOW (specifikace 3 až 340 ms pro 15 dB stažení). Nepůsobí, když je zapnuté Auto.',
        p + 'release': 'Release' + k + ': uvolnění FAST až SLOW (specifikace 200 dB/s až 3 dB/s). Nepůsobí, když je zapnuté Auto.',
        p + 'auto': 'Auto' + k + ': vyřadí knoby Attack a Release, časy se řídí podle signálu (programově závislé).',
        p + 'output_gain': 'Output Gain' + k + ': pevný výstupní zisk −20 až +20 dB, působí před limiterem PeakStop. Doplň jím hlasitost ubranou kompresí.',
        p + 'peakstop': 'PeakStop Level' + k + ': práh výstupního limiteru špiček 0 až +20 dBu. LED svítí, když omezuje; když svítí i na +20 dBu, dochází k tvrdému ořezu. Jako „line amp“ nastav +20.',
        p + 'bypass': 'Bypass' + k + ': pevně zapojený bypass, signál jde beze změny; pro každý kanál zvlášť (i ve stereu). LED svítí v bypassu při zapnutém napájení.',
    })
HELP = {'dbx.166xs': {'source': 'dbx 166xs User Manual (PN 5055035-A), s. 5–9, 14–19, 22 (' + URL_M + ')', 'controls': HELP_C}}

DB_NEW = {'id': 'dbx.166xs', 'manufacturer': 'dbx', 'model': '166xs', 'kind': 'compressor', 'format': '19" 1U',
          'status': 'profil dbx.166xs hotový – běh 1. 1. 2027 09:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'User Manual dbx 166xs (PN 5055035-A), kopie ' + URL_M,
          'note': '2 kanály × 13 ovladačů + Stereo Couple; Attack/Release bez ms na panelu, rozpory Hard Knee / PeakStop gain (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [dbx166()]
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
