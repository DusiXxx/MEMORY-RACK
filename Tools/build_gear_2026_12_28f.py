# Vlastni kresba panelu + profil (beh 28. 12. 2026, 21:14): Lindell Audio 77X-500 a Rupert Neve Designs Portico II Master Buss Processor
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (rozmisteni, smer stupnic, rozsahy
# bez cisel, poradi poloh prepinacu), se NEvymysli: verified=False + openQuestions; uklada se poloha.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT
from build_pro_panels import knob, rotary, leds, button, knob_ticks, rotary_labels, push, led_row

LIN_SRC = 'Lindell Audio 77X-500 User Manual, 2015-05-02 Rev.1 (popis panelu, Features, Specs); adorama.com/col/productManuals/LN77X500.pdf (čteno 28. 12. 2026)'
RND_SRC = 'Rupert Neve Designs Portico II Master Buss Processor User Guide, p/n 775-00008 Rev-H (s. 8–15 popis a specifikace, s. 17–18 recall sheet); adorama.com/col/productManuals/RNDP2MB.pdf (čteno 28. 12. 2026)'


def btn(c, d, cid, nm, x, y, note, ink, colour='#ff3b2a', label=True, size=22):
    push(d, x, y, '', ink, w=54, h=40)
    if label: text_c(d, (x, y + 40), nm, font(size), ink)
    b = button(cid, nm, x, y, note, colour=colour, group='Switches', w=54, h=40)
    b['verified'] = False
    c.append(b)


def lindell77x():
    W, H = 760, 1334
    col, ink = (28, 28, 30), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 86), width=3)
    text_c(d, (W / 2, 60), '77X-500', font(44), ink)
    text_c(d, (W / 2, H - 50), 'LINDELL AUDIO', font(28), ink)
    c = []
    kn = (('input', 'Input Level', 'Vstupní úroveň – určuje míru komprese (manuál). Číselný rozsah manuál neuvádí.'),
          ('output', 'Output Level', 'Výstupní úroveň / make-up zisk (manuál). Číselný rozsah manuál neuvádí.'),
          ('mix', 'Comp Mix', 'Poměr přímého a komprimovaného signálu – paralelní komprese (manuál). Číselný rozsah manuál neuvádí.'),
          ('trim', 'Output Fine Trim', 'Jemné doladění výstupní úrovně (manuál). Číselný rozsah manuál neuvádí.'),
          ('attack', 'Attack', 'Náběh 20–800 µs (Specs). Který konec stupnice je rychlý, manuál neuvádí.'),
          ('release', 'Release', 'Doběh 50 ms–1,1 s (Specs). Který konec stupnice je rychlý, manuál neuvádí.'))
    for i, (k, nm, note) in enumerate(kn):
        x, y = (200 if i % 2 == 0 else 560), 220 + (i // 2) * 260
        knob_ticks(d, x, y, 70, 11, ink)
        text_c(d, (x, y + 110), nm, font(26), ink)
        c.append(knob(k, nm, x, y, 70, note + ' Ukládá se poloha.', colour='#d0d0d0', verified=False))
    for k, nm, x, opts, note in (('ratio', 'Ratio', 200, ['4:1', '12:1', '100:1'], 'Krokový přepínač poměru: 4:1 (mírná), 12:1 (silná), 100:1 („all-in“) (Features).'),
                                 ('schpf', 'Side Chain HPF', 560, ['OFF', '100 Hz', '200 Hz'], 'Horní propust v sidechainu – tři polohy: vypnuto, 100 Hz, 200 Hz (manuál).')):
        y = 1010
        rotary_labels(d, x, y, 55, opts, ink, size=22)
        text_c(d, (x, y + 95), nm, font(26), ink)
        c.append(rotary(k, nm, x, y, 55, opts, note + ' Pořadí poloh na panelu neověřeno.', colour='#202020', verified=False))
    btn(c, d, 'link', 'LINK', 200, 1185, 'Zapne vnitřní propojení kanálů (manuál: „internal battery link circuit“).', ink, colour='#ffb020')
    btn(c, d, 'compin', 'Comp In', 560, 1185, 'Zapne kompresor; vypnuto = hardwarový bypass (manuál).', ink)
    save(img, 'lindell77x500.jpg')
    return dict(id='lindell.77x500', name='Lindell Audio 77X-500', manufacturer='Lindell Audio', formFactor='500 series, 2 sloty (stereo)', slots500=2,
                kind='compressor', category='mixing', w=W, h=H, image='lindell77x500.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu Lindell Audio, rozmístění orientační – z fotky se nečte.',
                sources=[LIN_SRC],
                openQuestions=['Manuál 77X-500 Rev.1 neuvádí číselné rozsahy Input, Output, Comp Mix a Output Fine Trim – ukládá se poloha.',
                               'Attack 20–800 µs a Release 50 ms–1,1 s (Specs), ale potisk stupnice a směr manuál neuvádí – ukládá se poloha.',
                               'Pořadí poloh Ratio (4:1 / 12:1 / 100:1) a SC HPF (OFF / 100 / 200 Hz) na panelu neověřeno.',
                               'Rozmístění na panelu neověřeno (kresba v manuálu se nepřečetla) – pošli fotku zepředu.',
                               'Profil je pro stereo 77X-500; mono 7X-500 (lindell.7x500) zůstává v plánu – jeho manuál se nečetl.',
                               '20LED GR metr se neukládá – jen ukazatel.'],
                controls=c)


def portico2mbp():
    W, H = 2000, 368
    col, ink = (40, 70, 120), (240, 240, 240)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(20, 40, 70), width=3)
    text_c(d, (120, 40), 'PORTICO II', font(24), ink)
    text_c(d, (120, 330), 'RUPERT NEVE DESIGNS', font(14), ink)
    c = []
    # SFE vlevo
    for k, nm, x, y, note in (('width', 'WIDTH', 90, 140, 'Šířka stereo obrazu (Stereo Field Editor): od mona k širšímu obrazu (s. 13). Číselný rozsah manuál neuvádí.'),
                              ('depth', 'DEPTH', 90, 250, 'Hloubka: úroveň středové (mid) složky (s. 13). Číselný rozsah manuál neuvádí.')):
        knob_ticks(d, x, y, 34, 11, ink)
        text_c(d, (x + 82, y), nm, font(14), ink)
        c.append(knob(k, nm, x, y, 34, note + ' Ukládá se poloha.', colour='#c8c8c8', verified=False))
    for k, nm, x, note in (('width_eq', 'WIDTH EQ', 230, 'Volič EQ pro šířku (pásma HF / HM / LM / LF podle recall sheetu, s. 17; LF s bodem 250 Hz, s. 13).'),
                           ('depth_eq', 'DEPTH EQ', 330, 'Volič EQ pro hloubku (pásma HF / HM / LM / LF podle recall sheetu, s. 17).')):
        knob_ticks(d, x, 140, 30, 5, ink)
        text_c(d, (x, 195), nm, font(14), ink)
        c.append(knob(k, nm, x, 140, 30, note + ' Počet a pořadí poloh manuál jednoznačně neuvádí – ukládá se poloha.', colour='#202020', verified=False))
    btn(c, d, 'sfe_comp', 'SFE→COMP', 280, 270, 'Pošle Mid do kompresoru kanálu A a Side do kanálu B (s. 14).', ink, colour='#ffb020', size=14)
    # dva kanaly
    for ch, x0 in (('a', 430), ('b', 1250)):
        C = ch.upper()
        kn = (('threshold', 'THRESHOLD', 'Práh komprese −30 až +20 dBu (specifikace s. 15); vpravo naplno = minimální / žádná komprese (s. 8).', '-30', '+20'),
              ('ratio', 'RATIO', 'Poměr komprese plynule 1,1:1 až LIMIT (asi 20:1) (s. 8, s. 15).', '1.1:1', 'LIMIT'),
              ('attack', 'ATTACK', 'Náběh 20–75 ms (specifikace s. 15; recall sheet uvádí 20–80 ms), 0,1 ms s FAST.', '', ''),
              ('release', 'RELEASE', 'Doběh 100 ms–2,2 s (specifikace s. 15; recall sheet uvádí 0,1–3,0 s).', '', ''),
              ('gain', 'GAIN', 'Make-up zisk −6 až +20 dB (specifikace s. 15).', '-6', '+20'),
              ('blend', 'BLEND', 'Poměr nekomprimovaného a komprimovaného signálu 0–100 % (s. 8, s. 15).', '0%', '100%'),
              ('texture', 'TEXTURE', 'Míra zabarvení Silk – od téměř žádného po zhruba dvojnásobek původního Portica (s. 12). Číselnou stupnici manuál neuvádí.', '', ''),
              ('limit', 'LIMIT dBu', 'Práh limiteru a soft clipperu; vpravo naplno = limiter vypnutý (s. 12). Číselný rozsah text manuálu neuvádí.', '', ''))
        for i, (k, nm, note, lo, hi) in enumerate(kn):
            x = x0 + i * 95
            knob_ticks(d, x, 130, 34, 11, ink)
            text_c(d, (x, 185), nm, font(13), ink)
            c.append(knob(f'{k}_{ch}', f'{nm} {C}', x, 130, 34, note + ' Ukládá se poloha.', colour='#c8c8c8',
                          minLabel=lo, maxLabel=hi, verified=False))
        sw = (('compin', 'COMP IN', 'Zapne kompresor-limiter; vypnuto = bypass (s. 8, 10).'),
              ('fffb', 'FF/FB', 'Režim detekce: tlačítko ven = Feed Forward, dovnitř = Feed Back (s. 10).'),
              ('schpf', 'S/C 250Hz', 'Horní propust 250 Hz v sidechainu (s. 11, recall sheet).'),
              ('rms', 'RMS', 'Detektor RMS; s PEAK zároveň = kombinace obou (s. 11).'),
              ('peak', 'PEAK', 'Detektor špiček; s RMS zároveň = kombinace obou (s. 11).'))
        for j, (k, nm, note) in enumerate(sw):
            btn(c, d, f'{k}_{ch}', f'{nm} {C}', x0 + j * 95, 270, note, ink, size=13)
        sx = x0 + 5 * 95 + 40
        pts = [[sx, 270], [sx + 60, 270]]
        led_row(d, pts, ['RED', 'BLUE'], ink, size=13)
        text_c(d, (sx + 30, 240), 'SILK', font(14), ink)
        c.append(leds(f'silk_{ch}', f'SILK {C}', ['OFF', 'Silk+ : Red', 'Silk : Blue'], pts, [-1, 0, 1],
                      'Tlačítko SILK: 1. stisk Silk+ (červená), 2. stisk Silk (modrá) (s. 12). Návrat do OFF dalším stiskem manuál výslovně nepopisuje.',
                      '#ff3b2a', verified=False))
    btn(c, d, 'link', 'LINK', 1172, 270, 'Propojí kanál B s A (A řídí); nastavení Silk musí být v obou kanálech stejné (s. 12).', ink, colour='#ffb020', size=13)
    save(img, 'portico2mbp.jpg')
    return dict(id='rupertneve.portico2.mbp', name='Rupert Neve Designs Portico II Master Buss Processor', manufacturer='Rupert Neve Designs',
                formFactor='19" 2U', kind='compressor', category='mastering', w=W, h=H, image='portico2mbp.jpg', profileVersion=1,
                layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu RND Rev-H, rozmístění orientační – z fotky se nečte.',
                sources=[RND_SRC],
                openQuestions=['Manuál si odporuje: ATTACK 20–75 ms (spec.) vs. 20–80 ms (recall sheet), RELEASE 0,1–2,2 s vs. 0,1–3,0 s, RATIO max 20:1 vs. popisek 40:1 – ukládá se poloha.',
                               'LIMIT dBu, TEXTURE, WIDTH, DEPTH: číselnou stupnici text manuálu neuvádí – ukládá se poloha.',
                               'WIDTH EQ a DEPTH EQ: počet a pořadí poloh (HF / HM / LM / LF, případně bez EQ) nejasné – ukládá se poloha.',
                               'Rozmístění ovladačů na panelu neověřeno (kresba na s. 9 se nepřečetla) – pošli fotku zepředu.',
                               'GR metr, výstupní LED metr a POWER se neukládají.'],
                controls=c)


HELP = {
 'lindell.77x500': {'source': 'manuál Lindell Audio 77X-500 Rev.1 (2015-05-02), adorama.com/col/productManuals/LN77X500.pdf', 'controls': {
    'input': 'INPUT LEVEL: vstupní úroveň – čím víc nahoru, tím víc komprese (kompresor typu FET, pevný práh).',
    'output': 'OUTPUT LEVEL (Gain MakeUp): výstupní úroveň – dorovná hlasitost po kompresi.',
    'mix': 'COMP MIX: poměr přímého a komprimovaného signálu – paralelní komprese přímo v přístroji.',
    'trim': 'OUTPUT FINE TRIM: jemné doladění výstupní úrovně, např. pro přesné srovnání s/bez komprese.',
    'attack': 'ATTACK: náběh 20–800 µs – velmi rychlý FET kompresor; delší náběh propustí víc transientů.',
    'release': 'RELEASE: doběh 50 ms–1,1 s – jak rychle se kompresor po špičce vrátí.',
    'ratio': 'RATIO: 4:1 mírná komprese, 12:1 silná, 100:1 „all-in“ (limitace).',
    'schpf': 'SIDE CHAIN HPF: OFF / 100 Hz / 200 Hz – kompresor méně reaguje na basy, méně pumpuje (např. na bus nebo bicí).',
    'link': 'LINK: zapne propojení řízení obou kanálů (stereo vazba).',
    'compin': 'COMP IN: zapne kompresor; vypnuto = hardwarový bypass. Tip: přepínej pro porovnání s/bez.',
 }},
 'rupertneve.portico2.mbp': {'source': 'manuál Rupert Neve Designs Portico II Master Buss Processor, Rev-H, s. 8–15', 'controls': {
    'width': 'WIDTH (Stereo Field Editor): šířka stereo obrazu – od mona k širšímu.',
    'depth': 'DEPTH (Stereo Field Editor): úroveň středové (mid) složky – „hloubka“ obrazu.',
    'width_eq': 'WIDTH EQ: volí, ve kterém pásmu (HF / HM / LM / LF) působí šířka; LF má bod 250 Hz.',
    'depth_eq': 'DEPTH EQ: volí, ve kterém pásmu (HF / HM / LM / LF) působí hloubka.',
    'sfe_comp': 'SFE TO COMP: kompresor pracuje v M/S – Mid jde do kanálu A, Side do kanálu B.',
 }},
}
for ch in ('a', 'b'):
    C = ch.upper()
    HELP['rupertneve.portico2.mbp']['controls'].update({
        f'threshold_{ch}': f'THRESHOLD {C}: práh komprese −30 až +20 dBu. Naplno vpravo = (skoro) žádná komprese.',
        f'ratio_{ch}': f'RATIO {C}: poměr komprese plynule 1,1:1 až LIMIT (asi 20:1).',
        f'attack_{ch}': f'ATTACK {C}: náběh asi 20–75 ms (recall sheet uvádí až 80 ms).',
        f'release_{ch}': f'RELEASE {C}: doběh 100 ms–2,2 s (recall sheet uvádí až 3 s).',
        f'gain_{ch}': f'GAIN {C}: make-up zisk −6 až +20 dB po kompresi.',
        f'blend_{ch}': f'BLEND {C}: paralelní komprese – 0 % jen přímý signál, 100 % jen kompresor.',
        f'texture_{ch}': f'TEXTURE {C}: míra zabarvení Silk (harmonické); funguje se zapnutým SILK.',
        f'limit_{ch}': f'LIMIT dBu {C}: práh limiteru a soft clipperu na výstupu. Naplno vpravo = limiter vypnutý.',
        f'compin_{ch}': f'COMP IN {C}: zapne kompresor-limiter; vypnuto = bypass.',
        f'fffb_{ch}': f'FF/FB {C}: Feed Forward (ven) – moderní, přesnější; Feed Back (dovnitř) – vintage chování.',
        f'schpf_{ch}': f'S/C 250 Hz {C}: horní propust v sidechainu – basy méně stahují kompresi.',
        f'rms_{ch}': f'RMS {C}: detekce podle průměrné hlasitosti; s PEAK zároveň kombinace obou.',
        f'peak_{ch}': f'PEAK {C}: detekce podle špiček; s RMS zároveň kombinace obou.',
        f'silk_{ch}': f'SILK {C}: 1. stisk Silk+ (červená, víc vyšších harmonických), 2. stisk Silk (modrá, spodní pásmo). Míru určuje TEXTURE.',
    })
HELP['rupertneve.portico2.mbp']['controls']['link'] = 'LINK: kanál B řídí kanál A (stereo vazba). Silk musí být v obou kanálech nastavený stejně.'

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [lindell77x(), portico2mbp()]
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
