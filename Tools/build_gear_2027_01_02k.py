# Vlastni kresba panelu + profil (beh 2. 1. 2027, 18:16 UTC = 19:16 Praha): Empirical Labs FATSO EL7x.
# Hodnoty VYHRADNE podle "USERS MANUAL – FULL ANALOG TAPE SIMULATOR & OPTIMIZER WITH KNEE COMPRESSOR – FATSO EL7x",
#   s. 4, 6, 8-16, kopie u prodejce: c3.zzounds.com/media/fatso_el7x_manual-15f4450f48d9c6b01e45a10ae1795ab3.pdf
# Poradi zleva doprava z textu nejde -> layoutVerified=False, verified=False, fotka kresbu necte.
# Stavy tlacitka TRANNY/Bypass manual nevypisuje -> ulozen jen hardwarovy Bypass (cervena LED), TRANNY jako otevrena otazka.
#
#   RM_OUT=Assets python3 Tools/build_gear_2027_01_02k.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_gear_2027_01_01l import Panel2U

URL_MAN = 'c3.zzounds.com/media/fatso_el7x_manual-15f4450f48d9c6b01e45a10ae1795ab3.pdf'
SRC_MAN = ('Empirical Labs – „USERS MANUAL – FULL ANALOG TAPE SIMULATOR & OPTIMIZER WITH KNEE COMPRESSOR – FATSO EL7x“, '
           's. 4 (vlastnosti, 2 kanály, single height), 6 (rychlý start), 8–9 (recall sheet), 10–16 (Warmth, kompresory, Tranny, link, bypass), '
           'kopie u prodejce: ' + URL_MAN + ' (čteno 2. 1. 2027)')

WARM = ['0', '1', '2', '3', '4', '5', '6', '7']
OFFON = ['Off', 'On']


class Panel1U(Panel2U):
    ROWS = (118,)

    def __init__(self, title, col=(38, 38, 44), ink=(235, 235, 235)):
        self.W, self.H = 2400, 221
        self.ink = ink
        self.img = Image.new('RGB', (self.W, self.H), col); self.d = ImageDraw.Draw(self.img)
        rack_holes(self.d, self.W, self.H, (10, 10, 10), (110, 110, 110))
        text_c(self.d, (190, 30), title, font(20), ink)
        self.c = []


def fatso():
    p = Panel1U('EMPIRICAL LABS  FATSO EL7x')
    y = p.ROWS[0]
    for ch, x0 in ((1, 300), (2, 1300)):
        g = 'Channel %d' % ch; k = 'ch%d_' % ch
        text_c(p.d, (x0 - 60, y), 'CH%d' % ch, font(14), p.ink)
        p.kn(k + 'input', 'Input', g, x0 + 20, y, 'INPUT: plynulý knob („drive“), stupnice 0 až 10½ (s. 4, 15, 16); víc vstupu = víc komprese a Warmth.', '0', '10½')
        p.kn(k + 'output', 'Output', g, x0 + 130, y, 'OUTPUT: kalibrovaný výstup; pro +4 začít na 7,5, pro −10 zařízení 5,5–7 (s. 16).', '0', '10½')
        p.st(k + 'warmth', 'Warmth', g, x0 + 240, y, WARM, 'WARMTH: krokový, 8 rozsahů – 0 = bez akce (žádná LED), až 7 (s. 13); ovládá se tlačítkem (s. 15).')
        p.sw(k + 'buss', 'Buss', g, x0 + 350, y, OFFON, 'Kompresor BUSS – LED (s. 11, recall sheet s. 8–9). Typy se volí tlačítkem COMP.')
        p.sw(k + 'eleven', 'Eleven', g, x0 + 420, y, OFFON, 'Kompresor ELEVEN – LED (s. 11, recall sheet).')
        p.sw(k + 'track', 'Track', g, x0 + 490, y, OFFON, 'Kompresor TRACK – červená LED (s. 10–11).')
        p.sw(k + 'spank', 'Spank', g, x0 + 560, y, OFFON, 'Kompresor SPANK – lze kombinovat s ostatními třemi, celkem 7 typů (s. 11).')
        p.sw(k + 'bypass', 'Bypass', g, x0 + 650, y, OFFON, 'BYPASS: multiplexovaný s tlačítkem TRANNY, hardwarové relé, svítí červená LED (s. 15).')
    p.sw('link', 'Stereo Link', 'Global', 2250, y, OFFON, 'LINK: stisk obou tlačítek COMP naráz, svítí oranžová LED na obou kanálech (s. 14).')
    save(p.img, 'empiricallabs_fatso.jpg')
    return dict(id='empiricallabs.fatso', name='Empirical Labs FATSO EL7x', manufacturer='Empirical Labs', formFactor='19" 1U',
                kind='compressor', category='mixing', w=p.W, h=p.H, image='empiricallabs_fatso.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle uživatelského manuálu FATSO EL7x, rozmístění orientační – z fotky se nečte. LED měřidla se neukládají.',
                sources=[SRC_MAN],
                openQuestions=['Rozmístění ovladačů neověřeno – pošli fotku zepředu.',
                               'Tlačítko TRANNY/Bypass: manuál nevypisuje, jaké stavy TRANNY tlačítko cykluje a jak je ukazují LED – uložen jen Bypass; stav TRANNY zapiš do poznámky.',
                               'Typy kompresoru jsou uložené jako 4 LED (jako v recall sheetu s. 8–9); manuál neuvádí, jestli jde kompresor úplně vypnout.',
                               'Maximum 10½ manuál uvádí pro knoby obecně (s. 4), ne výslovně pro Input/Output.',
                               'Starší link (stisk obou WARMTH, různé kompresory v kanálech, s. 14) se neukládá zvlášť.',
                               'Výška „single height“ / 1,75" (s. 4, 15) – 1U odvozeno.'],
                controls=p.c)


H = {}
for ch in (1, 2):
    k = 'ch%d_' % ch; s = ' (kanál %d)' % ch
    H[k + 'input'] = 'Input' + s + ': vstup/„drive“ – čím víc, tím víc komprese i Warmth. Postup z manuálu: nejdřív nastav kompresor, pak vstupem zhruba 5 dB stažení (GR) na začátek. Stupnice 0 až 10½.'
    H[k + 'output'] = 'Output' + s + ': kalibrovaný výstup. Pro rychlé nastavení na +4 začni na 7,5, pro −10 zařízení na 5,5 až 7. Stupnice 0 až 10½.'
    H[k + 'warmth'] = 'Warmth' + s + ': 8 kroků, 0 = vypnuto (žádná LED) až 7. Je to výškový „zkrocovač“ (horní bargraf ukazuje stažení na 20 kHz), ne de-esser. 3–5 dB je na většině signálů už hodně; když svítí všechny LED, „opravdu víš, co děláš“.'
    H[k + 'buss'] = 'Buss' + s + ': kompresor typu BUSS (LED). Typ se přepíná tlačítkem COMP dokola. Manuál: 5 a víc dB BUSS komprese je už hodně tvrdé.'
    H[k + 'eleven'] = 'Eleven' + s + ': kompresor typu ELEVEN (LED), volí se tlačítkem COMP. Při pumpování nebo lupancích v basech manuál radí zkusit jiný typ.'
    H[k + 'track'] = 'Track' + s + ': kompresor TRACK („tracking“), svítí červená LED. Volí se tlačítkem COMP.'
    H[k + 'spank'] = 'Spank' + s + ': kompresor SPANK – jde zapnout i spolu s Buss, Eleven nebo Track, takže je celkem 7 typů (poměrů). Zapni LED, které svítí.'
    H[k + 'bypass'] = 'Bypass' + s + ': hardwarový bypass (relé), svítí červená LED. Je na stejném tlačítku jako TRANNY: podržením (starší kusy dvojklik) se jde v nabídce zpět, takže se z libovolného stavu dá jedním stiskem do bypassu.'
H['link'] = 'Stereo Link: stiskni obě tlačítka COMP naráz, na obou kanálech svítí oranžová LED. Manuál: u room mikrofonů nelinkované kanály často znějí víc stereo.'
HELP = {'empiricallabs.fatso': {'source': 'FATSO EL7x Users Manual, s. 4, 6, 8–16 (' + URL_MAN + ')', 'controls': H}}
DB_NEW = [
    {'id': 'empiricallabs.fatso', 'manufacturer': 'Empirical Labs', 'model': 'FATSO EL7x', 'kind': 'compressor', 'format': '19" 1U',
     'status': 'profil empiricallabs.fatso hotový – běh 2. 1. 2027 19:16 (jen ruční zadání, rozmístění neověřené)',
     'manual': 'FATSO EL7x Users Manual, ' + URL_MAN,
     'note': '17 ovladačů (2 kanály × Input, Output, Warmth 0–7, 4 LED kompresorů, Bypass + Link); stavy TRANNY manuál nevypisuje – neukládá se.'},
]


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [fatso()]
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
        print(p['id'], len(ids_c), 'bez napovedy:', [x for x in ids_c if x not in h], 'navic:', [x for x in h if x not in ids_c], 'dup:', len(ids_c) - len(set(ids_c)))
