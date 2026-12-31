# Vlastni kresba panelu + profil (beh 31. 12. 2026, 20:16 UTC = 21:16 Praha):
#   Tube-Tech HLT 2A (stereo elektronkovy shelving EQ + T-filtr + low/high cut, 19" 2 units)
#   Tube-Tech MP 2A  (2kanalovy elektronkovy mikrofonni predzesilovac + DI)
# Hodnoty VYHRADNE podle manualu:
#   HLT 2A: "TUBE-TECH HLT 2A Stereo High- and Low shelving, T-filter & Low- and High cut" (Lydkraft ApS), s. 1-5,
#           kopie r2.gear4music.com/media/37/373655/download_373655.pdf
#   MP 2A:  "TUBE-TECH MP 2A microphone pre-amplifier" (Lydkraft ApS, zapati 130530 / 130815), s. 1-2,
#           kopie manualsdir.com/manuals/742800/tube-tech-mp2a-microphone-preamplifier-and-di.html
# Rozmisteni na panelu manualy neuvadi -> kresby orientacni, layoutVerified=False. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_31i.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL_H = 'r2.gear4music.com/media/37/373655/download_373655.pdf'
SRC_H = ('TUBE-TECH HLT 2A Stereo High- and Low shelving, T-filter & Low- and High cut – manuál (Lydkraft ApS, bez kódu dokumentu), '
         's. 1 (popis), 2–3 (CONTROLS), 5 (SPECIFICATIONS), kopie ' + URL_H + ' (čteno 31. 12. 2026)')
URL_P = 'manualsdir.com/manuals/742800/tube-tech-mp2a-microphone-preamplifier-and-di.html'
SRC_P = ('TUBE-TECH MP 2A microphone pre-amplifier – manuál (Lydkraft ApS, zápatí 130530 / 130815), s. 1 (popis) a s. 2 (CONTROLS), kopie ' +
         URL_P + ' (čteno 31. 12. 2026)')

LOW_CUT = ['Off', '18 Hz', '25 Hz', '40 Hz', '60 Hz', '85 Hz']
LS_F = ['18 Hz', '37 Hz', '80 Hz', '180 Hz', '370 Hz', '800 Hz']
HS_F = ['1 kHz', '2 kHz', '5 kHz', '10 kHz', '15 kHz', '22 kHz']
T_F = ['0.5 kHz', '1 kHz', '2 kHz']
HIGH_CUT = ['12 kHz', '15 kHz', '18 kHz', '20 kHz', '25 kHz', 'Off']


def _panel(W, H, title, sub):
    col, ink = (40, 60, 92), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 30, 46), (120, 130, 150))
    text_c(d, (260, 60), title, font(30), ink)
    text_c(d, (260, 100), sub, font(16), ink)
    return img, d, ink


def hlt2a():
    W, H = 2400, 442
    img, d, ink = _panel(W, H, 'TUBE-TECH', 'HLT 2A  STEREO EQ')
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 36), name.upper(), font(14), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120), group=grp))

    def kn(cid, name, grp, x, y, r, note, mn, mx, ce):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y - r - 36), name.upper(), font(14), ink)
        c.append(dict(knob(cid, name, x, y, r, note, minLabel=mn, maxLabel=mx, centreLabel=ce), group=grp))

    def tg(cid, name, grp, x, y, note):
        push(d, x, y, '', ink, w=30, h=54); text_c(d, (x, y + 46), name.upper(), font(13), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=30, h=54))

    sw('low_cut', 'Low Cut', 'Low', 560, 230, 36, LOW_CUT, 'Low cut 18/25/40/60/85 Hz nebo Off, 6 dB/okt (s. 2, 5).')
    sw('ls_freq', 'Low Shelf Freq', 'Low', 740, 230, 36, LS_F, 'Kmitočet low shelf 18–800 Hz; je to bod, kde je zdvih/útlum 9 dB při max. zisku (s. 2).')
    kn('ls_gain', 'Low Shelf Gain', 'Low', 920, 230, 44, 'Zisk low shelf plynule −12 až +12 dB (s. 2, 5).', '-12 dB', '+12 dB', '0')
    tg('ls_in', 'Low Shelf In', 'Low', 1060, 220, 'LOW SHELVING / OUT: zapíná low shelf; Out = zisk 0 dB (s. 2).')
    sw('t_freq', 'T-Filter Freq', 'T-Filter', 1220, 230, 30, T_F, 'Středový kmitočet T-filtru 0,5 / 1 / 2 kHz (s. 2, 5).')
    kn('t_gain', 'T-Filter', 'T-Filter', 1380, 230, 44, 'T-filtr (houpačka): doprava zdvih výšek a útlum basů, doleva naopak; zdvih +4 dB, útlum −7 dB (s. 1–2, 5).', 'Lows', 'Highs', '0')
    sw('high_cut', 'High Cut', 'T-Filter', 1540, 230, 36, HIGH_CUT, 'High cut 12/15/18/20/25 kHz nebo Off, 6 dB/okt (s. 3, 5).')
    tg('t_hc_in', 'T-Filter/High Cut In', 'T-Filter', 1680, 220, 'T_FILTER HIGH CUT / OUT: zapíná T-filtr a high cut (s. 3).')
    sw('hs_freq', 'High Shelf Freq', 'High', 1840, 230, 36, HS_F, 'Kmitočet high shelf 1–22 kHz; bod 9 dB při max. zisku (s. 2).')
    kn('hs_gain', 'High Shelf Gain', 'High', 2020, 230, 44, 'Zisk high shelf plynule −12 až +12 dB (s. 2, 5).', '-12 dB', '+12 dB', '0')
    tg('hs_in', 'High Shelf In', 'High', 2150, 220, 'HIGH SHELVING / OUT: zapíná high shelf; Out = zisk 0 dB (s. 2).')
    tg('bypass', 'In/Out (Bypass)', 'Bypass', 2260, 220, 'IN / OUT: vyřadí celou filtrovou sekci, zesilovače zůstanou v cestě (s. 1, 3).')
    save(img, 'hlt2a.jpg')
    return dict(id='tubetech.hlt2a', name='Tube-Tech HLT 2A', manufacturer='Tube-Tech (Lydkraft)', formFactor='19" 2U', kind='eq', category='mixing',
                w=W, h=H, image='hlt2a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu HLT 2A, rozmístění orientační – z fotky se nečte.',
                sources=[SRC_H],
                openQuestions=['Manuál popisuje ovladače jen jednou pro stereo přístroj („stereo unit“, kalibrace P1/CH1 a P101/CH2); zda má každý kanál vlastní sadu ovladačů, neuvádí → uložena jedna sada. Pošli fotku zepředu.',
                               'Typ prvků (stupňový přepínač / knob / páčka), pořadí poloh Off u Low Cut a High Cut a rozmístění na panelu manuál neuvádí. T-filtr: zda je potenciometr plynulý, neuvedeno (uložen jako plynulý, střed 0).',
                               'Q, strmost shelfů a LED manuál neuvádí. Kopie manuálu (gear4music) nemá kód dokumentu ani datum.'],
                controls=c)


GAIN_C = ['+20 dB', '+30 dB', '+40 dB', '+50 dB', '+60 dB']          # 10 dB/step (20-60 dB), s. 2
GAIN_F = ['%+d dB' % g if g else '0 dB' for g in range(-10, 12, 2)]    # 2 dB/step (-10 ... +10 dB), s. 2 = 11 poloh
LFC = ['Off', '20 Hz', '40 Hz']
IMP = ['600 Ω', '1200 Ω', '2400 Ω']


def mp2a():
    W, H = 2400, 442
    img, d, ink = _panel(W, H, 'TUBE-TECH', 'MP 2A  MIC PREAMPLIFIER')
    c = []

    def sw(cid, name, grp, x, y, r, opts, note):
        knob_ticks(d, x, y, r, len(opts), ink, a0=-120, a1=120); text_c(d, (x, y - r - 36), name.upper(), font(14), ink)
        c.append(dict(rotary(cid, name, x, y, r, opts, note, a0=-120, a1=120), group=grp))

    for i, x0 in ((1, 540), (2, 1460)):
        g = 'Channel %d' % i; ch = 'ch%d' % i
        text_c(d, (x0 + 400, 410), 'CHANNEL %d' % i, font(16), ink)
        sw(f'{ch}_gain', 'Gain', g, x0 + 60, 230, 46, GAIN_C, f'Kanál {i}: hrubý zisk +20 až +60 dB po 10 dB (s. 2).')
        sw(f'{ch}_gain_fine', 'Fine', g, x0 + 220, 230, 34, GAIN_F, f'Kanál {i}: jemný zisk −10 až +10 dB po 2 dB (s. 2).')
        sw(f'{ch}_lf_cut', 'LF Cut', g, x0 + 360, 230, 30, LFC, f'Kanál {i}: Off, 20 Hz (12 dB/okt), 40 Hz (6 dB/okt), pro mikrofon i DI (s. 1–2).')
        sw(f'{ch}_impedance', 'Impedance', g, x0 + 490, 230, 30, IMP, f'Kanál {i}: vstupní impedance 600 / 1200 / 2400 Ω (s. 1–2).')
        for k, nm, x, note in (('phantom', '+48V', x0 + 610, 'fantomové napájení +48 V (s. 2)'),
                               ('pad', 'Pad', x0 + 700, 'útlum −20 dB před vstupním transformátorem (s. 1–2)'),
                               ('phase', 'Phase', x0 + 790, 'otočení fáze o 180° na mikrofonním vstupu, DI beze změny (s. 2)')):
            push(d, x, 220, '', ink, w=36, h=64); text_c(d, (x, 300), nm.upper(), font(14), ink)
            c.append(button(f'{ch}_{k}', nm, x, 220, f'Kanál {i}: {note}.', colour='#d8d8d8', group=g, w=36, h=64))
    save(img, 'mp2a.jpg')
    return dict(id='tubetech.mp2a', name='Tube-Tech MP 2A', manufacturer='Tube-Tech (Lydkraft)', formFactor='19"', kind='preamp', category='mixing',
                w=W, h=H, image='mp2a.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače a rozsahy podle manuálu MP 2A, rozmístění orientační – z fotky se nečte. LED přebuzení (cca +26 dBu) se neukládá.',
                sources=[SRC_P],
                openQuestions=['Celkový zisk +10 až +70 dB (s. 2) = hrubý +20 až +60 dB po 10 dB a jemný −10 až +10 dB po 2 dB; DI má podle s. 1 rozsah 0 až +60 dB. Tisk „20-60ddB“ na s. 2 je překlep.',
                               'Typ prvků (přepínač/tlačítko), výška v U, síťový vypínač a rozmístění manuál neuvádí. Jak se volí DI (jack/přepínač), neuvedeno → neukládá se. Specifikace v kopii chybí.'],
                controls=c)


HELP_H = {
    'low_cut': 'Low Cut: hornopropustný filtr 18, 25, 40, 60 nebo 85 Hz se strmostí 6 dB/okt, nebo Off. Mírná strmost – odřízne jen rachot pod zvoleným kmitočtem.',
    'ls_freq': 'Low Shelf Freq: kmitočet basového shelfu 18, 37, 80, 180, 370 nebo 800 Hz. Je to kmitočet, kde je zdvih nebo útlum 9 dB při maximálním zisku.',
    'ls_gain': 'Low Shelf Gain: zdvih nebo útlum basů plynule −12 až +12 dB (střed 0). Působí jen při zapnutém Low Shelf In.',
    'ls_in': 'Low Shelf In/Out: zapíná basový shelf; v Out je jeho zisk 0 dB.',
    't_freq': 'T-Filter Freq: středový kmitočet T-filtru 0,5, 1 nebo 2 kHz – kolem něj se „houpačka“ naklání.',
    't_gain': 'T-Filter: houpačka (tilt). Doprava zvedá výšky a zároveň tlumí basy, doleva zvedá basy a tlumí výšky. Zdvih až +4 dB, útlum až −7 dB.',
    'high_cut': 'High Cut: dolnopropustný filtr 12, 15, 18, 20 nebo 25 kHz se strmostí 6 dB/okt, nebo Off. Jemně zjemní nejvyšší výšky.',
    't_hc_in': 'T-Filter/High Cut In/Out: jedním spínačem zapíná T-filtr i High Cut; v Out je zisk 0 dB.',
    'hs_freq': 'High Shelf Freq: kmitočet výškového shelfu 1, 2, 5, 10, 15 nebo 22 kHz (bod 9 dB při maximálním zisku).',
    'hs_gain': 'High Shelf Gain: zdvih nebo útlum výšek plynule −12 až +12 dB (střed 0). Působí jen při zapnutém High Shelf In.',
    'hs_in': 'High Shelf In/Out: zapíná výškový shelf; v Out je jeho zisk 0 dB.',
    'bypass': 'In/Out (Bypass): vyřadí celou filtrovou sekci, elektronkové zesilovače a výstupní stupeň zůstanou v cestě – na porovnání s EQ a bez něj.',
}
HELP_P = {}
for i in (1, 2):
    k = f'Kanál {i} – '
    HELP_P[f'ch{i}_gain'] = k + 'Gain: hrubý zisk +20, +30, +40, +50 nebo +60 dB (po 10 dB). Spolu s Fine dává celkem +10 až +70 dB; kanály se liší méně než o 0,5 dB.'
    HELP_P[f'ch{i}_gain_fine'] = k + 'Fine: jemný zisk −10 až +10 dB po 2 dB, přičítá se k hrubému Gain.'
    HELP_P[f'ch{i}_lf_cut'] = k + 'LF Cut: Off, 20 Hz (12 dB/okt) nebo 40 Hz (6 dB/okt), pro mikrofonní i DI vstup – hodí se při silném hluku nízkých kmitočtů.'
    HELP_P[f'ch{i}_impedance'] = k + 'Impedance: vstupní impedance mikrofonního vstupu 600, 1200 nebo 2400 Ω – mění, jak se mikrofon „zatíží“ a jak zní.'
    HELP_P[f'ch{i}_phantom'] = k + '+48V: zapíná fantomové napájení +48 V pro kondenzátorové mikrofony (přes dva odpory 6,81 kΩ).'
    HELP_P[f'ch{i}_pad'] = k + 'Pad: útlum −20 dB mezi mikrofonem a vstupním transformátorem. Bez Padu snese vstup +6 dBu (40 Hz), s Padem +26 dBu.'
    HELP_P[f'ch{i}_phase'] = k + 'Phase: otočí fázi mikrofonního vstupu o 180°; DI vstup se nemění.'
HELP = {'tubetech.hlt2a': {'source': 'Manuál TUBE-TECH HLT 2A (Lydkraft ApS), s. 1–3, 5 (' + URL_H + ')', 'controls': HELP_H},
        'tubetech.mp2a': {'source': 'Manuál TUBE-TECH MP 2A (Lydkraft ApS, 130530/130815), s. 1–2 (' + URL_P + ')', 'controls': HELP_P}}

DB_NEW = [{'id': 'tubetech.hlt2a', 'manufacturer': 'Tube-Tech', 'model': 'HLT 2A', 'kind': 'eq', 'format': '19" 2U',
           'status': 'profil tubetech.hlt2a hotový – běh 31. 12. 21:16 (jen ruční zadání, rozmístění neověřené)',
           'manual': 'Manuál HLT 2A (Lydkraft ApS), kopie ' + URL_H,
           'note': '12 ovladačů (Low Cut, Low/High Shelf Freq+Gain+In, T-filtr Freq+Gain, High Cut, T/HC In, Bypass); jedna sada pro stereo – rozdělení na kanály neověřeno.'},
          {'id': 'tubetech.mp2a', 'manufacturer': 'Tube-Tech', 'model': 'MP 2A', 'kind': 'preamp', 'format': '19"',
           'status': 'profil tubetech.mp2a hotový – běh 31. 12. 21:16 (jen ruční zadání, rozmístění neověřené)',
           'manual': 'Manuál MP 2A (Lydkraft ApS, 130530/130815), kopie ' + URL_P,
           'note': '2 kanály × 7 ovladačů (Gain, Fine, LF Cut, Impedance, +48V, Pad, Phase); volba DI a výška v U neověřeny.'}]

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [hlt2a(), mp2a()]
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
        nid = {x['id'] for x in DB_NEW}
        db['devices'] = [x for x in db['devices'] if x['id'] not in nid] + DB_NEW
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
