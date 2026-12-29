# Vlastni kresby panelu + profily (beh 29. 12. 2026, 15:16 UTC):
#   elysia karacter (19" verze se sitovym zdrojem, stereo), Heritage Audio 73 JR II (500 series, mono predzesilovac + DI)
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (rozmisteni, potisk stupnic, typ ovladace,
# pocet a poradi poloh), se NEvymysli: verified=False + openQuestions; fotka kresby necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29i.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push
from build_batch_1084_550b import vmodule

KAR_SRC = ('elysia karacter – User Manual Version 1.0 (© 2016 elysia GmbH, CE 01.04.2016), EN s. 4–5 (ovladače), s. 6 (konektory), s. 7 (řídicí napětí Drive/Mix), '
           's. 13 (technické údaje); kopie dokumentu elysia na r2.gear4music.com/media/37/375503/download_375503.pdf (čteno 29. 12. 2026)')
JR_SRC = ('Heritage Audio 73 JR II – Mono Mic/Line Preamp & D.I. 500 Series Module, manuál Rev. 1.0 (August 2022), s. 3 (popis), s. 4 (Getting Started – ovladače), '
          's. 7 (specifikace), s. 8 (Trouble Shooting); kopie dokumentu Heritage Audio na manuals.plus/m/1898cf00cca7e830d0be4bfdfaed6cee4db73c0294032465e7ff2fce07a91d99.pdf (čteno 29. 12. 2026)')

# ---------------------------------------------------------------------------------- elysia karacter (19")
def karacter_rack():
    W, H = 2400, 221
    col, ink = (38, 38, 42), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W / 2, 40), 'karacter', font(34), ink)
    text_c(d, (160, 40), 'elysia', font(22), ink)
    c = []
    knobs = (('drive', 'Drive', 'Celková intenzita saturace / zkreslení / „destrukce“, po směru hodinových ručiček víc (manuál s. 4). '
                                'Stupnice „Warp“ 0–11 (s. 7: 0 V = Warp 0, 5 V = Warp 11).', '0', '11', ''),
             ('color', 'Color', 'Poměr harmonických a kmitočtů; střed = rovně, vlevo víc „dub“, vpravo víc „shred“ (manuál s. 4).', 'dub', 'shred', 'flat'),
             ('gain', 'Gain', 'Výstupní zisk; střed = beze změny, vlevo ubírá, vpravo přidává (manuál s. 4). Rozsah v dB text manuálu neuvádí.', '-', '+', '0'),
             ('mix', 'Mix', 'Poměr suchý / zpracovaný signál: vlevo 100 % dry, vpravo 100 % wet (manuál s. 4, s. 7).', 'dry', 'wet', ''))
    for ch, x0, grp in (('l', 220, 'Left / Mid'), ('r', 1320, 'Right / Side')):
        for i, (k, nm, note, mn, mx, ce) in enumerate(knobs):
            x = x0 + i * 200
            knob_ticks(d, x, 105, 48, 11, ink)
            text_c(d, (x, 172), nm, font(20), ink)
            kd = knob(ch + '_' + k, nm, x, 105, 48, note + ' Typ knobu (plynulý / s aretací) manuál neuvádí – ukládá se poloha.',
                      colour='#d0d0d0', minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False)
            kd['group'] = grp
            c.append(kd)
        for j, (k, nm, note) in enumerate((('fet', 'FET Shred', 'Saturace v kvalitě masteringu (LED nesvítí) / zkreslení inspirované elektronkou (LED svítí) (manuál s. 4).'),
                                           ('turbo', 'Turbo Boost', 'Další „kopanec“ pro opravdu divoké zkreslení – jen v režimu FET Shred (manuál s. 4).'),
                                           ('on', 'On', 'Zapne kanál, nebo přepne na hardwarový bypass (manuál s. 4). V režimu link a M/S přepíná Left On oba kanály (s. 11).'))):
            bx = x0 + 820 + (j % 2) * 110
            by = 75 if j < 2 else 145
            push(d, bx, by, nm, ink, w=50, h=34)
            bd = button(ch + '_' + k, nm, bx, by, note, colour='#ff3b2a', group=grp, w=50, h=34)
            bd['verified'] = False
            c.append(bd)
    for k, nm, x, grp, note in (('link', 'Stereo Link', 1150, 'Left / Mid', 'Spojí oba kanály pro stereo zdroj; levé ovladače a spínače řídí oba kanály (manuál s. 5).'),
                                ('ms', 'M/S Mode', 2250, 'Right / Side', 'Přepne ze stereo na M/S: levé ovladače a spínače zpracují Mid, pravé Side (manuál s. 5).')):
        push(d, x, 145, nm, ink, w=50, h=34)
        bd = button(k, nm, x, 145, note, colour='#ff3b2a', group=grp, w=50, h=34)
        bd['verified'] = False
        c.append(bd)
    save(img, 'karacter_rack.jpg')
    return dict(id='elysia.karacter.1u', name='elysia karacter (19")', manufacturer='elysia', formFactor='19" rack (výšku manuál neuvádí)',
                kind='other', category='mixing', w=W, h=H, image='karacter_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia karacter v1.0 (2016), rozmístění orientační – z fotky se nečte.',
                sources=[KAR_SRC],
                openQuestions=['Výšku v U manuál neuvádí (jen „place it in an appropriate rack“) – kresba má 1U, neověřeno.',
                               'Kresba panelu v manuálu jde z textu přečíst jen neuspořádaně – pořadí knobů a spínačů je orientační; pošli fotku zepředu.',
                               'Potisk stupnice Gain (v kresbě čísla −11 … 11) a Mix (0–100) není v textu přiřazen jednoznačně – ukládá se poloha.',
                               'Typ ovladačů Turbo Boost, Stereo Link a LED u nich manuál neuvádí (LED výslovně jen u FET Shred).',
                               'Vypínač napájení (zadní panel) se neukládá. Profil 500 verze: elysia.karacter.500.'],
                controls=c)

# ---------------------------------------------------------------------------------- Heritage Audio 73 JR II (500)
GAIN = ['%d dB' % g for g in range(30, 81, 5)]     # "5dB Steps From 30 to 80" (s. 4); poloha OFF (s. 8) neni zarazena

def jr2():
    W, H = 450, 2300
    ink = (240, 240, 240)
    img, d = vmodule(W, H, (70, 74, 82), ink, '73 JR II', 'HERITAGE AUDIO')
    c = []
    un = ' Rozmístění neověřeno.'
    rotary_labels(d, W / 2, 330, 90, [g.split(' ')[0] for g in GAIN], ink, a0=-150, a1=150, size=18)
    text_c(d, (W / 2, 470), 'GAIN', font(28), ink)
    c.append(rotary('gain', 'INPUT GAIN', W / 2, 330, 90, GAIN,
                    'Volič zisku po 5 dB od 30 do 80 dB (manuál s. 4). Manuál zmiňuje i polohu „Off“ (s. 8), ale neuvádí, kde na voliči je – v profilu chybí.' + un,
                    colour='#b3261e', a0=-150, a1=150, verified=False))
    knob_ticks(d, W / 2, 1450, 55, 11, ink)
    text_c(d, (W / 2, 1545), 'HPF FREQ', font(24), ink)
    c.append(knob('hpf_freq', 'HIGH PASS FILTER FREQ', W / 2, 1450, 55,
                  'Kmitočet horní propusti. Manuál si odporuje: popis (s. 3) „sweepable from 20 to 220 Hz“, ovládací prvky (s. 4) „−3 dB at 82 Hz“ – ukládá se jen poloha.' + un,
                  colour='#202020', style='small', verified=False))
    knob_ticks(d, W / 2, 1900, 55, 11, ink)
    text_c(d, (W / 2, 1995), 'OUTPUT', font(24), ink)
    c.append(knob('output', 'OUTPUT ATTENUATOR', W / 2, 1900, 55,
                  'Výstupní útlum „from 0 to Infinity“ (manuál s. 4); úplně stažený = ticho (s. 8). Směr stupnice manuál neuvádí slovy – ukládá se poloha.' + un,
                  colour='#202020', style='small', minLabel='∞', maxLabel='0', verified=False))
    for i, (cid, nm, note) in enumerate((
            ('phantom', '+48V', 'Phantom power: zapíná 48 V pro mikrofon (manuál s. 4; s. 8 „red +48 V button“).'),
            ('pad', 'PAD', 'Mic pad: útlum 20 dB před vstupním transformátorem (manuál s. 4).'),
            ('z', '300Ω', 'Mic input impedance: 1200 Ω, stisknuto 300 Ω (manuál s. 4).'),
            ('line', 'LINE', 'Přepne vstup z MIC/D.I. na LINE (manuál s. 4).'),
            ('phase', 'Ø', 'Phase: otočí fázi o 180° (manuál s. 4).'),
            ('hpf', 'HPF', 'Zapíná horní propust (manuál s. 4: „High Pass Filter On Switch“).'))):
        x = 120 + (i % 3) * 105
        y = 640 + (i // 3) * 170 if i < 6 else 0
        push(d, x, y, nm, ink)
        b = button(cid, nm, x, y, note + un, colour='#ff3b2a'); b['verified'] = False
        c.append(b)
    text_c(d, (W / 2, 1100), 'D.I.', font(24), ink)
    d.ellipse((W / 2 - 34, 1140, W / 2 + 34, 1208), fill=(20, 20, 20), outline=(150, 150, 150), width=4)
    save(img, 'heritage_73jr2.jpg')
    return dict(id='heritage.73jr2', name='Heritage Audio 73 JR II', manufacturer='Heritage Audio', formFactor='500 series, 1 slot', kind='preamp',
                category='mixing', w=W, h=H, image='heritage_73jr2.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a hodnoty podle manuálu 73 JR II Rev. 1.0 (2022), rozmístění orientační – z fotky se nečte.',
                sources=[JR_SRC],
                openQuestions=['Manuál (kopie manuals.plus) má panel jen jako číslovaný obrázek – rozmístění a pořadí je orientační; pošli fotku zepředu a ověř proti oficiálnímu PDF heritageaudio.com.',
                               'Volič GAIN: manuál uvádí 30–80 dB po 5 dB a zmiňuje polohu „Off“, ale ne kde je – v profilu jen 30–80 dB.',
                               'HPF FREQ: manuál si odporuje (20–220 Hz plynule × −3 dB na 82 Hz) – ukládá se poloha.',
                               'OUTPUT ATTENUATOR: směr stupnice a potisk neuvedeny; LED manuál nepopisuje.',
                               'D.I. vstup (jack) se neukládá – přepíná automaticky z MIC na DI. Předchozí 73JR (bez II) zatím bez profilu.'],
                controls=c)


HELP = {
 'elysia.karacter.1u': {'source': 'manuál elysia karacter v1.0 (2016), EN s. 4–5 a 7 (kopie r2.gear4music.com/media/37/375503/download_375503.pdf)', 'controls': {}},
 'heritage.73jr2': {'source': 'manuál Heritage Audio 73 JR II Rev. 1.0 (2022), s. 3, 4 a 8 (kopie manuals.plus)', 'controls': {
    'gain': 'INPUT GAIN: zisk předzesilovače po 5 dB od 30 do 80 dB. Manuál zmiňuje i polohu Off – když není slyšet nic, zkontroluj, že na ní volič není.',
    'hpf_freq': 'HPF FREQ: kmitočet horní propusti (ořízne basy pod ním). Manuál uvádí jednou plynule 20–220 Hz, jinde −3 dB na 82 Hz. Působí jen se zapnutým HPF.',
    'output': 'OUTPUT ATTENUATOR: výstupní útlum od 0 (bez útlumu) do nekonečna (ticho). Tip: víc zisku a stažený výstup = víc „barvy“ transformátoru.',
    'phantom': '+48V: zapne fantomové napájení 48 V pro kondenzátorové mikrofony. Pásky a dynamické mikrofony ho nepotřebují.',
    'pad': 'PAD: útlum 20 dB před vstupním transformátorem – pro hlasité zdroje, když zkresluje i na nejmenším zisku.',
    'z': '300Ω: vstupní impedance mikrofonu – nestisknuto 1200 Ω, stisknuto 300 Ω. Mění charakter, hlavně u dynamických a páskových mikrofonů.',
    'line': 'LINE: přepne vstup z mikrofonu / D.I. na linkový vstup (např. pro re-amping nebo průchod linkového signálu).',
    'phase': 'Ø: otočí fázi o 180°. Hodí se při více mikrofonech na jednom zdroji.',
    'hpf': 'HPF: zapíná horní propust; kmitočet se nastaví knobem HPF FREQ.',
 }},
}
kh = HELP['elysia.karacter.1u']['controls']
for ch, nm in (('l', 'levý kanál (v M/S Mid)'), ('r', 'pravý kanál (v M/S Side)')):
    kh[ch + '_drive'] = f'Drive – {nm}: celková intenzita saturace / zkreslení, stupnice Warp 0–11. Doprava víc.'
    kh[ch + '_color'] = f'Color – {nm}: mění vztah harmonických a kmitočtů. Střed = rovně, doleva víc „dub“, doprava víc „shred“.'
    kh[ch + '_gain'] = f'Gain – {nm}: výstupní úroveň. Střed = beze změny, doleva ubírá, doprava přidává. Tip: srovnej hlasitost se suchým signálem.'
    kh[ch + '_mix'] = f'Mix – {nm}: poměr suchého a zpracovaného signálu. Zcela vlevo 100 % dry, zcela vpravo 100 % wet – paralelní saturace.'
    kh[ch + '_fet'] = f'FET Shred – {nm}: LED nesvítí = saturace v kvalitě masteringu, LED svítí = zkreslení inspirované elektronkou.'
    kh[ch + '_turbo'] = f'Turbo Boost – {nm}: přidá „kopanec“ pro opravdu divoké zkreslení. Funguje jen v režimu FET Shred.'
    kh[ch + '_on'] = f'On – {nm}: zapne kanál, vypnutý = hardwarový bypass. V režimu link a M/S přepíná levé On oba kanály.'
kh['ms'] = 'M/S Mode: přepne ze stereo na Mid/Side. Levé ovladače a spínače řídí Mid, pravé Side.'
kh['link'] = 'Stereo Link: spojí kanály pro stereo zdroj – levé ovladače a spínače pak řídí oba kanály.'

DB = [
 {'id': 'elysia.karacter', 'manufacturer': 'elysia', 'model': 'karacter (500 / 19")', 'kind': 'saturation', 'format': '500 / 19"',
  'status': 'profil hotový: 500 (elysia.karacter.500, běh 28. 12. 10:54) a 19" verze (elysia.karacter.1u, běh 29. 12. 15:16) – jen ruční zadání, rozmístění neověřené',
  'manual': '500: images.equipboard.com/uploads/item/manual/35045/elysia-karacter-500-manual.pdf; 19": r2.gear4music.com/media/37/375503/download_375503.pdf (v1.0, 2016)',
  'note': 'profily elysia.karacter.500 a elysia.karacter.1u; výšku 19" verze manuál neuvádí'},
 {'id': 'heritage.73jr', 'manufacturer': 'Heritage Audio', 'model': '73JR / 73 JR II / HA73', 'kind': 'preamp', 'format': '500 / 19"',
  'status': '73 JR II: profil heritage.73jr2 hotový – běh 29. 12. 15:16 (jen ruční zadání, rozmístění neověřené); 73JR (I) a HA73 plán',
  'manual': '73 JR II: manuál Rev. 1.0 (2022), kopie manuals.plus/m/1898cf00cca7e830d0be4bfdfaed6cee4db73c0294032465e7ff2fce07a91d99.pdf',
  'note': 'poloha OFF na voliči zisku a rozsah HPF (rozpor v manuálu) neověřeny; EQ modul = heritage.73eqjr'},
]

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [karacter_rack(), jr2()]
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
        dbi = {x['id'] for x in DB}
        db['devices'] = [x if x['id'] not in dbi else next(y for y in DB if y['id'] == x['id']) for x in db['devices']]
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
