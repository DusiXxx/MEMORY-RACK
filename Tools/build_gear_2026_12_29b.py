# Vlastni kresba panelu + profil (beh 29. 12. 2026, 01:16 UTC): Pultec EQP-1A (Pulse Techniques) a dbx PB-48 (patchbay)
# Hodnoty VYHRADNE podle zdroje vyrobce (zdroj v profilu). Co zdroj nerika (rozmisteni, BANDWIDTH, IN/OUT,
# cisla potisku), se NEvymysli: verified=False + openQuestions; uklada se poloha. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29b.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, rotary, knob_ticks, rotary_labels

PUL_SRC = 'Pulse Techniques – stránka produktu EQP-1A, oddíl Specifications: pulsetechniques.com/products/eqp-1a (čteno 29. 12. 2026)'
PB_SRC = 'dbx PB-48 Patchbay – návod dbx Professional Products, díl 18-2128-B, © 1996 (kopie: ccslightsound.com.au/assets/brochures/DBX-PB48.pdf, čteno 29. 12. 2026)'


def pultec():
    W, H = 2400, 663
    img = Image.new('RGB', (W, H), (120, 128, 132)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 86, 90), width=3)
    rack_holes(d, W, H, (20, 20, 22), (90, 94, 98))
    ink = (18, 18, 20)
    text_c(d, (W / 2, 70), 'PULTEC  PROGRAM EQUALIZER  EQP-1A', font(36), ink)
    c = []
    y = 330
    lf = ['20', '30', '60', '100']
    rotary_labels(d, 1200, y, 70, lf, ink, size=24)
    text_c(d, (1200, y + 130), 'LOW FREQUENCY CPS', font(24), ink)
    c.append(rotary('low_freq', 'LOW FREQUENCY', 1200, y, 70, [f + ' CPS' for f in lf],
                    'Kmitočet dolního šelfu (zdvih i útlum): 20, 30, 60, 100 CPS (Hz) (Pulse Techniques). Pořadí poloh na panelu neověřeno.', verified=False))
    hf = ['3', '4', '5', '8', '10', '12', '16']
    rotary_labels(d, 300, y, 70, hf, ink, size=24)
    text_c(d, (300, y + 130), 'HIGH FREQUENCY KCS', font(24), ink)
    c.append(rotary('high_freq', 'HIGH FREQUENCY', 300, y, 70, [f + ' KCS' for f in hf],
                    'Kmitočet výškového zdvihu (peak): 3, 4, 5, 8, 10, 12, 16 KCS (kHz) (Pulse Techniques). Pořadí poloh na panelu neověřeno.', verified=False))
    af = ['5', '10', '20']
    rotary_labels(d, 2100, y, 70, af, ink, size=24)
    text_c(d, (2100, y + 130), 'ATTEN SEL KCS', font(24), ink)
    c.append(rotary('high_cut_freq', 'ATTEN SEL', 2100, y, 70, [f + ' KCS' for f in af],
                    'Kmitočet výškového útlumu (šelf): 5, 10, 20 KCS (kHz) (Pulse Techniques). Pořadí poloh na panelu neověřeno.', verified=False))
    for cid, nm, x, note, mx in (('high_boost', 'BOOST', 650, 'Výškový zdvih (peak) 0 až 18 dB (Pulse Techniques).', '18 dB'),
                                 ('low_boost', 'BOOST', 950, 'Basový zdvih (šelf) 0 až 13,5 dB (Pulse Techniques).', '13.5 dB'),
                                 ('low_cut', 'ATTEN', 1450, 'Basový útlum (šelf) 0 až 17,5 dB (Pulse Techniques).', '17.5 dB'),
                                 ('high_cut', 'ATTEN', 1800, 'Výškový útlum (šelf) 0 až 16 dB (Pulse Techniques).', '16 dB')):
        knob_ticks(d, x, y, 80, 11, ink, w=3, L=10)
        text_c(d, (x, y + 130), nm, font(28), ink)
        c.append(knob(cid, nm, x, y, 80, note + ' Čísla potisku stupnice zdroj neuvádí – ukládá se poloha.',
                      colour='#1d1d1d', minLabel='0', maxLabel=mx, verified=False))
    save(img, 'pultec_eqp1a.jpg')
    return dict(id='pultec.eqp1a', name='Pultec EQP-1A', manufacturer='Pulse Techniques (Pultec)', formFactor='19" 3U', category='mixing', kind='eq',
                w=W, h=H, image='pultec_eqp1a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle stránky Pulse Techniques, rozmístění orientační – z fotky se nečte.',
                sources=[PUL_SRC],
                openQuestions=['Stránka Pulse Techniques uvádí jen kmitočty a rozsahy v dB, ne čísla potisku stupnic BOOST/ATTEN – ukládá se poloha.',
                               'Ovladač šířky pásma (BANDWIDTH), přepínač IN/OUT a vypínač zdroj Pulse Techniques nepopisuje – v profilu chybí, doplnit z návodu výrobce.',
                               'Rozmístění a pořadí poloh přepínačů neověřeno – pošli fotku zepředu.',
                               'Manuál Manley Enhanced Pultec EQP1-A má jiné rozsahy (jiný výrobce) – nebrán. Pro Warm Audio EQP-WA je samostatný profil.'],
                controls=c)


def pb48():
    W, H = 2400, 221
    img = Image.new('RGB', (W, H), (24, 24, 26)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(70, 70, 74), width=3)
    rack_holes(d, W, H, (6, 6, 6), (90, 90, 94))
    white = (225, 225, 225)
    d.text((86, 92), 'dbx', font=font(34), fill=white)
    d.text((86, 132), 'PB-48', font=font(20), fill=(170, 170, 170))
    x0, x1, n = 300, 2230, 24
    dx = (x1 - x0) / (n - 1)
    topY, botY = 74, 150
    for k in range(n):
        x = x0 + dx * k
        for y in (topY, botY):
            d.ellipse((x - 25, y - 25, x + 25, y + 25), fill=(70, 70, 74))
            d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(8, 8, 8))
        text_c(d, (x, 112), str(k + 1), font(18), (180, 180, 180))
    save(img, 'dbxpb48.jpg')
    return dict(id='dbx.pb48', name='dbx PB-48', manufacturer='dbx', formFactor='patchbay', category='', kind='patchbay',
                w=W, h=H, image='dbxpb48.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba, ne fotografie výrobce. 2 řady po 24 jackách (návod dbx), rozteče orientační.',
                sources=[PB_SRC],
                openQuestions=['Rozteče jacků a číslování na panelu orientační – návod uvádí jen „48 (2 rows of 24)“.',
                               'Návod nepopisuje plnou normalizaci (full-normalled) ani Thru – jen Half-Normalled a De-Normalled.'],
                patchbay=dict(channels=24, topY=topY, bottomY=botY, x0=x0, dx=dx, jackR=25, bottomContinues=False,
                              modes=['HN', 'D'], modeNames=['Half-Normalled (z výroby)', 'De-Normalled'],
                              modeHow='Mění se otočením desky kanálu o 180° uvnitř (bez pájení); pod logem dbx na desce je vidět „N“ nebo „D“. Žádný přepínač vpředu.',
                              topLabel='horní řada 1–24 (obvykle výstupy zařízení)', bottomLabel='dolní řada 1–24 (obvykle vstupy zařízení)',
                              note='Half-Normalled: zástrčka v horním předním jacku signál jen odbočí, zástrčka v dolním spojení přeruší. De-Normalled: každý přední jack vede jen na svůj zadní (návod dbx).'),
                controls=[])


HELP = {
 'pultec.eqp1a': {'source': 'Pulse Techniques, pulsetechniques.com/products/eqp-1a (Specifications)', 'controls': {
    'low_freq': 'LOW FREQUENCY: kmitočet dolního šelfu 20 / 30 / 60 / 100 CPS (Hz). Platí pro BOOST i ATTEN basů zároveň.',
    'low_boost': 'LOW BOOST: zdvih basů (šelf) 0 až 13,5 dB na zvoleném kmitočtu.',
    'low_cut': 'LOW ATTEN: útlum basů (šelf) 0 až 17,5 dB na stejném kmitočtu. Tip: zdvih i útlum naráz = známý „Pultec trik“ (Pulse Techniques).',
    'high_freq': 'HIGH FREQUENCY: kmitočet výškového zdvihu (peak) 3 / 4 / 5 / 8 / 10 / 12 / 16 KCS (kHz).',
    'high_boost': 'HIGH BOOST: zdvih výšek (peak) 0 až 18 dB na zvoleném kmitočtu.',
    'high_cut_freq': 'ATTEN SEL: kmitočet výškového útlumu (šelf) 5 / 10 / 20 KCS (kHz).',
    'high_cut': 'HIGH ATTEN: útlum výšek (šelf) 0 až 16 dB od zvoleného kmitočtu.',
 }},
}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [pultec(), pb48()]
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
