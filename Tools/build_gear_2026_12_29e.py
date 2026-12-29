# Vlastni kresba panelu + profil (beh 29. 12. 2026, 07:16 UTC):
#   API 529 Stereo Compressor (500 series, 2 sloty) – Operator's Manual V1.5 (Daniel Pfeifer pro API, 2018)
# Hodnoty VYHRADNE podle manualu vyrobce. Co manual nerika (rozmisteni, smer stupnic, ktera poloha
# packy je nahore), se NEvymysli: verified=False + openQuestions; fotka kresbu necte.
# API 525: oficialni brozura br525.pdf neuvadi polohy ani rozsahy -> odlozeno.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, leds, knob_ticks, push

API_SRC = ("API 529 Stereo Compressor – Operator's Manual V1.5 (Automated Processes Inc., napsal Daniel Pfeifer, 2018), "
           's. 2 vlastnosti a formát, s. 3–11 ovladače a metry; kopie dokumentu API na bhphotovideo.com/lit_files/1233875.pdf (čteno 29. 12. 2026)')


def toggle(cid, name, x, y, opts, note):
    return dict(id=cid, name=name, group='Switches', type='selector', options=opts, verified=False, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=[[x, y - 30], [x, y + 30]], colour='#d8d8d8'))


def api529():
    W, H = 760, 1334
    col, ink = (52, 56, 62), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(30, 32, 36), width=3)
    text_c(d, (W / 2, 60), '529', font(50), ink)
    text_c(d, (W / 2, H - 50), 'API', font(36), ink)
    c = []
    S = ' Potenciometr s 31 zarážkami (manuál s. 2). Směr stupnice a potisk manuál neuvádí – ukládá se poloha.'
    kn = (('threshold', 'THRESHOLD', '+10', '-20', 'Práh, kde začíná komprese: +10 dB až −20 dB (manuál s. 3).'),
          ('ratio', 'RATIO', '1.5:1', 'inf:1', 'Poměr komprese nad prahem 1,5:1 až ∞:1 (manuál s. 4).'),
          ('attack', 'ATTACK', '1 ms', '50 ms', 'Náběh 1–50 ms (manuál s. 4).'),
          ('release', 'RELEASE', '0.05 s', '4 s', 'Doběh .05–4 s (manuál s. 4).'),
          ('gain', 'GAIN', '0', '+24', 'Ruční make-up zisk 0 až +24 dB; platí jen při MAKE UP = MANUAL (manuál s. 3–4).'))
    pos = ((200, 230), (560, 230), (200, 500), (560, 500), (380, 760))
    for (cid, nm, mn, mx, note), (x, y) in zip(kn, pos):
        knob_ticks(d, x, y, 66, 11, ink, w=2, L=8)
        text_c(d, (x, y + 100), nm, font(26), ink)
        c.append(knob(cid, nm, x, y, 66, note + S, colour='#2a2a2a', minLabel=mn, maxLabel=mx, verified=False))
    T = ' Páčka (manuál: „toggle“); která poloha je nahoře, manuál neuvádí.'
    for j, (cid, nm, opts, note) in enumerate((
            ('makeup', 'MAKE UP', ['MANUAL', 'AUTO'], 'MANUAL (červená LED) = zisk podle knobu GAIN, AUTO (žlutá LED) = automatický make-up (manuál s. 4).'),
            ('type', 'TYPE', ['NEW', 'OLD'], 'NEW (žlutá LED) = feed-forward, OLD (zelená LED) = feed-back (manuál s. 6).'),
            ('meter', 'METER', ['OUTPUT', 'INPUT'], 'Co ukazuje stereo LED VU metr: OUTPUT (žlutá LED) nebo INPUT (zelená LED) (manuál s. 10).'))):
        x, y = 160 + j * 220, 1000
        text_c(d, (x, y - 62), nm, font(22), ink)
        c.append(toggle(cid, nm, x, y, opts, note + T))
    for j, (cid, nm, opts, cols, note) in enumerate((
            ('knee', 'KNEE', ['HARD', 'MED', 'SOFT'], '#ffd21a', 'Třípolohový přepínač „Cycle“: HARD (červená LED), MEDium (žlutá), SOFT (zelená) (manuál s. 7).'),
            ('thrust', 'THRUST', ['LOUD', 'MED', 'NORM'], '#ffd21a', 'Třípolohový přepínač „Cycle“ filtru před RMS detektorem: LOUD (červená LED), MEDium (žlutá), NORMal (zelená) = bez filtru (manuál s. 8–9).'))):
        x0, y = 110 + j * 300, 1180
        text_c(d, (x0 + 60, y - 60), nm, font(22), ink)
        pts = []
        for k in range(3):
            push(d, x0 + k * 60, y, '', ink, w=34, h=28)
            pts.append([x0 + k * 60, y])
        c.append(leds(cid, nm, opts, pts, [0, 1, 2], note + ' Kliknutím na LED se vybere poloha. Rozmístění LED neověřeno.', cols, verified=False, w=34, h=28))
    push(d, 660, 1180, 'IN', ink, w=56, h=40)
    c.append(leds('out', 'IN/BYP', ['BYP', 'IN'], [[660, 1180]], [-1, 0],
                  'Krátký stisk přepíná IN (zelená LED, kompresor pracuje); podržení přepne BYPass (žlutá LED BYP). Po zapnutí napájení je přístroj v BYPass (manuál s. 10). '
                  'Kliknutím v kresbě se nastaví IN. Rozmístění neověřeno.', '#3bd23b', verified=False, w=56, h=40))
    save(img, 'api529.jpg')
    return dict(id='api.529', name='API 529', manufacturer='API', formFactor='500 series, 2 sloty (stereo)', slots500=2,
                kind='compressor', category='mixing', w=W, h=H, image='api529.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle Operator\'s Manual API 529 V1.5, rozmístění orientační – z fotky se nečte.',
                sources=[API_SRC],
                openQuestions=['Rozmístění ovladačů manuál neuvádí – kresba je orientační; pošli fotku zepředu.',
                               'Směr stupnic a potisk 31 zarážek manuál neuvádí – ukládá se poloha.',
                               'MAKE UP, TYPE, METER: manuál je nazývá „toggle“, ale neříká, která poloha je nahoře.',
                               'THRUST: s. 8 „switched in or out“, s. 9 třípolohový LOUD/MED/NORM; u MEDium text zmiňuje i „LOUD (red LED)“ – nejasné, zda svítí dvě LED.',
                               'LED Threshold (s. 3), stereo VU metr (+18 až −15 dBu) a GR metr (−1,5 až −23 dB) se neukládají.',
                               'Kopie manuálu z bax-shop.nl nešla přečíst – nelze ověřit, že kopie B&H je poslední revize.'],
                controls=c)


HELP = {
 'api.529': {'source': "API 529 Stereo Compressor Operator's Manual V1.5 (2018), s. 3–10 (kopie: bhphotovideo.com/lit_files/1233875.pdf)", 'controls': {
    'threshold': 'THRESHOLD: úroveň, od které kompresor začne stahovat; +10 až −20 dB (31 zarážek pro snadný recall). Při překročení svítí červená LED Threshold.',
    'ratio': 'RATIO: poměr komprese nad prahem 1,5:1 až ∞:1.',
    'attack': 'ATTACK: jak rychle kompresor zareaguje po překročení prahu, 1–50 ms.',
    'release': 'RELEASE: jak rychle se zisk vrátí na jednotkový po poklesu pod práh, 0,05–4 s.',
    'gain': 'GAIN: ruční make-up zisk 0 až +24 dB. Funguje jen, když je MAKE UP na MANUAL.',
    'makeup': 'MAKE UP: MANUAL (červená) = dorovnání hlasitosti knobem GAIN, AUTO (žlutá) = dorovnává se automaticky.',
    'type': 'TYPE: NEW (žlutá) = moderní feed-forward zapojení, OLD (zelená) = klasické feed-back.',
    'knee': 'KNEE: HARD (červená) = komprese nastoupí ostře na prahu, MED (žlutá) = střední, SOFT (zelená) = zaobleně, nenápadně.',
    'thrust': 'THRUST: filtr před detektorem – LOUD (červená) a MED (žlutá) ubírají basům vliv na kompresi, NORM (zelená) = bez filtru.',
    'meter': 'METER: co ukazuje stereo LED VU metr – OUTPUT (žlutá) = výstup, INPUT (zelená) = vstup.',
    'out': 'IN/BYP: krátký stisk = IN (zelená, kompresor pracuje). Podržení = BYPass (žlutá). Po zapnutí napájení je v BYPass.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [api529()]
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
