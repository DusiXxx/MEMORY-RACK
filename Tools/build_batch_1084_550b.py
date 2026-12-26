# Vlastni kresby panelu + profily (beh 26. 12. 2026 21:16):
#   AMS Neve 1084 (modul), API 550b (500 series)
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (typ ovladace, poradi poloh
# po otoceni, rozmisteni na panelu, pocet kroku), se NEvymysli: verified=False / uklada se poloha a je to
# v openQuestions. Rozmisteni orientacni -> layoutVerified = False (fotka tyto kresby necte, jen rucni zadani).
#
#   python3 Tools/build_batch_1084_550b.py     # nakresli obrazky, doplni profily a napovedy
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, ticks, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

NEVE_SRC = 'AMS Neve 1073/1084 User Guide Issue 5 (technicalaudio.com/pdf/Neve/Neve_1073_1084_User_Manual_Issue5.pdf), kap. Amplifier Controls – 1084 Module, Specifications'
API_SRC = 'API 550b – manuál / specifikace výrobce (barryrudolph.com/recall/manuals/api550b.pdf)'

def vmodule(W, H, col, ink, title, brand):
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=tuple(max(0, c - 40) for c in col), width=3)
    for y in (40, H - 40):
        d.ellipse((W / 2 - 18, y - 18, W / 2 + 18, y + 18), fill=tuple(max(0, c - 60) for c in col))
        d.ellipse((W / 2 - 8, y - 8, W / 2 + 8, y + 8), fill=(20, 20, 20))
    text_c(d, (W / 2, 100), title, font(54), ink)
    text_c(d, (W / 2, H - 100), brand, font(36), ink)
    return img, d

# ---------------------------------------------------------------------------------- AMS Neve 1084 (modul 45 x 222 mm)
def neve1084():
    W, H = 450, 2300                       # pomer stran priblizne podle rozmeru modulu (45 x 222 mm)
    ink = (240, 240, 240)
    img, d = vmodule(W, H, (96, 110, 128), ink, '1084', 'AMS NEVE')
    c = []
    un = ' Pořadí poloh po otočení manuál neuvádí – ověřit na kusu.'
    def sel(cid, name, y, opts, note, colour='#b3261e'):
        rotary_labels(d, W / 2, y, 50, [o.split(' ')[0] for o in opts], ink, size=20)
        text_c(d, (W / 2, y + 108), name, font(26), ink)
        c.append(rotary(cid, name, W / 2, y, 50, opts, note + un, colour=colour, verified=False))
    def pot(cid, name, y, note, mn, mx):
        knob_ticks(d, W / 2, y, 52, 11, ink)
        text_c(d, (W / 2, y + 92), name, font(26), ink)
        c.append(knob(cid, name, W / 2, y, 52, note, colour='#2a5ea8', style='small', minLabel=mn, maxLabel=mx))
    # zisk
    knob_ticks(d, W / 2, 280, 85, 21, ink, a0=-160, a1=160)
    text_c(d, (W / 2, 400), 'MIC / LINE GAIN', font(26), ink)
    c.append(knob('gain', 'MIC / LINE GAIN', W / 2, 280, 85,
                  'Přepínač zisku po 5 dB: MIC +20 až +80 dB, LINE −10 až +20 dB (Specifications, manuál AMS Neve). '
                  'Úplné pořadí poloh na panelu manuál neuvádí – ukládá se poloha.', colour='#b3261e', a0=-160, a1=160))
    sel('hf_freq', 'HF kHz', 545, ['OFF', '10 kHz', '12 kHz', '16 kHz'], 'Kmitočet výškového shelvingu 10, 12, 16 kHz; OFF podle potisku.')
    pot('hf_gain', 'HF dB', 770, 'Výškový shelving ±16 dB (manuál).', '-16', '+16')
    sel('mid_freq', 'MID kHz', 995, ['OFF', '0.36 kHz', '0.7 kHz', '1.6 kHz', '3.2 kHz', '4.8 kHz', '7.2 kHz'],
        'Střed (peak): 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz; OFF podle potisku (potisk uvádí 0,35).')
    pot('mid_gain', 'MID dB', 1220, 'Střed ±12 dB nebo ±18 dB (manuál neříká, čím se rozsah volí).', '-', '+')
    sel('lf_freq', 'LF Hz', 1445, ['OFF', '35 Hz', '60 Hz', '110 Hz', '220 Hz'], 'Kmitočet basového shelvingu 35, 60, 110, 220 Hz; OFF podle potisku.')
    pot('lf_gain', 'LF dB', 1670, 'Basový shelving ±16 dB (manuál).', '-16', '+16')
    for cid, name, x, opts, note in (('hpf', 'HPF Hz', 120, ['OFF', '45 Hz', '70 Hz', '160 Hz', '360 Hz'], 'Horní propust 18 dB/okt.: 45, 70, 160, 360 Hz; OFF podle potisku.'),
                                     ('lpf', 'LPF kHz', 330, ['OFF', '6 kHz', '8 kHz', '10 kHz', '14 kHz', '18 kHz'], 'Dolní propust 18 dB/okt.: 6, 8, 10, 14, 18 kHz; OFF podle potisku.')):
        rotary_labels(d, x, 1880, 40, [o.split(' ')[0] for o in opts], ink, size=16)
        text_c(d, (x, 1960), name, font(22), ink)
        c.append(rotary(cid, name, x, 1880, 40, opts, note + un, colour='#202020', verified=False))
    for cid, name, x, note in (('hiq', 'HI-Q', 90, 'Přepínatelné „High Q“ středního pásma (manuál).'),
                               ('eql', 'EQL', 225, 'EQL: zapíná / vypíná ekvalizér (manuál).'),
                               ('phase', 'Ø', 360, 'Phase: otočení fáze o 180° na symetrickém výstupu (manuál).')):
        push(d, x, 2080, name, ink)
        c.append(button(cid, name, x, 2080, note, colour='#ff3b2a'))
    save(img, 'neve1084.jpg')
    return dict(id='amsneve.1084', name='AMS Neve 1084', manufacturer='AMS Neve', formFactor='modul 45 × 222 mm (do racku 3U / 5U)', kind='eq',
                category='mixing', w=W, h=H, image='neve1084.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle manuálu AMS Neve, rozmístění orientační – z fotky se nečte.',
                sources=[NEVE_SRC],
                openQuestions=['Manuál nepopisuje rozmístění ovladačů ani soustředné knoby – pošli fotku zepředu.',
                               'Pořadí poloh přepínačů (zisk, HF, MID, LF, HPF, LPF) po otočení neověřeno.',
                               'Manuál neříká, čím se volí rozsah středu ±12 / ±18 dB.',
                               'Výstupní úroveň (Output Level Control) je podle manuálu v racku, ne na modulu – zde chybí.',
                               'Fantom se zapíná na racku 3U / 5U, ne na modulu.'],
                controls=c)

# ---------------------------------------------------------------------------------- API 550b (500 series, 1 slot)
def api550b():
    W, H = 450, 1576
    ink = (235, 235, 235)
    img, d = vmodule(W, H, (70, 74, 80), ink, '550b', 'API')
    c = []
    bands = (('hf', 'HIGH', ['2.5', '5', '7', '10', '12.5', '15', '20'], 'kHz', True),
             ('hmf', 'MID-HIGH', ['0.8', '1.5', '3', '5', '8', '10', '12.5'], 'kHz', False),
             ('lmf', 'LOW-MID', ['75', '150', '180', '240', '500', '700', '1k'], 'Hz', False),
             ('lf', 'LOW', ['30', '40', '50', '100', '200', '300', '400'], 'Hz', True))
    for i, (b, nm, fr, unit, shelf) in enumerate(bands):
        y = 290 + i * 270
        text_c(d, (W / 2, y - 105), nm, font(26), ink)
        knob_ticks(d, 130, y, 46, 9, ink)
        c.append(knob(b + '_gain', nm + ' dB', 130, y, 46,
                      'Krokový zdvih / útlum ±12 dB (manuál API). Počet kroků manuál neuvádí – ukládá se poloha.',
                      colour='#c8c8c8', style='small', minLabel='-12', maxLabel='+12'))
        rotary_labels(d, 320, y, 46, fr, ink, size=17)
        opts = [(f[:-1] + ' kHz') if f.endswith('k') else (f + ' ' + unit) for f in fr]
        c.append(rotary(b + '_freq', nm + ' FREQ', 320, y, 46, opts,
                        'Kmitočet pásma, 7 poloh: ' + ', '.join(opts) + ' (manuál API). Pořadí po otočení neověřeno.',
                        colour='#c8c8c8', verified=False))
        if shelf:
            text_c(d, (W / 2, y + 95), 'PEAK / SHELF', font(18), ink)
            c.append(dict(id=b + '_shape', name=nm + ' PEAK/SHELF', group='', type='selector', options=['PEAK', 'SHELF'], verified=False,
                          note='Páčka peak / shelf jen u pásem Low a High (manuál). Která poloha páčky je která, neověřeno.',
                          x=W / 2, y=y + 95, r=30, draw=dict(kind='vlever', points=[[W / 2 - 30, y + 95], [W / 2 + 30, y + 95]], colour='#e0e0e0')))
    push(d, W / 2, 1360, 'IN', ink)
    c.append(button('eq_in', 'IN', W / 2, 1360, 'Tichý přepínač IN / OUT ekvalizéru (manuál).', colour='#3dff6e'))
    save(img, 'api550b.jpg')
    return dict(id='api.550b', name='API 550b', manufacturer='API', formFactor='500 series, 1 slot', slots500=1, kind='eq', category='mixing',
                w=W, h=H, image='api550b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Hodnoty podle manuálu API, rozmístění orientační – z fotky se nečte.',
                sources=[API_SRC],
                openQuestions=['Manuál neuvádí rozmístění ani to, zda jsou knoby soustředné – pošli fotku zepředu.',
                               'Počet kroků zdvihu / útlumu manuál neuvádí – ukládá se poloha.',
                               'Pořadí kmitočtů po otočení a polohy páček peak / shelf neověřeny.'],
                controls=c)

HELP = {
    'amsneve.1084': {'source': 'manuál AMS Neve 1073/1084, Issue 5', 'controls': {
        'gain': 'Vstupní zisk po 5 dB krocích: pro mikrofon +20 až +80 dB, pro linku −10 až +20 dB. Nastav tak, aby signál nebyl přebuzený; pořadí poloh na panelu ověř na svém kusu.',
        'hf_freq': 'Volba kmitočtu výškového shelvingu: 10, 12 nebo 16 kHz (OFF = pásmo vypnuté podle potisku).',
        'hf_gain': 'Zdvih nebo útlum výšek shelvingem, plynule ±16 dB.',
        'mid_freq': 'Středový kmitočet pásma peak: 0,36 / 0,7 / 1,6 / 3,2 / 4,8 / 7,2 kHz (OFF = pásmo vypnuté podle potisku).',
        'mid_gain': 'Zdvih nebo útlum středu, ±12 dB nebo ±18 dB (podle manuálu). Tip: s HI-Q je pásmo užší – na prezenci.',
        'lf_freq': 'Volba kmitočtu basového shelvingu: 35, 60, 110 nebo 220 Hz (OFF = pásmo vypnuté podle potisku).',
        'lf_gain': 'Zdvih nebo útlum basů shelvingem, plynule ±16 dB.',
        'hpf': 'Horní propust se strmostí 18 dB/okt.: 45, 70, 160 nebo 360 Hz. Ořízne hluk a rachot pod zvoleným kmitočtem.',
        'lpf': 'Dolní propust se strmostí 18 dB/okt.: 6, 8, 10, 14 nebo 18 kHz. Ořízne syčení a ostré výšky nad zvoleným kmitočtem.',
        'hiq': 'High Q: zúží středové pásmo (vyšší Q). Podle Neve určené pro prezenci.',
        'eql': 'EQL: zařadí nebo vyřadí celý ekvalizér – rychlé porovnání s / bez EQ.',
        'phase': 'Otočí fázi o 180° na symetrickém výstupu.'}},
    'api.550b': {'source': 'manuál API 550b', 'controls': {}},
}
for b, nm, fr in (('hf', 'High', '2,5 / 5 / 7 / 10 / 12,5 / 15 / 20 kHz'), ('hmf', 'Mid-High', '0,8 / 1,5 / 3 / 5 / 8 / 10 / 12,5 kHz'),
                  ('lmf', 'Low-Mid', '75 / 150 / 180 / 240 / 500 / 700 Hz / 1 kHz'), ('lf', 'Low', '30 / 40 / 50 / 100 / 200 / 300 / 400 Hz')):
    h = HELP['api.550b']['controls']
    h[b + '_gain'] = f'Zdvih / útlum pásma {nm} v krocích, ±12 dB. API „Proportional Q“: čím větší zdvih nebo útlum, tím užší pásmo.'
    h[b + '_freq'] = f'Kmitočet pásma {nm}, 7 poloh: {fr}.'
    if b in ('hf', 'lf'):
        h[b + '_shape'] = f'Páčka peak / shelf pásma {nm}: zvon (peak) nebo police (shelf). Pásma Low-Mid a Mid-High jsou jen peak.'
HELP['api.550b']['controls']['eq_in'] = 'Tichý přepínač IN / OUT: zařadí nebo vyřadí ekvalizér bez lupnutí – na porovnání s / bez EQ.'

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [neve1084(), api550b()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        miss = [x['id'] for x in p['controls'] if x['id'] not in HELP[p['id']]['controls']]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
