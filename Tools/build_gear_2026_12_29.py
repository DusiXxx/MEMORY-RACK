# Vlastni kresba panelu + profil (beh 28. 12. 2026, 23:16 UTC): Lindell Audio 7X-500 (mono)
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (rozsahy knobu, poradi poloh,
# rozmisteni), se NEvymysli: verified=False + openQuestions; uklada se poloha. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

LIN7_SRC = 'Lindell Audio 7X-500 User Manual, Rev.1 2012-07-05 (popis panelu, Specifications); r2.gear4music.com/media/24/243539/download_243539.pdf (čteno 28. 12. 2026)'


def lindell7x():
    W, H = 380, 1334
    col, ink = (28, 28, 30), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 86), width=3)
    text_c(d, (W / 2, 50), '7X-500', font(40), ink)
    text_c(d, (W / 2, H - 40), 'LINDELL AUDIO', font(24), ink)
    c = []
    kn = (('input', 'Input Level', 190, 230, 'Vstupní úroveň – určuje míru komprese (manuál). Číselný rozsah manuál neuvádí.'),
          ('mix', 'Comp Mix', 190, 690, 'Poměr přímého a komprimovaného signálu – paralelní komprese (manuál). Číselný rozsah manuál neuvádí.'),
          ('output', 'Output Level', 190, 900, 'Výstupní úroveň / Gain MakeUp (manuál). Číselný rozsah manuál neuvádí.'))
    for k, nm, x, y, note in kn:
        knob_ticks(d, x, y, 60, 11, ink)
        text_c(d, (x, y + 95), nm, font(22), ink)
        c.append(knob(k, nm, x, y, 60, note + ' Ukládá se poloha.', colour='#d0d0d0', verified=False))
    for k, nm, x, y, opts, note in (
            ('release', 'Release', 100, 450, ['0,7 s', '80 ms', '50 ms'], 'Doběh – tři polohy: 0,7 s / 80 ms / 50 ms (manuál).'),
            ('attack', 'Attack', 280, 450, ['2 ms', '0,5 ms', '20 µs'], 'Náběh – tři polohy: 2 ms / 0,5 ms / 20 µs (manuál).'),
            ('ratio', 'Ratio', 100, 1110, ['100:1', '12:1', '4:1'], 'Poměr – tři polohy: 100:1 „All In“ / 12:1 / 4:1 (manuál).'),
            ('schpf', 'SC HPF', 280, 1110, ['300 Hz', '100 Hz', 'OFF'], 'Horní propust v sidechainu – tři polohy: 300 Hz / 100 Hz / Off (manuál).')):
        rotary_labels(d, x, y, 40, opts, ink, size=18)
        text_c(d, (x, y + 75), nm, font(22), ink)
        c.append(rotary(k, nm, x, y, 40, opts, note + ' Typ přepínače a pořadí poloh na panelu neověřeno.', colour='#202020', verified=False))
    push(d, 190, 580, '', ink, w=54, h=40)
    text_c(d, (190, 620), 'Comp In', font(20), ink)
    b = button('compin', 'Comp In', 190, 580, 'Zapne kompresor (manuál: „Compressor In“).', colour='#ff3b2a', group='Switches', w=54, h=40)
    b['verified'] = False
    c.append(b)
    save(img, 'lindell7x500.jpg')
    return dict(id='lindell.7x500', name='Lindell Audio 7X-500', manufacturer='Lindell Audio', formFactor='500 series, 1 slot (mono)', slots500=1,
                kind='compressor', category='mixing', w=W, h=H, image='lindell7x500.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Lindell Audio, rozmístění orientační – z fotky se nečte.',
                sources=[LIN7_SRC],
                openQuestions=['Manuál 7X-500 Rev.1 neuvádí číselné rozsahy Input Level, Output Level ani Comp Mix – ukládá se poloha.',
                               'Typ ovladačů Attack, Release, Ratio a SC HPF (páčka / otočný přepínač) a pořadí jejich poloh na panelu manuál výslovně neuvádí – v profilu 3polohové přepínače, ověřit fotkou.',
                               'Popisek „Gain MakeUp“ stojí v manuálu u Output Level – bráno jako jeden ovladač, ověřit fotkou.',
                               'Rozmístění na panelu neověřeno (pořadí podle textu manuálu) – pošli fotku zepředu.',
                               'GR metr (0–20 dB) a Power LED se neukládají – jen ukazatele.',
                               'Neoficiální kopie manuálu (manuals.plus) se s manuálem výrobce rozchází – nebrána.'],
                controls=c)


HELP = {
 'lindell.7x500': {'source': 'manuál Lindell Audio 7X-500 Rev.1 (2012-07-05), r2.gear4music.com/media/24/243539/download_243539.pdf', 'controls': {
    'input': 'INPUT LEVEL: vstupní úroveň – čím víc ho otočíš, tím víc komprese (FET kompresor ve stylu 1176).',
    'output': 'OUTPUT LEVEL (Gain MakeUp): výstupní úroveň – dorovná hlasitost po kompresi.',
    'mix': 'COMP MIX: poměr přímého a komprimovaného signálu – paralelní komprese přímo v modulu.',
    'attack': 'ATTACK: náběh 2 ms / 0,5 ms / 20 µs. Delší náběh propustí víc transientů (úder bicích).',
    'release': 'RELEASE: doběh 0,7 s / 80 ms / 50 ms – jak rychle se kompresor po špičce vrátí.',
    'ratio': 'RATIO: 4:1 mírná komprese, 12:1 silná, 100:1 „All In“ – tvrdé limitování.',
    'schpf': 'SC HPF: horní propust v sidechainu Off / 100 Hz / 300 Hz – kompresor méně reaguje na basy, méně pumpuje.',
    'compin': 'COMP IN: zapne kompresor. Tip: přepínej pro porovnání s kompresí a bez ní.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [lindell7x()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        miss = [x['id'] for x in p['controls'] if x['id'] not in HELP[p['id']]['controls']]
        extra = [k for k in HELP[p['id']]['controls'] if k not in {x['id'] for x in p['controls']}]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss, 'navic:', extra)
