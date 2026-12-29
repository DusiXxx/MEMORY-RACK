# Vlastni kresba panelu + profil (beh 29. 12. 2026, 17:16 UTC): elysia mpressor (19", 2U, stereo)
# Hodnoty VYHRADNE podle manualu elysia (zdroj v profilu). Co manual nerika (rozmisteni, smer stupnic, typ ovladace),
# se NEvymysli: verified=False + openQuestions; fotka kresby necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29j.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

MP_SRC = ('elysia mpressor – User Manual Version 1.3 (© 2007 elysia GmbH, CE 01.09.2007), s. 6–7 (Controls), s. 8–11 (konektory, Link, Auto Fast, Anti Log, '
          'Niveau Filter, GR Limiter), s. 12–23 (příklady nastavení, stupnice), s. 24 (rozměry 2 U); kopie dokumentu elysia na '
          'cdn.shopify.com/s/files/1/2422/2859/files/manual_mpressor_v1.3.pdf (čteno 29. 12. 2026)')

UN = ' Rozmístění a směr stupnice neověřeny – ukládá se poloha.'
KNOBS = (
 ('threshold', 'Threshold', 'Pracovní bod kompresoru (manuál s. 6); celý rozsah 34 dB (s. 18), na stupnici +16 … −18 dB.', '', ''),
 ('attack', 'Attack', 'Čas, za který kompresor dosáhne 10 dB zeslabení (s. 6); stupnice 0,01–150 ms, minimum 0,01 ms (s. 16).', '0.01 ms', '150 ms'),
 ('release', 'Release', 'Návratová fáze kompresoru (s. 6); nejrychlejší 5 ms (s. 16). Jednotky delších hodnot stupnice nejsou v textu jasné.', '5 ms', ''),
 ('ratio', 'Ratio', 'Poměr komprese, nastavitelné i záporné poměry (s. 6); stupnice −4,0 … 1:X … 10.', '', ''),
 ('eq_gain', 'EQ Gain', 'Niveau Filter: mezi středem a zcela vlevo zvedá basy a ubírá výšky, vpravo naopak (s. 6, s. 11); krajní polohy až 6 dB (s. 23).', 'Lo', 'Hi'),
 ('eq_freq', 'EQ Freq', 'Střední kmitočet Niveau Filtru: 26 Hz – 2,2 kHz, s x10 260 Hz – 22 kHz (s. 7, s. 11).', '26 Hz', '2.2 kHz'),
 ('grl', 'GR Limit', 'Gain Reduction Limiter: omezí řídicí napětí, tj. maximální zeslabení (s. 7, s. 11); stupnice 0–21 dB.', '', ''),
 ('gain', 'Gain', 'Make-up gain (s. 7); stupnice 0–20 dB.', '', ''),
)
BUTTONS = (
 ('sc_ext', 'SC Extern', 'Přepne postranní řetězec na externí vstup (zadní panel) (s. 6, s. 9).'),
 ('autofast', 'Auto Fast', 'Poloautomatika: při rychlých hlasitých impulzech sama zkrátí attack; začíná působit asi od −3 dB (s. 6, s. 10, s. 19).'),
 ('antilog', 'Anti Log', 'Alternativní křivka doběhu – na začátku delší (s. 6, s. 10, s. 20).'),
 ('eq_on', 'On (EQ)', 'Zapne Niveau Filter (s. 6).'),
 ('x10', 'x10', 'Posune rozsah EQ Freq desetkrát nahoru (260 Hz – 22 kHz) (s. 7, s. 11).'),
 ('grl_on', 'On (GRL)', 'Zapne Gain Reduction Limiter (s. 7).'),
)

def mpressor_rack():
    W, H = 2400, 442
    col, ink = (60, 62, 68), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W / 2, 60), 'mpressor', font(34), ink)
    text_c(d, (W / 2, 105), 'elysia', font(22), ink)
    c = []
    for ch, x0, grp, nm_ch in (('l', 150, 'Left', 'Left'), ('r', 1650, 'Right', 'Right')):
        for i, (k, nm, note, mn, mx) in enumerate(KNOBS):
            x = x0 + (i % 4) * 200
            y = 130 if i < 4 else 300
            knob_ticks(d, x, y, 50, 11, ink)
            text_c(d, (x, y + 72), nm, font(18), ink)
            kd = knob(ch + '_' + k, nm, x, y, 50, note + UN, colour='#d0d0d0', minLabel=mn, maxLabel=mx, verified=False)
            kd['group'] = grp
            c.append(kd)
        for j, (k, nm, note) in enumerate(BUTTONS + (('on', nm_ch, 'Zapne kanál; vypnutý = hardwarový bypass, vstup jde přímo na výstup (s. 7).'),)):
            bx = (870 if ch == 'l' else 1410) + (j % 2) * 120
            by = 90 + (j // 2) * 88
            push(d, bx, by, nm, ink, w=44, h=30)
            bd = button(ch + '_' + k, nm, bx, by, note + ' Typ spínače a rozmístění neověřeny.', colour='#ff3b2a', group=grp, w=44, h=30)
            bd['verified'] = False
            c.append(bd)
    push(d, W / 2, 300, 'Link', ink, w=44, h=30)
    bd = button('link', 'Link', W / 2, 300, 'Spojí kanály: levý panel řídí oba (master); EQ a zisk se nespojují (s. 7, s. 9). Typ spínače neověřen.',
                colour='#ff3b2a', group='Left', w=44, h=30)
    bd['verified'] = False
    c.append(bd)
    save(img, 'mpressor_rack.jpg')
    return dict(id='elysia.mpressor.2u', name='elysia mpressor (19")', manufacturer='elysia', formFactor='19" rack, 2U',
                kind='compressor', category='mixing', w=W, h=H, image='mpressor_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia mpressor v1.3 (2007), rozmístění orientační – z fotky se nečte.',
                sources=[MP_SRC],
                openQuestions=['Rozmístění na panelu manuál slovy neuvádí (kresba v textu nejde spolehlivě přečíst) – pořadí orientační; pošli fotku zepředu.',
                               'Směr stupnic Threshold, Ratio, GR Limit a Gain a jednotky delších hodnot Release (za 930 ms) nejsou v textu jednoznačné – ukládá se poloha.',
                               'Fyzický typ spínačů (tlačítko / páčka) manuál neuvádí.',
                               'Manuál s. 23 uvádí „500 kHz“ u příkladu EQ – v rozporu s rozsahem 26 Hz – 22 kHz; nebráno.',
                               'GR metr a GRL LED se neukládají – jen ukazatele. Trimr jasu loga se neukládá. 500 verze: elysia.mpressor500.'],
                controls=c)

HELP = {'elysia.mpressor.2u': {'source': 'manuál elysia mpressor v1.3 (2007), s. 6–23 (kopie cdn.shopify.com/s/files/1/2422/2859/files/manual_mpressor_v1.3.pdf)', 'controls': {}}}
h = HELP['elysia.mpressor.2u']['controls']
for ch, nm in (('l', 'levý kanál (v Link řídí oba)'), ('r', 'pravý kanál')):
    h[ch + '_threshold'] = f'Threshold – {nm}: pracovní bod kompresoru, rozsah celkem 34 dB (stupnice +16 … −18 dB). Níž = víc komprese.'
    h[ch + '_attack'] = f'Attack – {nm}: čas do 10 dB zeslabení, 0,01–150 ms. Pomalejší propustí transienty.'
    h[ch + '_release'] = f'Release – {nm}: jak rychle se kompresor vrací, nejrychlejší 5 ms. S Anti Log se mění tvar doběhu.'
    h[ch + '_ratio'] = f'Ratio – {nm}: poměr komprese; jde nastavit i záporný poměr – hlasitější místa pak zeslabí víc než tišší.'
    h[ch + '_eq_gain'] = f'EQ Gain – {nm}: Niveau Filter, „houpačka“ – od středu doleva víc basů a méně výšek, doprava naopak, až 6 dB. Působí jen se zapnutým On (EQ).'
    h[ch + '_eq_freq'] = f'EQ Freq – {nm}: střední kmitočet Niveau Filtru, 26 Hz – 2,2 kHz; s x10 260 Hz – 22 kHz.'
    h[ch + '_grl'] = f'GR Limit – {nm}: omezí maximální zeslabení (0–21 dB na stupnici) – „druhý threshold“. Působí se zapnutým On (GRL), zásah ukáže GRL LED.'
    h[ch + '_gain'] = f'Gain – {nm}: make-up zisk 0–20 dB, dorovná hlasitost ztracenou kompresí. V Link se nespojuje.'
    h[ch + '_sc_ext'] = f'SC Extern – {nm}: kompresor reaguje na signál z externího sidechain vstupu na zadním panelu.'
    h[ch + '_autofast'] = f'Auto Fast – {nm}: při rychlých hlasitých impulzech sám zkrátí attack (začíná asi od −3 dB zeslabení).'
    h[ch + '_antilog'] = f'Anti Log – {nm}: jiná křivka doběhu – na začátku delší, přirozenější návrat.'
    h[ch + '_eq_on'] = f'On (EQ) – {nm}: zapne Niveau Filter (EQ Gain + EQ Freq).'
    h[ch + '_x10'] = f'x10 – {nm}: vynásobí kmitočet EQ Freq deseti (260 Hz – 22 kHz) – pro práci s výškami.'
    h[ch + '_grl_on'] = f'On (GRL) – {nm}: zapne Gain Reduction Limiter (knob GR Limit).'
    h[ch + '_on'] = f'{"Left" if ch == "l" else "Right"} – {nm}: zapne kanál; vypnutý = hardwarový bypass (vstup rovnou na výstup).'
h['link'] = 'Link: spojí kanály pro stereo – levý panel řídí oba. EQ a Gain zůstávají pro každý kanál zvlášť; GRL LED obou kanálů pak svítí spolu.'

DB = {'id': 'elysia.mpressor', 'manufacturer': 'elysia', 'model': 'mpressor (500 / 19")', 'kind': 'compressor', 'format': '500 / 19" 2U',
      'status': 'profil hotový: 500 (elysia.mpressor500) a 19" 2U verze (elysia.mpressor.2u, běh 29. 12. 17:16) – jen ruční zadání, rozmístění neověřené',
      'manual': '500: fullcompass.com/common/files/62573-Mpressor500UserManual.pdf; 19": cdn.shopify.com/s/files/1/2422/2859/files/manual_mpressor_v1.3.pdf (v1.3, 2007)',
      'note': '19" verze má navíc Niveau Filter (EQ Gain/Freq, x10), SC Extern a Link; THD Boost má jen 500'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [mpressor_rack()]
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
        if any(x['id'] == DB['id'] for x in db['devices']):
            db['devices'] = [DB if x['id'] == DB['id'] else x for x in db['devices']]
        else:
            db['devices'].append(DB)
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        hh = HELP[p['id']]['controls']
        print(p['id'], len(p['controls']), 'bez napovedy:', [x['id'] for x in p['controls'] if x['id'] not in hh])
