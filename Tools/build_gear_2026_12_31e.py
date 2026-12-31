# Vlastni kresba panelu + profil (beh 31. 12. 2026, 08:16 UTC = 09:16 Praha): Universal Audio 6176
# (kanalovy pas: elektronkovy predzesilovac 610 + EQ + kompresor 1176LN, 19" 2U).
# Hodnoty VYHRADNE podle manualu "Model 6176 Channel Strip" (Universal Audio, PN 65-40634 Rev 01, (c) 2009),
# s. 1-8 (Front Panel), kopie kmraudio.com/cdn/shop/files/6176_Manual.pdf.
# Manual rika jen: vlevo predzesilovac, uprostred +48V/Power/Join-Split, vpravo kompresor -> kresba orientacni,
# layoutVerified=False. Fotka kresbu necte. Cisla stupnice Gain, Level, Input, Output manual neuvadi -> uklada se poloha.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31e.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_M = 'kmraudio.com/cdn/shop/files/6176_Manual.pdf'
SRC = ('Universal Audio „Model 6176 Channel Strip“ – manuál PN 65-40634 Rev 01 (© 2009 Universal Audio, Inc.), '
       's. 1–8 (Front Panel, položky 1–20), ' + URL_M + ' (čteno 31. 12. 2026)')

SHELF_DB = ['-9 dB', '-6 dB', '-4.5 dB', '-3 dB', '-1.5 dB', '0 dB', '+1.5 dB', '+3 dB', '+4.5 dB', '+6 dB', '+9 dB']   # s. 5
HF = ['4.5 kHz', '7 kHz', '10 kHz']          # s. 4
LF = ['70 Hz', '100 Hz', '200 Hz']           # s. 5
INSEL = ['Mic', 'Line', 'Hi-Z']              # s. 3-4
METER = ['PRE', 'GR', 'COMP']                # s. 6
RATIO = ['BP', '1', '4', '8', '12', '20', 'All']   # s. 7


def ua6176():
    W, H = 2400, 442
    col, ink = (30, 30, 32), (230, 230, 225)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 10), (90, 90, 94))
    text_c(d, (1200, 40), 'UNIVERSAL AUDIO  6176', font(24), ink)
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-135, a1=135); text_c(d, (x, y - r - 30), name.upper(), font(15), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note), group=grp))

    def kn(cid, name, grp, x, y, r, note, mn='', mx=''):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 30), name.upper(), font(15), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx), group=grp))

    def tg(cid, name, grp, x, y, note):
        push(d, x, y, '', ink, w=34, h=60); text_c(d, (x, y + 50), name.upper(), font(14), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=34, h=60))

    P, Q, C = 'Preamp', 'Center', 'Limiter / Compressor'
    # predzesilovac (vlevo)
    kn('gain', 'Gain', P, 220, 170, 55, 'Zisk vstupního stupně, stupňový po 5 dB, doprava = víc (s. 3). Popisky poloh manuál v textu neuvádí – ukládá se poloha.')
    sw('input_select', 'Input Select', P, 400, 170, 40, INSEL, 'Volba vstupu Mic / Line / Hi-Z (s. 3–4).')
    kn('level', 'Level', P, 220, 340, 45, 'Úroveň do výstupního stupně předzesilovače; čísla nejsou dB, obvykle 7–10 (s. 4, 10).')
    tg('pad', '-15 dB Pad', P, 400, 320, 'Útlum mikrofonního vstupu −15 dB, na Line a Hi-Z nepůsobí (s. 4).')
    tg('polarity', 'Polarity', P, 500, 320, 'Otočení fáze: dole = IN ø (pin 2 hot), nahoře = OUT ø (pin 3 hot) (s. 4).')
    sw('hf_freq', 'High Frequency', P, 640, 170, 36, HF, 'Kmitočet horního shelfu 4.5K / 7K / 10K (s. 4).')
    sw('hf_gain', 'High Boost/Cut', P, 640, 330, 40, SHELF_DB, 'Zesílení/útlum horního shelfu −9 až +9 dB (s. 5).')
    sw('lf_freq', 'Low Frequency', P, 820, 170, 36, LF, 'Kmitočet dolního shelfu 70 / 100 / 200 Hz (s. 5).')
    sw('lf_gain', 'Low Boost/Cut', P, 820, 330, 40, SHELF_DB, 'Zesílení/útlum dolního shelfu −9 až +9 dB (s. 5).')
    # stred
    tg('phantom', '+48v', Q, 1060, 200, 'Fantomové napájení 48 V na MIC INPUT, nahoře = ON (s. 5).')
    tg('join_split', 'Join / Split', Q, 1200, 200, 'Nahoře = JOIN (předzesilovač vnitřně do kompresoru), dole = SPLIT (obě části samostatně) (s. 2, 5).')
    d.ellipse((1120, 320, 1140, 340), fill=(120, 60, 160)); text_c(d, (1130, 370), 'POWER', font(14), ink)
    # kompresor (vpravo)
    kn('input', 'Input', C, 1420, 230, 60, 'Vstup do kompresoru = práh, doprava = víc komprese (s. 6). Čísla stupnice manuál neuvádí – ukládá se poloha.')
    kn('attack', 'Attack', C, 1600, 150, 36, '20 µs (FAST) až 800 µs (SLOW), doprava = rychleji; zcela doleva za cvaknutím = poměr 1 (s. 6).', mn='800 µs', mx='20 µs')
    kn('release', 'Release', C, 1600, 330, 36, '50 ms (FAST) až 1100 ms (SLOW), doprava = rychleji (s. 6).', mn='1100 ms', mx='50 ms')
    kn('output', 'Output', C, 1790, 230, 60, 'Výstupní úroveň / vyrovnání zisku, jednotka přibližně na „5“ (s. 7–8). Čísla stupnice manuál neuvádí – ukládá se poloha.')
    sw('ratio', 'Ratio', C, 1960, 170, 40, RATIO, 'BP (bypass), 1, 4, 8, 12, 20, All („all-button“) (s. 7).')
    sw('meter', 'Meter Function', C, 1960, 340, 34, METER, 'Co ukazuje VU měřák: PRE / GR / COMP (s. 6).')
    d.rectangle((2060, 120, 2260, 300), fill=(225, 205, 150), outline=ink, width=2); text_c(d, (2160, 210), 'VU', font(28), (40, 40, 40))
    save(img, 'ua6176.jpg')
    return dict(id='ua.6176', name='Universal Audio 6176', manufacturer='Universal Audio', formFactor='19" 2U', kind='preamp', category='mixing',
                w=W, h=H, image='ua6176.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu 6176, rozmístění orientační (manuál uvádí jen levá strana = předzesilovač, střed = +48V/Power/Join-Split, pravá = kompresor) – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Gain: manuál říká jen „po 5 dB“, popisky poloh (v textu zmínka „-10 nebo -5“ u Level) neuvádí → ukládá se poloha, ne dB.',
                               'Impedance: Mic 500 Ω / 2.0K Ω a Hi-Z 47K / 2.2M Ω – manuál nepojmenovává ovladač, kterým se volí → neukládá se.',
                               'Trimr GR Zero Set (s. 27) nečten; síťový vypínač a měřák se neukládají; přesné pořadí ovladačů zleva doprava manuál neuvádí.'],
                controls=c)


HELP_C = {
    'gain': 'Gain: zisk vstupního stupně předzesilovače, stupňový po 5 dB, doprava = víc. Vyšší Gain s nižším Level = víc barvy a zkreslení, nižší Gain s vyšším Level = čistší zvuk.',
    'input_select': 'Input Select: volí aktivní vstup – Mic (zadní XLR), Line (zadní, cca 13 kΩ) nebo Hi-Z (přední jack pro kytaru/baskytaru). Vždy připoj jen jeden vstup.',
    'level': 'Level: kolik signálu jde do výstupního stupně předzesilovače. Čísla nejsou dB; manuál doporučuje pracovat zhruba mezi 7 a 10.',
    'pad': '-15 dB Pad: útlum mikrofonního vstupu o 15 dB pro hlasité zdroje. Na Line a Hi-Z vstup nepůsobí.',
    'polarity': 'Polarity: otočí fázi. Dole = IN ø (pin 2 hot), nahoře = OUT ø (pin 3 hot).',
    'hf_freq': 'High Frequency: kmitočet horního shelf ekvalizéru – 4.5 kHz, 7 kHz nebo 10 kHz.',
    'hf_gain': 'High Boost/Cut: zesílení nebo útlum horního shelfu −9, −6, −4.5, −3, −1.5, 0, +1.5, +3, +4.5, +6, +9 dB. Na 0 je EQ neutrální.',
    'lf_freq': 'Low Frequency: kmitočet dolního shelf ekvalizéru – 70 Hz, 100 Hz nebo 200 Hz.',
    'lf_gain': 'Low Boost/Cut: zesílení nebo útlum dolního shelfu −9 až +9 dB (stejné kroky jako High). Na 0 je EQ neutrální.',
    'phantom': '+48v: nahoře = ON, pouští 48 V na mikrofonní vstup pro kondenzátorové mikrofony. Jinak nech vypnuté.',
    'join_split': 'Join / Split: nahoře JOIN – předzesilovač jde vnitřně rovnou do kompresoru (zadní Preamp LINE OUT a Limiter LINE IN se odpojí). Dole SPLIT – obě části fungují samostatně s vlastními vstupy a výstupy.',
    'input': 'Input (kompresor): úroveň do limiteru/kompresoru a zároveň práh – čím víc doprava, tím víc komprese.',
    'attack': 'Attack: náběh 20 µs (FAST, doprava) až 800 µs (SLOW, doleva). Úplně doleva za cvaknutí = poměr 1 (bez komprese, signál jde přes zesilovač).',
    'release': 'Release: uvolnění 50 ms (FAST, doprava) až 1100 ms (SLOW, doleva).',
    'output': 'Output: výstupní úroveň a vyrovnání zisku po kompresi. Jednotkový zisk je přibližně na „5“.',
    'ratio': 'Ratio: BP = bypass (kompresor obejitý, ostatní jeho ovladače nepůsobí), 1 = 1:1, 4 a 8 = komprese, 12 a 20 = limiting, All = „všechna tlačítka“ (British mode) jako u 1176 se stisknutými 4 tlačítky – měřák pak „šílí“.',
    'meter': 'Meter Function: co ukazuje VU měřák – PRE (výstup předzesilovače, 0 = +4 dBm), GR (míra stažení) nebo COMP (výstup kompresoru).',
}
HELP = {'ua.6176': {'source': 'Manuál Universal Audio Model 6176 Channel Strip (PN 65-40634 Rev 01, © 2009), s. 1–8 (' + URL_M + ')', 'controls': HELP_C}}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [ua6176()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
