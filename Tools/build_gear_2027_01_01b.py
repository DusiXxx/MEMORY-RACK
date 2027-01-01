# Vlastni kresba panelu + profil (beh 1. 1. 2027, 02:16 UTC = 03:16 Praha):
#   API 525 (kompresor/limiter, modul 500 series, 1 slot)
# Hodnoty VYHRADNE podle materialu API:
#   produktova stranka apiaudio.com/product/525-compressor/ (= apiaudio.com/product.php?id=104, popis + spec tabulka),
#   brozura www.apiaudio.com/docs/brochures/br525.pdf,
#   list „525 Discrete Compressor“ s popisem ovladacu (kopie www.barryrudolph.com/recall/manuals/br525.pdf).
# Rozsahy Input/Output/Ceiling v dB materialy neuvadeji -> knoby bez popisku krajnich hodnot.
# Poradi prvku a potisk panelu materialy v textu neuvadeji -> layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_01b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, button, push

URL_W = 'apiaudio.com/product/525-compressor/'
URL_B = 'www.apiaudio.com/docs/brochures/br525.pdf'
URL_R = 'www.barryrudolph.com/recall/manuals/br525.pdf'
SRC = ('API 525 – produktová stránka „525 Compressor“ s popisem a specifikacemi (' + URL_W + '), brožura (' + URL_B +
       ') a list „525 Discrete Compressor“ s popisem ovladačů (kopie ' + URL_R + '), čteno 1. 1. 2027')

BTN = [
    ('rel_1', 'REL 1', 'Release', 'Spínač Release 1. Release se volí dvěma spínači: oba vypnuté 0,1 s, 1 zapnutý 0,5 s, 2 zapnutý 2,0 s, 1 i 2 zapnuté 2,5 s (spec. apiaudio.com; list uvádí u „1 In“ překlep .05 s).'),
    ('rel_2', 'REL 2', 'Release', 'Spínač Release 2 – viz Release 1 (0,1 / 0,5 / 2,0 / 2,5 s).'),
    ('compression', 'COMP', 'Switches', 'Compression: poměr 2:1 (list 525, spec. „Slopes: Compression 2:1“).'),
    ('limit', 'LIMIT', 'Switches', 'Limit: poměr 20:1 (list 525, spec. „Limit 20:1“).'),
    ('off', 'OFF', 'Switches', 'OFF: vypne stahování zisku, přístroj zůstává v cestě signálu (list 525).'),
    ('ds', 'D-S', 'Switches', 'D-S: de-esser, potlačí sykavky (list 525, „De-Ess function“).'),
    ('bypass', 'BYP', 'Switches', 'Bypass: přemostění relé (hardwire), přemostí i při výpadku napájení (list 525).'),
]


def api525():
    W, H = 450, 2300
    col, ink = (70, 74, 80), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(30, 34, 40), width=3)
    for y in (40, H - 40):
        d.ellipse((W / 2 - 18, y - 18, W / 2 + 18, y + 18), fill=(10, 14, 20))
    text_c(d, (W / 2, 110), '525', font(54), ink)
    text_c(d, (W / 2, H - 110), 'API', font(40), ink)
    # VU meter stazeni (neuklada se)
    d.rectangle((70, 190, 380, 400), fill=(230, 220, 180), outline=(20, 20, 20), width=3)
    text_c(d, (W / 2, 370), 'GAIN REDUCTION', font(18), (20, 20, 20))
    c = []
    for i, (cid, name, txt, lab) in enumerate([
            ('input', 'Input', 'Input: nastavuje práh (threshold) kompresoru (list 525). Rozsah v dB materiály neuvádějí.', 'INPUT'),
            ('output', 'Output', 'Output: výstupní úroveň / make-up gain (list 525). Rozsah v dB materiály neuvádějí.', 'OUTPUT'),
            ('ceiling', 'Ceiling', 'Ceiling: funguje jako současné otočení Input i Output stejným směrem (list 525). Rozsah materiály neuvádějí.', 'CEILING')]):
        y = 560 + i * 300
        d.ellipse((W / 2 - 70, y - 70, W / 2 + 70, y + 70), fill=(20, 20, 20))
        text_c(d, (W / 2, y - 105), lab, font(24), ink)
        k = knob(cid, name, W / 2, y, 60, txt, verified=False)
        k['group'] = 'Compressor'
        c.append(k)
    y0, dy = 1440, 110
    for i, (cid, lab, grp, txt) in enumerate(BTN):
        x = 140 if i % 2 == 0 else 310
        y = y0 + (i // 2) * dy * 1.5
        push(d, x, y, lab, ink)
        b = button(cid, lab, x, y, txt, group=grp)
        b['verified'] = False
        c.append(b)
    save(img, 'api525.jpg')
    return dict(id='api.525', name='API 525', manufacturer='API', formFactor='500 series, 1 slot', slots500=1,
                kind='compressor', category='mixing', w=W, h=H, image='api525.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle materiálů API, rozmístění orientační – z fotky se nečte. VU metr stažení se neukládá.',
                sources=[SRC],
                openQuestions=['Rozmístění prvků a potisk panelu nejsou v textu materiálů API. Pošli fotku zepředu.',
                               'Release: popis v textu „0.1s, 0.5s, 1.5s, & 2.0s“ × spec. tabulka a list „0.1, 0.5, 2.0, 2.5 s“ (uloženo podle spec. a listu); list u „1 In“ uvádí .05 s (zřejmě překlep).',
                               'Brožura mluví o jednom „compression/limit switch“, list o dvou spínačích Compression a Limit – uloženo jako dva spínače; co platí, když nejsou zapnuté oba/žádný, materiály neuvádějí.',
                               'Rozsahy Input, Output a Ceiling v dB materiály neuvádějí (jen max. stažení 25 dB, attack pevně 15 µs).',
                               'Starší list a dnešní stránka se liší ve specifikacích (vstupní impedance >30k × 60k Ω, výstupní 100 × 75 Ω).'],
                controls=c)


HELP_C = {
    'input': 'Input: nastavuje práh (threshold) – čím víc, tím dřív kompresor začne stahovat. Stažení ukazuje VU metr (max. 25 dB). Rozsah v dB manuál neuvádí. Attack je pevný, velmi rychlý (15 µs), volit se nedá.',
    'output': 'Output: výstupní úroveň (make-up gain) – dorovná hlasitost po stažení. Rozsah v dB manuál neuvádí.',
    'ceiling': 'Ceiling: jedním knobem posouvá zároveň práh (Input) i výstup (Output) – jako byste otočili oběma najednou stejným směrem. Tip: rychlé doladění míry komprese bez velké změny hlasitosti.',
    'rel_1': 'Release 1: jeden ze dvou spínačů doby uvolnění. Oba vypnuté 0,1 s, jen 1 = 0,5 s, jen 2 = 2,0 s, 1 i 2 = 2,5 s. Release navíc závisí na kmitočtu: výšky/plné pásmo se uvolňují rychleji než samotné basy.',
    'rel_2': 'Release 2: druhý spínač doby uvolnění. Oba vypnuté 0,1 s, jen 1 = 0,5 s, jen 2 = 2,0 s, 1 i 2 = 2,5 s.',
    'compression': 'Compression: režim komprese s poměrem 2:1 – jemnější zhutnění.',
    'limit': 'Limit: režim limiteru s poměrem 20:1 – tvrdé hlídání špiček.',
    'off': 'OFF: vypne stahování zisku, ale signál dál prochází obvody přístroje (i Output). Na porovnání zvuku bez komprese.',
    'ds': 'D-S: de-esser – potlačí sykavky („s“) v signálu, typicky u zpěvu.',
    'bypass': 'Bypass: přemostí celý 525 relé (hardwire); přemostí se i při výpadku napájení.',
}
HELP = {'api.525': {'source': 'API 525 – stránka ' + URL_W + ', brožura ' + URL_B + ', list 525 (' + URL_R + ')', 'controls': HELP_C}}

DB_NEW = [{'id': 'api.525', 'manufacturer': 'API', 'model': '525', 'kind': 'compressor', 'format': '500 series, 1 slot',
           'status': 'profil api.525 hotový – běh 1. 1. 2027 03:16 (jen ruční zadání, rozmístění neověřené)',
           'manual': 'Stránka ' + URL_W + ', brožura ' + URL_B + ', list ' + URL_R,
           'note': '10 ovladačů: Input, Output, Ceiling, Release 1/2, Compression 2:1, Limit 20:1, OFF, D-S, Bypass; VU stažení se neukládá; rozsahy knobů v dB neuvedeny.'}]

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [api525()]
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
        print(p['id'], len(p['controls']), 'bez napovedy:', [x['id'] for x in p['controls'] if x['id'] not in h])
