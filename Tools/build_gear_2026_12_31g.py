# Vlastni kresba panelu + profil (beh 31. 12. 2026, 14:16 UTC = 15:16 Praha): Tube-Tech CL 2A Dual Opto Compressor
# (dvoukanalovy elektronkovy opticky kompresor, 19" 2 units / 88 mm).
# Hodnoty VYHRADNE podle manualu CL 2A (Lydkraft ApS, zapati 150203 / 981214 / 150130), s. 1-3, 7,
# kopie manualsdir.com/manuals/742813/tube-tech-cl-2a-dual-opto-compressor.html (+ manualmachine.com/tubetech/cl2a/1807595-user-manual),
# overeno proti www.tube-tech.com/cl-2a-dual-opto-compressor/ ("two independent, linkable channels", "VU meters").
# Rozmisteni na panelu manual neuvadi -> kresba orientacni (poradi jako v textu manualu), layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742813/tube-tech-cl-2a-dual-opto-compressor.html'
URL_W = 'www.tube-tech.com/cl-2a-dual-opto-compressor/'
SRC = ('TUBE-TECH CL 2A Dual Opto Compressor – manuál (Lydkraft ApS, zápatí 150203 / 981214 / 150130), s. 1–3 a 7, kopie ' + URL_M +
       ' (a manualmachine.com/tubetech/cl2a/1807595-user-manual); ověřeno proti ' + URL_W + ' (čteno 31. 12. 2026)')


def cl2a():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (W // 2, 40), 'TUBE-TECH  CL 2A', font(22), ink)
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-135, a1=135); text_c(d, (x, y - r - 28), name.upper(), font(14), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note), group=grp))

    def kn(cid, name, grp, x, y, r, note, mn='', mx=''):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 28), name.upper(), font(14), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx), group=grp))

    def tg(cid, name, grp, x, y, note):
        push(d, x, y, '', ink, w=30, h=54); text_c(d, (x, y + 46), name.upper(), font(13), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=30, h=54))

    for ch, x0 in ((1, 120), (2, 1260)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 + 60, 90), 'CH %d' % ch, font(16), ink)
        kn(p + 'gain', 'Gain', g, x0 + 80, 200, 40, 'Výstupní zisk plynule off až +10 dB, za obvodem stažení – neovlivní práh (s. 2).', mn='Off', mx='+10 dB')
        kn(p + 'ratio', 'Ratio', g, x0 + 220, 200, 40, 'Poměr komprese plynule 1,5:1 až 10:1 (s. 2).', mn='1.5:1', mx='10:1')
        kn(p + 'threshold', 'Threshold', g, x0 + 360, 200, 40, 'Práh plynule off až −20 dBu (bod stažení o 1 dB) (s. 2).', mn='Off', mx='-20 dBu')
        kn(p + 'attack', 'Attack', g, x0 + 500, 200, 32, 'Náběh plynule 1–60 ms, platí v poloze Manual (s. 3; spec s. 7 uvádí 3–60 ms).', mn='1 ms', mx='60 ms')
        kn(p + 'release', 'Release', g, x0 + 620, 200, 32, 'Uvolnění plynule 0,06–2 s, platí v poloze Manual (s. 3, 7).', mn='0.06 s', mx='2 s')
        sw(p + 'att_rel', 'Att/Rel', g, x0 + 80, 350, 22, ['Fixed', 'Manual'], 'Fixed = attack 3 ms / release 60 ms, Manual = podle knobů (s. 3).')
        sw(p + 'meter', 'Meter', g, x0 + 220, 350, 22, ['Comp', 'Output'], 'VU ukazuje stažení (Comp, v klidu 0 VU) nebo výstup (0 VU = +4 dBu) (s. 2–3).')
        sw(p + 'link', 'Link', g, x0 + 360, 350, 24, ['Off', 'Link 1', 'Link 2'], 'Propojení kompresorů přes sběrnici 1 nebo 2; Off = samostatně (s. 1, 3).')
        tg(p + 'in_out', 'In/Out', g, x0 + 500, 340, 'Zařadí kompresor do cesty; v poloze Out je celý obejitý (s. 3; web: relé bez lupnutí).')
        d.rectangle((x0 + 720, 130, x0 + 960, 300), fill=(225, 205, 150), outline=ink, width=2); text_c(d, (x0 + 840, 215), 'VU', font(28), (40, 40, 40))
    save(img, 'cl2a.jpg')
    return dict(id='tubetech.cl2a', name='Tube-Tech CL 2A', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', kind='compressor', category='mixing',
                w=W, h=H, image='cl2a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu CL 2A, rozmístění orientační (pořadí podle textu manuálu) – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Manuál popisuje ovladače jen jednou (bez označení kanálu); že má každý ze dvou kanálů vlastní sadu a vlastní VU, plyne ze stránky výrobce („two independent, linkable channels“, „VU meters“) – rozmístění neověřeno, pošli fotku zepředu.',
                               'Attack: s. 3 „1 až 60 ms“ (uloženo) × specifikace s. 7 „3 až 60 ms“. Popisek přepínače Meter: „Comp.“ (s. 3) × „Compression“ (s. 3, 6).',
                               'Link: polohy Off / Link 1 / Link 2 odvozeny z textu s. 3, pořadí a typ prvku neuvedeny; web zmiňuje link pro stereo provoz dvou kanálů. Síťový vypínač a LED manuál neuvádí.'],
                controls=c)


HELP_C = {}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'gain': 'Gain' + k + ': výstupní (dorovnávací) zisk plynule off až +10 dB. Je až za obvodem stažení, takže nemění práh.',
        p + 'ratio': 'Ratio' + k + ': poměr komprese plynule 1,5:1 až 10:1. Při 1,5:1 dá nárůst vstupu o 12 dB nárůst výstupu o 8 dB.',
        p + 'threshold': 'Threshold' + k + ': práh plynule off až −20 dBu. Prahem se rozumí bod, kde se zisk sníží o 1 dB.',
        p + 'attack': 'Attack' + k + ': náběh plynule 1–60 ms (specifikace uvádí 3–60 ms). Působí jen při Att/Rel = Manual.',
        p + 'release': 'Release' + k + ': uvolnění plynule 0,06–2 s. Působí jen při Att/Rel = Manual.',
        p + 'att_rel': 'Att/Rel' + k + ': Fixed = pevný attack 3 ms a release 60 ms; Manual = attack 1–60 ms a release 0,06–2 s podle knobů.',
        p + 'meter': 'Meter' + k + ': Comp = VU ukazuje stažení (v klidu 0 VU), Output = úroveň na výstupu (0 VU = +4 dBu). Manuál radí nechávat na Compression.',
        p + 'link': 'Link' + k + ': propojí kompresory na sběrnici 1 nebo 2 (až 10 kusů, např. pro stereo). Off = kompresor pracuje samostatně.',
        p + 'in_out': 'In/Out' + k + ': zařadí kompresor do signálové cesty; v poloze Out je celý kompresor obejitý.',
    })
HELP = {'tubetech.cl2a': {'source': 'Manuál TUBE-TECH CL 2A (Lydkraft ApS, 150203/981214), s. 1–3, 7 (' + URL_M + '); ' + URL_W, 'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.cl2a', 'manufacturer': 'Tube-Tech', 'model': 'CL 2A', 'kind': 'compressor', 'format': '19" 2U',
          'status': 'profil tubetech.cl2a hotový – běh 31. 12. 15:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál CL 2A (Lydkraft ApS, 150203/981214/150130), kopie ' + URL_M,
          'note': '2 kanály × 9 ovladačů; rozpor Attack 1 × 3 ms, rozdělení ovladačů na kanály podle webu výrobce (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [cl2a()]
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
