# Vlastni kresba panelu + profil (beh 30. 12. 2026, 23:16 UTC = 31. 12. 00:16 Praha): Cranborne Audio 500R8
# (USB rozhrani + sumacni mixer + 8slotovy 500 series rack).
# Hodnoty VYHRADNE podle textu "500R8 User Manual" (© 2024 Cranborne Audio Ltd, soubor 500R8_User_Manual_30_04_24.pdf),
# Front Panel s. 6, s. 12-13, 17-19, 21-27, 38, 42-43; kmraudio.com/cdn/shop/files/500R8_User_Manual_30_04_24.pdf
# Typ ovladacu (knob/prepinac) manual vetsinou neuvadi -> verified=False tam, kde jde o odhad typu.
# Slot Bypass (rozpor: celni panel s. 6 x backplane s. 17, 38), Power, metr a jacky se neukladaji.
# Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30l.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL = 'kmraudio.com/cdn/shop/files/500R8_User_Manual_30_04_24.pdf'
SRC = ('Cranborne Audio 500R8 User Manual (© 2024 Cranborne Audio Ltd), Front Panel s. 6, Getting Started s. 12–13, '
       'slot Source / Chain / Bypass s. 17–19, Summing Mixer s. 21, Aux & Monitor s. 22–24, Monitor Controller s. 25–26, '
       'Talkback s. 27, tipy s. 42–43; ' + URL + ' (čteno 30. 12. 2026)')


def r500r8():
    W, H = 2400, 884
    col, ink = (30, 30, 34), (230, 230, 230)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (14, 14, 16), (110, 110, 120))
    text_c(d, (W // 2, 30), 'CRANBORNE AUDIO  500R8  –  USB INTERFACE / SUMMING MIXER / 500 SERIES RACK', font(22), ink)
    c = []
    for i in range(8):
        s = f's{i + 1}'; x0 = 110 + i * 210; n = f'slot {i + 1}'; grp = f'Slot {i + 1}'
        d.rectangle((x0, 70, x0 + 190, 520), fill=(12, 12, 12), outline=(90, 90, 90), width=2)
        text_c(d, (x0 + 95, 295), f'500 SLOT {i + 1}', font(16), (120, 120, 120))
        cx = x0 + 95
        c.append(dict(rotary(f'{s}_source', 'Source', cx - 45, 580, 18, ['C.A.S.T.', 'ANLG', 'USB'],
                             f'Source: co jde do vstupu modulu – C.A.S.T., ANLG (analog) nebo USB (s. 18; {n}). Typ přepínače manuál neuvádí.',
                             a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (cx - 45, 615), 'SOURCE', font(12), ink)
        push(d, cx + 45, 580, '', ink, w=40, h=30); text_c(d, (cx + 45, 615), 'CHAIN', font(12), ink)
        c.append(button(f'{s}_chain', 'Chain', cx + 45, 580,
                        f'Chain: přebije Source a pošle do slotu výstup předchozího slotu (zleva doprava), řetězy 2, 4 nebo 8 (s. 19; {n}).',
                        colour='#d8d8d8', group=grp, w=40, h=30))
        knob_ticks(d, cx, 690, 30, 11, ink)
        text_c(d, (cx, 740), 'MIX', font(12), ink)
        c.append(dict(knob(f'{s}_mix', 'Mix Level', cx, 690, 30,
                           f'Mix Level: úroveň slotu do sumačního mixu, −∞ až +10 dB (s. 21; {n}).',
                           minLabel='−∞', maxLabel='+10 dB', colour='#303030', verified=True), group=grp))
        knob_ticks(d, cx, 800, 22, 11, ink)
        text_c(d, (cx, 840), 'PAN', font(12), ink)
        c.append(dict(knob(f'{s}_pan', 'Pan', cx, 800, 22,
                           f'Pan: panoráma slotu v sumačním mixu, aretace uprostřed, pan law −4,5 dB (s. 21; {n}).',
                           minLabel='L', maxLabel='R', centreLabel='C', colour='#303030', verified=True), group=grp))
    # monitor sekce vpravo
    gx = 1830; grp = 'Monitor'
    def kn(cid, name, x, y, r, note, lo='', hi='', ctr=''):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y + r + 22), name.upper(), font(12), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=lo, maxLabel=hi, centreLabel=ctr, colour='#303030', verified=True), group=grp))
    def bt(cid, name, x, y, note):
        push(d, x, y, '', ink, w=50, h=34); text_c(d, (x, y + 34), name.upper(), font(12), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=50, h=34))
    kn('aux_blend', 'Aux Blend', gx + 60, 150, 30, 'Aux Blend: poměr Mix (sumační mixer, doleva) × DAW (doprava) pro Aux sběrnici, plynule (s. 22).', 'MIX', 'DAW')
    kn('mon_blend', 'Monitor Blend', gx + 240, 150, 30, 'Monitor Blend: poměr Mix (doleva) × DAW (doprava) pro Monitor sběrnici, plynule (s. 22).', 'MIX', 'DAW')
    bt('aux_daw_sel', 'Aux DAW Select', gx + 60, 250, 'DAW Select (Aux): volba DAW (USB 1/2) nebo DAW 2 (USB 29/30 při 44,1/48 kHz, nebo zadní vstupy DAW 2) pro Aux (s. 23). Typ a počet přepínačů manuál neuvádí výslovně.')
    bt('mon_daw_sel', 'Monitor DAW Select', gx + 240, 250, 'DAW Select (Monitor): volba DAW nebo DAW 2 pro Monitor sběrnici (s. 23).')
    kn('aux_level', 'Aux Level', gx + 60, 380, 36, 'Aux Level: hlavní úroveň Aux sběrnice (Aux sluchátka a zadní Aux výstupy) (s. 24). Rozsah manuál neuvádí.')
    kn('mon_level', 'Monitor Level', gx + 240, 380, 44, 'Monitor Level: hlavní úroveň Monitor sběrnice (reproduktory a Monitor sluchátka) (s. 24). Rozsah manuál neuvádí.')
    kn('tb_level', 'Talkback Level', gx + 60, 520, 26, 'Talkback Level: zisk talkbacku, „30 dB“ rezervy, společný pro všechny cíle (s. 27).')
    bt('talk', 'Talk', gx + 240, 520, 'Talk: krátký stisk = zapnuto (drží), podržení = jen po dobu stisku; ztlumí Aux mix o 12 dB a zapne Dim (s. 27).')
    bt('spkr_ab', 'SPKR A/B', gx + 20, 640, 'SPKR A/B: zapnuto = Monitor do reproduktorů B, vypnuto = A (s. 25).')
    bt('mono', 'Mono', gx + 120, 640, 'Mono: sečte Monitor sběrnici do mona – reproduktory i Monitor sluchátka (s. 26).')
    bt('mute', 'Mute', gx + 220, 640, 'Mute: vypne výstupy Speaker A i B; sluchátek se netýká (s. 26).')
    bt('dim', 'Dim', gx + 320, 640, 'Dim: ztlumí Monitor sběrnici o 12 dB (reproduktory i sluchátka) (s. 26).')
    d.ellipse((gx + 330, 760, gx + 370, 800), fill=(20, 20, 20), outline=(200, 200, 200), width=2)
    text_c(d, (gx + 350, 820), 'POWER', font(12), ink)
    save(img, '500r8_rack.jpg')
    return dict(id='cranborne.500r8', name='Cranborne Audio 500R8', manufacturer='Cranborne Audio', formFactor='19" 4U', kind='other', category='mixing',
                w=W, h=H, image='500r8_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle 500R8 User Manual (© 2024), rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výška 4U (185 mm) je z části manuálu s. 56, která nebyla přečtena doslovně – ověřit.',
                               'Typ ovladačů (otočný / páčka) manuál u Source, Chain, DAW Select ani u knobů výslovně neuvádí; Source uložen jako 3polohový volič.',
                               'Slot Bypass: s. 6 ho řadí na čelní panel, s. 17 a 38 ho umisťují u backplane konektoru slotu → neukládá se.',
                               'Počet přepínačů DAW Select (jeden na Aux a jeden na Monitor) manuál výslovně neuvádí; rozsah Monitor/Aux Level neuveden.',
                               'Rozmístění ovladačů (pořadí, poloha monitor sekce) manuál neuvádí – kresba orientační. Power, LED metr a sluchátkové jacky se neukládají.'],
                controls=c)


HELP_C = {}
for i in range(8):
    s = f's{i + 1}'; n = f'slot {i + 1}'
    HELP_C.update({
        f'{s}_source': f'Source ({n}): co se pošle do vstupu modulu ve slotu – C.A.S.T., ANLG (analogový vstup) nebo USB (signál z DAW).',
        f'{s}_chain': f'Chain ({n}): přebije Source a pošle do tohoto slotu výstup předchozího slotu (vlevo). Takto řetězíš 2, 4 nebo 8 modulů za sebou.',
        f'{s}_mix': f'Mix Level ({n}): kolik signálu ze slotu jde do sumačního mixeru, od −∞ (vypnuto) do +10 dB. Mixer nemá master hlasitost.',
        f'{s}_pan': f'Pan ({n}): umístění slotu v sumačním mixu zleva doprava; uprostřed aretace, pan law −4,5 dB.',
    })
HELP_C.update({
    'aux_blend': 'Aux Blend: míchá pro Aux sběrnici (sluchátka hudebníků) sumační mix (doleva) a přehrávání z DAW (doprava), plynule i cokoli mezi. Na začátek manuál doporučuje 12 hodin.',
    'mon_blend': 'Monitor Blend: totéž pro Monitor sběrnici (reproduktory a tvoje sluchátka) – Mix doleva, DAW doprava. Na začátek 12 hodin.',
    'aux_daw_sel': 'DAW Select (Aux): volí, co je „DAW“ pro Aux – DAW (USB výstupy 1/2) nebo DAW 2 (USB 29/30 při 44,1/48 kHz, případně zadní vstupy DAW 2). Hodí se pro samostatný mix do sluchátek.',
    'mon_daw_sel': 'DAW Select (Monitor): volí DAW (USB 1/2) nebo DAW 2 pro Monitor sběrnici, nezávisle na Aux.',
    'aux_level': 'Aux Level: hlavní hlasitost Aux sběrnice – Aux sluchátka a zadní Aux výstupy. Manuál radí začít kolem 10–11 hodin.',
    'mon_level': 'Monitor Level: hlavní hlasitost reproduktorů a Monitor sluchátek (sluchátka nemají vlastní knob). Je velmi citlivý – jako referenci manuál doporučuje polohu 12 hodin.',
    'tb_level': 'Talkback Level: zisk talkback mikrofonu, rezerva 30 dB, platí pro všechny cíle talkbacku.',
    'talk': 'Talk: krátký stisk talkback zapne natrvalo, podržení jen na dobu stisku (push-to-talk). Při zapnutí se Aux mix ztlumí o 12 dB a zapne se Dim.',
    'spkr_ab': 'SPKR A/B: zapnuto = Monitor jde do reproduktorů B, vypnuto = do reproduktorů A. Tip: rychlé porovnání dvou párů monitorů.',
    'mono': 'Mono: sečte Monitor sběrnici do mona (reproduktory i Monitor sluchátka) – kontrola mono kompatibility.',
    'mute': 'Mute: vypne výstupy Speaker A i B. Sluchátka zůstanou hrát, Talkback a Mono fungují dál.',
    'dim': 'Dim: ztlumí Monitor sběrnici o 12 dB (reproduktory i sluchátka), např. na rychlou domluvu v režii.',
})
HELP = {'cranborne.500r8': {'source': 'Cranborne Audio 500R8 User Manual (© 2024), s. 6, 13, 17–27, 42–43 (' + URL + ')',
                            'controls': HELP_C}}

DB_PATCH = {'status': 'profil cranborne.500r8 hotový – běh 30. 12. 23:16 (jen ruční zadání, rozmístění neověřené)',
            'manual': 'Cranborne Audio 500R8 User Manual (© 2024), ' + URL,
            'note': '44 ovladačů (8 slotů × Source/Chain/Mix/Pan + monitor sekce); Slot Bypass (rozpor čelní panel × backplane) a výška 4U v openQuestions.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [r500r8()]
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
        for x in db['devices']:
            if x['id'] == 'cranborne.500r8':
                x.update(DB_PATCH)
            if x['id'] == 'dangerous.bax':
                x['note'] = (x.get('note', '') + ' Běh 30. 12. 23:16: User Guide rev. 4.0 (duben 2013, vintageking.com/cdn/shop/files/bax-manual-v4.pdf) '
                             'ani Chop Shop PDF neuvádí kmitočty filtrů/shelfů ani rozsah zisku (jen na potisku); Front Panel PDF a Recall Sheet z dangerousmusic.com/bax-eq-downloads bez odkazu → nebráno.').strip()
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
