# Vlastni kresba panelu + profil (beh 31. 12. 2026, 18:16 UTC = 19:16 Praha): Tube-Tech LCA 2B
# (dvoukanalovy elektronkovy VCA kompresor + limiter, 19" 2 units).
# Hodnoty VYHRADNE podle manualu LCA 2B (Lydkraft ApS, zapati 150205 / 940530 / 941010 / 150130 JGP), s. 1-3, 7,
# kopie manualsdir.com/manuals/742814/tube-tech-lca-2b-dual-channel-tube-vca-compressor.html,
# overeno proti www.tube-tech.com/lca-2b-dual-channel-tube-vca-compressor/.
# Rozmisteni na panelu manual neuvadi -> kresba orientacni, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31h.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'manualsdir.com/manuals/742814/tube-tech-lca-2b-dual-channel-tube-vca-compressor.html'
URL_W = 'www.tube-tech.com/lca-2b-dual-channel-tube-vca-compressor/'
SRC = ('TUBE-TECH LCA 2B – manuál (Lydkraft ApS, zápatí 150205 / 940530 / 941010 / 150130 JGP), s. 1–3 a 7, kopie ' + URL_M +
       '; ověřeno proti ' + URL_W + ' (čteno 31. 12. 2026)')
ATT_REL = ['Manual', '1', '2', '3', '4', '5', '6']


def lca2b():
    W, H = 2400, 442
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (W // 2, 40), 'TUBE-TECH  LCA 2B', font(22), ink)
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

    for ch, x0 in ((1, 100), (2, 1240)):
        g = 'Channel %d' % ch; p = 'ch%d_' % ch
        text_c(d, (x0 + 60, 90), 'CH %d' % ch, font(16), ink)
        kn(p + 'threshold', 'Threshold', g, x0 + 80, 200, 40, 'Práh kompresoru plynule off až −10 dBu (bod stažení o 1 dB, vztažen k výstupu) (s. 2, 7; web uvádí −20 dBu).', mn='Off', mx='-10 dBu')
        kn(p + 'ratio', 'Ratio', g, x0 + 220, 200, 40, 'Poměr komprese plynule 1,6:1 až 20:1 (s. 2, 7).', mn='1.6:1', mx='20:1')
        kn(p + 'attack', 'Attack', g, x0 + 360, 200, 32, 'Náběh plynule 0,3–70 ms, platí při Att/Rel = Manual (s. 2; s. 3 uvádí 0,3–10 ms, s. 7 0,2–70 ms).', mn='0.3 ms', mx='70 ms')
        kn(p + 'release', 'Release', g, x0 + 480, 200, 32, 'Uvolnění plynule 0,07–2 s, platí při Att/Rel = Manual (s. 2–3; s. 7 uvádí 0,1–2 s).', mn='0.07 s', mx='2 s')
        kn(p + 'gain', 'Gain', g, x0 + 620, 200, 40, 'Výstupní zisk plynule −6 až +10 dB, mezi VCA a výstupním stupněm (s. 2, 7).', mn='-6 dB', mx='+10 dB')
        sw(p + 'att_rel', 'Att/Rel', g, x0 + 80, 350, 26, ATT_REL, 'Manual = podle knobů Attack/Release, 1–6 = předvolby časů (s. 3, 7).')
        kn(p + 'lim_threshold', 'Limiter Threshold', g, x0 + 240, 350, 30, 'Práh limiteru plynule off až 0 dBu; limiter má pevně attack 0,6 ms, release 0,5 s, ratio 20:1 (s. 3, 7).', mn='Off', mx='0 dBu')
        tg(p + 'lim_on', 'Limiter On', g, x0 + 380, 340, 'Limiter zapnut/vypnut; Off limiter vyřadí (s. 3).')
        sw(p + 'link', 'Link', g, x0 + 500, 350, 24, ['Off', 'Link 1', 'Link 2'], 'Propojení kompresorů přes sběrnici 1 nebo 2; Off = samostatně (s. 1–2).')
        tg(p + 'in_out', 'In/Bypass', g, x0 + 620, 340, 'In = kompresor v cestě, Bypass = celý přístroj vyřazen (s. 2).')
        d.rectangle((x0 + 760, 150, x0 + 960, 250), fill=(20, 30, 30), outline=ink, width=2); text_c(d, (x0 + 860, 275), 'GAIN RED.', font(13), ink)
    save(img, 'lca2b.jpg')
    return dict(id='tubetech.lca2b', name='Tube-Tech LCA 2B', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', kind='compressor', category='mixing',
                w=W, h=H, image='lca2b.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu LCA 2B, rozmístění orientační – z fotky se nečte. LED stažení (0–20 dB) a LED limiteru se neukládají.',
                sources=[SRC],
                openQuestions=['Manuál popisuje ovladače jen jednou; že má každý kanál vlastní sadu, plyne ze s. 1 („independent compressor and limiter per channel“). Rozmístění a typ prvků (knob/páčka/tlačítko) neuvedeny – pošli fotku zepředu.',
                               'Threshold kompresoru: s. 2 a 7 „off až −10 dBu“ (uloženo) × web „Off to −20 dBU“. Attack: s. 2 0,3–70 ms (uloženo) × s. 3 0,3–10 ms × s. 7 0,2–70 ms. Release: 0,07 s (s. 2–3, uloženo) × 0,1 s (s. 7). Attack limiteru 0,6 ms (manuál) × 0,8 ms (web).',
                               'Att/Rel: manuál uvádí volbu „Manual“ a „Preset“ s předvolbami 1–6; zda jde o jeden přepínač se 7 polohami (uloženo) nebo dva prvky, neuvedeno. Popisek polohy Off u Link neuveden.'],
                controls=c)


PRESETS = '1 = 1,5 ms / 0,25 s; 2 = 1,5 ms / 0,8 s; 3 = 3 ms / 2,2 s; 4 = 6 ms / 5 s; 5 = 3 ms / 0,5–4 s podle programu; 6 = 1,5 ms / 0,5–4–20 s podle programu'
HELP_C = {}
for ch in (1, 2):
    p = 'ch%d_' % ch; k = ' (kanál %d)' % ch
    HELP_C.update({
        p + 'threshold': 'Threshold' + k + ': práh kompresoru plynule off až −10 dBu (web uvádí −20 dBu). Prahem se rozumí bod stažení o 1 dB, vztažený k výstupní úrovni. Při ratio nad 15:1 a prahu pod −5 dB může kompresor přehánět.',
        p + 'ratio': 'Ratio' + k + ': poměr komprese plynule 1,6:1 až 20:1. Při 2:1 dá nárůst vstupu o 10 dB nárůst výstupu o 5 dB.',
        p + 'attack': 'Attack' + k + ': náběh plynule 0,3–70 ms (manuál uvádí na různých stranách i 0,3–10 a 0,2–70 ms). Působí jen při Att/Rel = Manual.',
        p + 'release': 'Release' + k + ': uvolnění plynule 0,07–2 s (specifikace 0,1–2 s). Působí jen při Att/Rel = Manual.',
        p + 'gain': 'Gain' + k + ': výstupní (dorovnávací) zisk plynule −6 až +10 dB, vyrovná ztrátu hlasitosti při kompresi.',
        p + 'att_rel': 'Att/Rel' + k + ': Manual = časy podle knobů Attack a Release; předvolby attack/release: ' + PRESETS + '.',
        p + 'lim_threshold': 'Limiter Threshold' + k + ': práh limiteru plynule off až 0 dBu. Limiter má pevný attack 0,6 ms, release 0,5 s a ratio 20:1; když pracuje, svítí červená LED.',
        p + 'lim_on': 'Limiter On/Off' + k + ': zapíná limiter; v poloze Off je limiter vyřazen.',
        p + 'link': 'Link' + k + ': propojí kompresory na sběrnici Link 1 nebo Link 2 – oba kanály na Link 1 stahují úplně stejně (stereo). Off = kanál pracuje samostatně.',
        p + 'in_out': 'In/Bypass' + k + ': In zařadí kompresor do cesty; v Bypass je celý přístroj vyřazen.',
    })
HELP = {'tubetech.lca2b': {'source': 'Manuál TUBE-TECH LCA 2B (Lydkraft ApS, 150205/940530/150130), s. 1–3, 7 (' + URL_M + '); ' + URL_W, 'controls': HELP_C}}

DB_NEW = {'id': 'tubetech.lca2b', 'manufacturer': 'Tube-Tech', 'model': 'LCA 2B', 'kind': 'compressor', 'format': '19" 2U',
          'status': 'profil tubetech.lca2b hotový – běh 31. 12. 19:16 (jen ruční zadání, rozmístění neověřené)',
          'manual': 'Manuál LCA 2B (Lydkraft ApS, 150205/940530/150130), kopie ' + URL_M,
          'note': '2 kanály × 10 ovladačů; rozpory Threshold −10 × −20 dBu, Attack, Release (openQuestions).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [lca2b()]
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
