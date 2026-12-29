# Vlastni kresba panelu + profil (beh 29. 12. 2026, 05:16 UTC):
#   API 527A Compressor/Limiter (500 series)  – Operator's Manual v20-07-13 (apiaudio.com)
#   SSL Fusion (19" 2U stereo)                – Fusion User Guide, January 2021 (Solid State Logic)
# Hodnoty VYHRADNE podle manualu vyrobce. Co manual nerika (rozmisteni, smer stupnic, rozsahy
# THRESHOLD/X-OVER/WIDTH/SPACE u Fusion), se NEvymysli: verified=False + openQuestions; fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29d.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes, module_base, W5, H5
from build_pro_panels import knob, rotary, button, leds, knob_ticks, push

API_SRC = ("API 527A Compressor/Limiter – Operator's Manual v20-07-13 (Automated Processes Inc.), s. 3–11 ovladače, s. 12 specifikace; "
           'apiaudio.com/docs/manuals/527A_user_20-07-13.pdf (čteno 29. 12. 2026)')
FUS_SRC = ('Solid State Logic – Fusion User Guide (Owner\'s Manual), January 2021, s. 2 formát 2U, s. 8–15 ovladače, s. 20 rozměry; '
           'kopie SSL dokumentu na fullcompass.com/common/files/86617-FUSIONSSLUserGuide.pdf (čteno 29. 12. 2026)')


def toggle(cid, name, x, y, opts, note):
    return dict(id=cid, name=name, group='Switches', type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=[[x, y - 30], [x, y + 30]], colour='#d8d8d8'))


def api527a():
    ink = (235, 235, 235)
    img, d = module_base((52, 56, 62), ink, '527A', 'API')
    c = []
    x = W5 / 2
    for i, (cid, nm, mn, mx, note) in enumerate((
            ('threshold', 'THRESHOLD', '-20', '+10', 'Práh, kde začíná komprese: +10 až −20 dB, potenciometr s 31 zarážkami (manuál s. 4; ve specifikaci s. 12 jako dBu).'),
            ('ratio', 'RATIO', '1:1', 'inf:1', 'Poměr 1:1 až ∞:1, 31 zarážek; 10:1 a víc se bere jako limiter (manuál s. 4). Jednotlivé hodnoty manuál neuvádí.'),
            ('attack', 'ATTACK', '1 ms', '25 ms', 'Náběh 1–25 ms, 31 zarážek; vnější prstenec soustředného ovladače ATTACK/RELEASE (manuál s. 4–5). Kresba ho dává zvlášť.'),
            ('release', 'RELEASE', '0.3 s', '3 s', 'Doběh 0,3–3 s, 31 zarážek; vnitřní (středový) knob soustředného ovladače (manuál s. 5).'),
            ('output', 'OUT', '-inf', '+10', 'Výstupní zisk (make-up) −∞ až +10 dB, 0 = jednotkový zisk, 31 zarážek (manuál s. 5).'))):
        y = 260 + i * 200
        knob_ticks(d, x, y, 60, 11, ink, w=2, L=8)
        text_c(d, (x, y + 88), nm, font(24), ink)
        c.append(knob(cid, nm, x, y, 60, note + ' Směr stupnice a přesný potisk manuál neuvádí – ukládá se poloha.',
                      colour='#2a2a2a', minLabel=mn, maxLabel=mx, verified=False))
    y = 1270
    for j, (cid, nm, opts, note) in enumerate((
            ('type', 'TYPE', ['NEW', 'OLD'], 'Zapojení kompresoru: NEW = feed-forward, OLD = feed-back (manuál s. 6).'),
            ('knee', 'KNEE', ['HARD', 'SOFT'], 'Koleno: HARD = ostrá charakteristika, SOFT = zaoblená (manuál s. 7).'),
            ('thrust', 'THRUST', ['OUT', 'IN'], 'THRUST® filtr před RMS detektorem (−15 dB na 20 Hz, +15 dB na 20 kHz); OUT = bez filtru (manuál s. 8).'))):
        xx = 110 + j * 115
        text_c(d, (xx, y - 60), nm, font(18), ink)
        c.append(toggle(cid, nm, xx, y, opts, note + ' Druh přepínače (páčka) a která poloha je nahoře, manuál neuvádí.'))
    y = 1400
    for j, (cid, nm, opts, note) in enumerate((
            ('link', 'LINK', ['OUT', 'IN'], 'IN = sčítání řídicího napětí s dalšími 527/527A (není master/slave) (manuál s. 10).'),
            ('meter', 'METER', ['GR', 'OUT'], 'Co ukazuje 10segmentový LED metr: GR = stažení −1 až −24 dB, OUT = výstup v dBu (manuál s. 11).'))):
        xx = 110 + j * 115
        text_c(d, (xx, y - 60), nm, font(18), ink)
        c.append(toggle(cid, nm, xx, y, opts, note + ' Druh přepínače a která poloha je nahoře, manuál neuvádí.'))
    push(d, 345, 1400, 'IN', ink, w=56, h=40)
    c.append(leds('comp_in', 'IN/BYP', ['OUT', 'IN', 'BYP'], [[345, 1400]], [-1, 0, 0],
                  'Krátký stisk přepíná IN (svítí žlutě) / OUT (nesvítí, signál bez komprese, výstup na 0 dB); podržení přepne BYPass (svítí červeně, vstup rovnou na výstup) (manuál s. 9). '
                  'Kliknutím v kresbě se nastaví IN; BYP vyber ze seznamu hodnot.', '#ffd21a', verified=False, w=56, h=40))
    save(img, 'api527a.jpg')
    return dict(id='api.527a', name='API 527A', manufacturer='API', formFactor='500 series, 1 slot', slots500=1, kind='compressor', category='mixing',
                w=W5, h=H5, image='api527a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Operator\'s Manual API v20-07-13, rozmístění orientační – z fotky se nečte. '
                          'ATTACK a RELEASE jsou na skutečném panelu jeden soustředný ovladač; v kresbě zvlášť.',
                sources=[API_SRC],
                openQuestions=['Rozmístění ovladačů manuál neuvádí – kresba je orientační; pošli fotku zepředu.',
                               'Směr stupnic (kde je −20 / +10 u THRESHOLD apod.) a potisk 31 zarážek manuál neuvádí – ukládá se poloha.',
                               'TYPE, KNEE, THRUST, LINK, METER: manuál je nazývá „switch“ (TYPE „toggle“), ale neříká, která poloha je nahoře.',
                               'Metr: s. 11 uvádí výstup +14 až −14 dBu, specifikace s. 12 „14 to +14 dBu“ – metr i LED OV (+21 dBu) se neukládají.',
                               'Šířka modulu (1 slot) ze specifikace jednoznačně neplyne („1.5 x 5.25 x 7“ bez os) – převzato jako 1 slot.'],
                controls=c)


def fusion():
    W, H = 2400, 442
    img = Image.new('RGB', (W, H), (54, 58, 66)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(36, 38, 42), width=3)
    rack_holes(d, W, H, (14, 14, 16), (96, 98, 104))
    ink = (232, 232, 232)
    d.text((80, 24), 'SSL  FUSION', font=font(30), fill=ink)
    c = []
    yk, yb = 200, 360

    def k(cid, nm, x, mn, mx, note, ce=''):
        knob_ticks(d, x, yk, 46, 11, ink, w=2, L=7)
        text_c(d, (x, yk + 78), nm, font(18), ink)
        c.append(knob(cid, nm, x, yk, 46, note, colour='#202020', minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False))

    def r(cid, nm, x, opts, note):
        text_c(d, (x, yk + 78), nm, font(18), ink)
        c.append(rotary(cid, nm, x, yk, 42, opts, note + ' Pořadí poloh na panelu neověřeno.', colour='#202020', verified=False))

    def b(cid, nm, x, note, col='#ffa020'):
        push(d, x, yb, nm, ink, w=56, h=36)
        bb = button(cid, nm, x, yb, note + ' Rozmístění neověřeno.', colour=col, w=56, h=36); bb['verified'] = False
        c.append(bb)

    def s(cid, nm, x, opts, note, col='#ffffff'):
        push(d, x, yb, nm, ink, w=56, h=36)
        c.append(leds(cid, nm, opts, [[x, yb]], [-1] + [0] * (len(opts) - 1), note + ' Kliknutím v kresbě se nastaví první režim, ostatní vyber ze seznamu hodnot. Rozmístění neověřeno.',
                      col, verified=False, w=56, h=36))

    U = ' Ukládá se poloha.'
    k('input_trim', 'INPUT TRIM', 160, '-12', '+12', 'Vstupní zisk ±12 dB, zarážka na 12 hodinách = 0 dB (guide s. 8).' + U, '0')
    r('hpf', 'HPF', 320, ['OFF', '30 Hz', '40 Hz', '50 Hz'], 'Horní propust 18 dB/okt: OFF / 30 / 40 / 50 Hz (guide s. 8; na s. 19 nazýván „rotary encoder“).')
    k('drive', 'DRIVE', 520, '1', '11', 'Vintage Drive – míra saturace, potisk 1 (nejméně) až 11 (nejvíc); výstup se automaticky dorovnává (guide s. 9–10).' + U)
    k('density', 'DENSITY', 680, 'MIN', 'MAX', 'Vintage Drive – hustota (MIN až MAX); s vyšší hodnotou roste i celková úroveň (guide s. 9).' + U)
    b('vd_in', 'IN', 600, 'Zapne sekci Vintage Drive (svítí oranžově) (guide s. 9).')
    r('eq_low_freq', 'LOW', 880, ['30 Hz', '50 Hz', '70 Hz', '90 Hz'], 'Violet EQ – kmitočet basového šelfu 30 / 50 / 70 / 90 Hz (guide s. 11).')
    k('eq_low_gain', 'LOW GAIN', 1010, '-9', '+9', 'Violet EQ – zisk basového šelfu ±9 dB, zarážka na 12 hodinách = 0 dB (guide s. 11).' + U, '0')
    r('eq_high_freq', 'HIGH', 1140, ['8 kHz', '12 kHz', '16 kHz', '20 kHz'], 'Violet EQ – kmitočet výškového šelfu 8 / 12 / 16 / 20 kHz (guide s. 11).')
    k('eq_high_gain', 'HIGH GAIN', 1270, '-9', '+9', 'Violet EQ – zisk výškového šelfu ±9 dB, zarážka na 12 hodinách = 0 dB (guide s. 11).' + U, '0')
    b('eq_in', 'IN', 1075, 'Zapne Violet EQ (guide s. 11).')
    k('hfc_threshold', 'THRESHOLD', 1460, '', '', 'HF Compressor – práh; rozsah guide neuvádí (doporučený start pro mix „+2dB“). Attack, release a ratio jsou pevné (guide s. 12).' + U)
    k('hfc_xover', 'X-OVER', 1600, '', '', 'HF Compressor – dělicí kmitočet, od kterého se výšky komprimují; rozsah guide neuvádí (start kolem 15 kHz). V režimu LMC je to WET/DRY (guide s. 12).' + U)
    s('hfc_mode', 'IN', 1530, ['OUT', 'IN', 'LMC'], 'HF Compressor: stisk zapne (svítí žlutě/bíle); podržení 5 s přepne na Stereo LMC (svítí modře/bíle) – paralelní kompresor přes celé pásmo (guide s. 12).', '#ffd21a')
    k('width', 'WIDTH', 1780, '', '', 'Stereo Image – zdvih/útlum bočního (side) signálu; rozsah guide neuvádí (guide s. 12).' + U)
    k('space', 'SPACE', 1920, '', '', 'Stereo Image – široký zdvih/útlum basů v side signálu; guide varuje, že nad „+4dB“ může být extrémní (doporučuje +2 až +4 dB) (guide s. 12).' + U)
    b('si_in', 'IN', 1850, 'Zapne Stereo Image (guide s. 12).')
    b('transformer', 'TRANSF', 2060, 'Zapne obvod s výstupním transformátorem 600 Ω, 1:1 (guide s. 13).')
    s('insert', 'INSERT', 1700, ['OUT', 'STEREO', 'M/S'], 'Zapne insert: standardně stereo (svítí jasně bíle); podržení 2 s = Mid-Side (svítí modře) (guide s. 14).')
    b('pre_eq', 'PRE EQ', 1370, 'Přesune insert před Violet EQ (stereo režim), v M/S režimu před Stereo Image (guide s. 14).', '#ffffff')
    s('bypass', 'BYPASS', 2160, ['OFF', 'BYPASS', 'POST TRIM'], 'Úplný bypass (svítí červeně); podržení 2 s = bypass za INPUT TRIM (svítí jasně bíle, vstupní zisk dál platí) (guide s. 14).', '#ff3b2a')
    k('output_trim', 'OUTPUT TRIM', 2280, '-12', '+12', 'Výstupní zisk ±12 dB, zarážka na 12 hodinách = 0 dB (guide s. 14).' + U, '0')
    save(img, 'ssl_fusion.jpg')
    return dict(id='ssl.fusion', name='SSL Fusion', manufacturer='Solid State Logic', formFactor='19" 2U', kind='other', category='mastering',
                w=W, h=H, image='ssl_fusion.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Fusion User Guide (SSL, leden 2021), rozmístění orientační – z fotky se nečte.',
                sources=[FUS_SRC],
                openQuestions=['Rozmístění zleva doprava guide v textu neuvádí – kresba je orientační; pošli fotku zepředu.',
                               'Rozsahy THRESHOLD a X-OVER (HF Compressor), WIDTH a SPACE (Stereo Image) guide neuvádí – ukládá se poloha. Typ ovladačů DRIVE/DENSITY guide neuvádí.',
                               'HPF: s. 8 „stepped“, s. 19 „rotary encoder“ – v profilu jako volič se 4 polohami.',
                               'Tlačítka se dvěma režimy (HF Comp IN/LMC, INSERT stereo/M-S, BYPASS/POST TRIM) se ukládají jako volba ze seznamu.',
                               'Metr (dBu, +24 nahoře) a LED O/L (+27 dBu) se neukládají; nastavení v Settings Mode (jas, cvakání relé) taky ne.'],
                controls=c)


HELP = {
 'api.527a': {'source': "API 527A Operator's Manual v20-07-13, s. 4–11 (apiaudio.com/docs/manuals/527A_user_20-07-13.pdf)", 'controls': {
    'threshold': 'THRESHOLD: úroveň, od které kompresor začne stahovat; +10 až −20 dB (31 zarážek pro snadný recall). Níž = víc komprese.',
    'ratio': 'RATIO: poměr komprese 1:1 až ∞:1 (31 zarážek). Od 10:1 výš se to chová jako limiter.',
    'attack': 'ATTACK: jak rychle kompresor zareaguje po překročení prahu, 1–25 ms. Vnější prstenec soustředného knobu (uprostřed je RELEASE).',
    'release': 'RELEASE: jak rychle se zisk vrátí po poklesu pod práh, 0,3–3 s. Vnitřní knob soustředného ovladače.',
    'output': 'OUT: výstupní zisk (make-up) −∞ až +10 dB; 0 = jednotkový zisk.',
    'type': 'TYPE: NEW = moderní feed-forward zapojení, OLD = klasické feed-back (starší API kompresory).',
    'knee': 'KNEE: HARD = komprese nastoupí ostře na prahu, SOFT = zaobleně, nenápadněji.',
    'thrust': 'THRUST: IN zařadí před detektor filtr (−15 dB na 20 Hz, +15 dB na 20 kHz) – basy pak kompresi tolik „netahají“. OUT = bez filtru.',
    'link': 'LINK: IN propojí řídicí napětí s dalšími 527/527A (stereo). Není to master/slave – sčítají se všechny propojené.',
    'meter': 'METER: co ukazuje LED metr – GR = stažení −1 až −24 dB, OUT = výstupní úroveň v dBu.',
    'comp_in': 'IN/BYP: krátký stisk = IN (žlutá, kompresor pracuje) / OUT (bez komprese, výstup na 0 dB). Podržení = BYPass (červená, vstup jde rovnou na výstup).',
 }},
 'ssl.fusion': {'source': 'SSL Fusion User Guide, January 2021, s. 8–14 (kopie: fullcompass.com/common/files/86617-FUSIONSSLUserGuide.pdf)', 'controls': {
    'input_trim': 'INPUT TRIM: vstupní zisk ±12 dB, zarážka uprostřed = 0 dB. Nastav tak, aby nesvítily O/L LED (+27 dBu).',
    'hpf': 'HPF: horní propust 18 dB/okt na 30 / 40 / 50 Hz, nebo OFF. Uklidí sub-basy před dalším zpracováním.',
    'drive': 'DRIVE (Vintage Drive): míra saturace 1 až 11; výstup se dorovnává automaticky, takže porovnáváš barvu, ne hlasitost.',
    'density': 'DENSITY (Vintage Drive): hustota zkreslení MIN až MAX; s vyšší hodnotou roste i celková úroveň.',
    'vd_in': 'IN (Vintage Drive): zapne saturaci, svítí oranžově. Tříbarevná LED ukazuje, jak silně se budí.',
    'eq_low_freq': 'LOW (Violet EQ): kmitočet basového šelfu 30 / 50 / 70 / 90 Hz.',
    'eq_low_gain': 'LOW GAIN (Violet EQ): zdvih/útlum basů ±9 dB, uprostřed 0 dB.',
    'eq_high_freq': 'HIGH (Violet EQ): kmitočet výškového šelfu 8 / 12 / 16 / 20 kHz.',
    'eq_high_gain': 'HIGH GAIN (Violet EQ): zdvih/útlum výšek ±9 dB, uprostřed 0 dB.',
    'eq_in': 'IN (Violet EQ): zapne ekvalizér.',
    'hfc_threshold': 'THRESHOLD (HF Compressor): práh komprese výšek. Attack, release i ratio jsou pevné; pro celý mix guide radí začít kolem +2 dB. Zisk se nedorovnává.',
    'hfc_xover': 'X-OVER (HF Compressor): od jakého kmitočtu nahoru se komprimuje, start kolem 15 kHz. V režimu LMC funguje jako WET/DRY (poměr paralelní komprese).',
    'hfc_mode': 'IN (HF Compressor): stisk zapne kompresi výšek; podržení 5 s přepne na Stereo LMC – paralelní kompresor přes celé pásmo (svítí modře).',
    'width': 'WIDTH (Stereo Image): zesílí nebo zeslabí jen boční (side) signál – stereo širší / užší.',
    'space': 'SPACE (Stereo Image): zdvih/útlum basů v side signálu. Guide radí +2 až +4 dB, víc už může být extrémní.',
    'si_in': 'IN (Stereo Image): zapne úpravu stereo obrazu.',
    'transformer': 'TRANSFORMER: zařadí výstupní transformátor 600 Ω 1:1 – jemné dobarvení.',
    'insert': 'INSERT: zapne insert pro externí přístroj (svítí bíle). Podržení 2 s = Mid-Side režim (svítí modře).',
    'pre_eq': 'PRE EQ: přesune insert před Violet EQ; v M/S režimu před Stereo Image.',
    'bypass': 'BYPASS: červená = úplný bypass. Podržení 2 s = bypass za INPUT TRIM (vstupní zisk dál platí), svítí bíle.',
    'output_trim': 'OUTPUT TRIM: výstupní zisk ±12 dB, uprostřed 0 dB.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [api527a(), fusion()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
