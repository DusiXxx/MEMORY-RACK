# Vlastni kresba panelu + profil (beh 30. 12. 2026, 17:16 Praha): Rupert Neve Designs Portico II Channel (19" 2U)
# Hodnoty VYHRADNE podle textu "Portico II Channel User Guide" (titul "Operations Manual"), rupertneve.com/s/porticoII-manual-print.pdf,
# s. 4, 6, 10-15 (doslovne prectena cast). Kompresorova cast za BLEND (COMP IN, FF/FB, GAIN, ATTACK, RELEASE, FAST, SILK, TEXTURE)
# se doslovne nacist nepodarila -> NENI v profilu, jen v openQuestions (nevymyslet). Revizi ani rok text neuvadi.
# Rozmisteni na panelu neovereno -> layoutVerified=False, jen rucni zadani.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30i.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL = 'rupertneve.com/s/porticoII-manual-print.pdf'
SRC = ('Rupert Neve Designs „Portico II Channel User Guide“ (titul „Operations Manual“, revize ani rok neuvedeny), s. 4, 6, 10–15; ' + URL +
       ' (čteno 30. 12. 2026). Kompresor za BLEND (s. 16–19) nečten doslovně → v profilu chybí.')

GAIN = ['Line'] + [f'{g} dB' for g in range(0, 67, 6)]
LF = ['35 Hz', '60 Hz', '100 Hz', '220 Hz']
HF = ['4.7 kHz', '6.8 kHz', '12 kHz', '25 kHz']


def portico2ch():
    W, H = 2000, 368
    col, ink = (40, 44, 52), (225, 225, 225)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (20, 20, 24), (90, 90, 96))
    text_c(d, (W // 2, 24), 'RUPERT NEVE DESIGNS  PORTICO II  CHANNEL', font(20), ink)
    c = []

    def K(cid, name, x, y, note, lo='', hi='', centre='', grp='', r=30):
        knob_ticks(d, x, y, r, 11, ink); text_c(d, (x, y + r + 22), name, font(13), ink)
        k = knob(cid, name, x, y, r, note, colour='#9a9a9a', minLabel=lo, maxLabel=hi, centreLabel=centre)
        k['group'] = grp; c.append(k)

    def R(cid, name, x, y, opts, note, grp, verified=True, a0=-90, a1=90):
        knob_ticks(d, x, y, 26, len(opts), ink, a0, a1); text_c(d, (x, y + 48), name, font(13), ink)
        k = rotary(cid, name, x, y, 22, opts, note, a0=a0, a1=a1, verified=verified); k['group'] = grp; c.append(k)

    def B(cid, name, x, y, note, grp):
        push(d, x, y, '', ink, w=40, h=26); text_c(d, (x, y + 28), name, font(12), ink)
        c.append(button(cid, name, x, y, note, colour='#d8d8d8', group=grp, w=40, h=26))

    g = 'Mic Pre'
    R('mic_gain', 'MIC GAIN', 140, 130, GAIN, 'MIC GAIN: rotační přepínač zisku – Line (0) a Mic 0 až 66 dB po 6 dB (s. 10). Manuál ho nazývá „12-way“, poloh je ale 13.',
      g, verified=False, a0=-150, a1=150)
    K('trim', 'TRIM', 140, 270, 'TRIM: jemné doladění zisku ±6 dB (s. 10).', '-6 dB', '+6 dB', '0', g)
    B('line', 'LINE', 250, 100, 'LINE: přepne na linkový vstup XLR, MIC GAIN je mimo, TRIM funguje (s. 10–11).', g)
    B('phantom', '+48V', 250, 170, '+48V: fantomové napájení mikrofonního vstupu (s. 10–11).', g)
    B('phase', 'PHASE', 250, 240, 'PHASE: otočení polarity (s. 11).', g)
    B('mute', 'MUTE', 250, 310, 'MUTE: ztlumí kanál (s. 11).', g)
    g = 'Filter'
    K('hpf_freq', 'HPF', 380, 130, 'HIGH PASS FILTER: kmitočet −3 dB bodu 20–250 Hz, 12 dB/okt, Bessel (s. 4, 11).', '20 Hz', '250 Hz', '', g)
    B('hpf_in', 'HPF IN', 380, 250, 'HPF IN: zapne horní propust (s. 11).', g)
    B('sc_hpf', 'S/C HPF', 380, 310, 'S/C HPF: horní propust jen do postranního řetězce kompresoru; má přednost před HPF IN (s. 11).', g)
    g = 'EQ'
    B('all_eq_in', 'ALL EQ IN', 500, 250, 'ALL EQ IN: zapne celý EQ kromě HPF (s. 11).', g)
    B('post_comp', 'POST COMP', 500, 310, 'POST COMP: prohodí pořadí EQ a kompresoru (s. 12).', g)
    K('lf_gain', 'LF', 620, 130, 'LF: zisk ±15 dB, rovně nahoru = 0 (s. 12).', '-15', '+15', '0', g)
    R('lf_freq', 'LF HZ', 620, 260, LF, 'LF HZ: přepínač 35 / 60 / 100 / 220 Hz (s. 4, 12).', g)
    B('lf_in', 'LF IN', 720, 100, 'LF IN: zapne pásmo LF (s. 12).', g)
    B('lf_peak', 'PEAK', 720, 170, 'PEAK (LF): stisknuto = zvon, Q asi 2,5; vypnuto = shelf se strmějším sklonem (s. 12).', g)
    K('lmf_gain', 'LMF', 840, 130, 'LMF: zisk ±15 dB (s. 12).', '-15', '+15', '0', g)
    K('lmf_q', 'Q', 840, 270, 'Q (LMF): šířka pásma 0,7 (vlevo) až 5 (vpravo), střed 2 (s. 12).', '.7', '5', '2', g)
    K('lmf_freq', 'LMF HZ', 960, 130, 'LMF HZ: plynule 70–1400 Hz, střed asi 500 Hz (s. 12).', '70 Hz', '1400 Hz', '500', g)
    B('lmf_hmf_in', 'LMF/HMF IN', 960, 270, 'LMF/HMF IN: zapne obě střední pásma (s. 13).', g)
    K('hmf_gain', 'HMF', 1080, 130, 'HMF: zisk ±15 dB (s. 13).', '-15', '+15', '0', g)
    K('hmf_q', 'Q', 1080, 270, 'Q (HMF): šířka pásma 0,7–5 (s. 4, 13).', '.7', '5', '', g)
    K('hmf_freq', 'HMF HZ', 1200, 130, 'HMF HZ: plynule 0,7–14 kHz, střed asi 5 kHz (s. 13).', '0.7 kHz', '14 kHz', '5k', g)
    K('de_ess', 'DE-ESS', 1200, 270, 'DE-ESS: tlumí hlasité složky v pásmu HMF; úplně vlevo = vypnuto (s. 13). Stupnici manuál neuvádí.', 'OFF', '', '', g)
    K('hf_gain', 'HF', 1320, 130, 'HF: zisk ±15 dB (s. 14).', '-15', '+15', '0', g)
    R('hf_freq', 'HF HZ', 1320, 260, HF, 'HF HZ: přepínač 4,7 / 6,8 / 12 / 25 kHz (s. 4, 15).', g)
    B('hf_in', 'HF IN', 1420, 100, 'HF IN: zapne pásmo HF (s. 14).', g)
    B('hf_peak', 'PEAK', 1420, 170, 'PEAK (HF): stisknuto = zvon, Q asi 2,5; vypnuto = shelf se strmějším sklonem (s. 15).', g)
    g = 'Compressor'
    K('threshold', 'THRESHOLD', 1560, 130, 'THRESHOLD: −30 až +20 dB, úplně vpravo = minimum komprese (s. 15).', '-30', '+20', '', g)
    K('ratio', 'RATIO', 1700, 130, 'RATIO: 1,1:1 až LIMIT (asi 20:1) (s. 15).', '1.1:1', 'LIMIT', '', g)
    K('blend', 'BLEND', 1840, 130, 'BLEND: 0 = nekomprimovaný signál, úplně vpravo = 100 % kompresoru (s. 15–16).', '0', '100%', '', g)
    text_c(d, (1700, 290), 'ATTACK / RELEASE / GAIN / FF-FB / FAST / SILK / TEXTURE – nečteno', font(12), (160, 160, 160))
    save(img, 'portico2ch.jpg')
    return dict(id='rupertneve.portico2.ch', name='Rupert Neve Designs Portico II Channel', manufacturer='Rupert Neve Designs', formFactor='19" 2U',
                kind='preamp', category='mixing', w=W, h=H, image='portico2ch.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle Portico II Channel User Guide, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Kompresor: COMP IN, FF/FB, GAIN (make-up), ATTACK, RELEASE, FAST, SILK / SILK+ a TEXTURE jsou v manuálu za ovladačem BLEND (s. 16–19), '
                               'tu část se nepodařilo přečíst doslovně → v profilu zatím chybí, doplnit z manuálu.',
                               'MIC GAIN: manuál píše „12-way“ switch, ale vyjmenuje Line + Mic 0–66 dB po 6 dB = 13 poloh; LINE je zároveň popsán jako tlačítko (s. 10–11).',
                               'Typ ovladačů MUTE a S/C HPF manuál výslovně neuvádí (bráno jako tlačítka).',
                               'Stupnici DE-ESS manuál neuvádí (jen vypnuto úplně vlevo).',
                               'Rozmístění ovladačů na panelu neověřeno – pošli fotku zepředu. SP LED, GR a výstupní metr ani POWER se neukládají.'],
                controls=c)


HELP_C = {
    'mic_gain': 'MIC GAIN: hrubý zisk mikrofonního předzesilovače po 6 dB (0 až 66 dB), poloha Line = linkový vstup. Tip: nastav tak, aby SP LED svítila zeleně a jen výjimečně červeně.',
    'trim': 'TRIM: jemné doladění zisku ±6 dB, funguje i pro linkový vstup.',
    'line': 'LINE: vybere linkový vstup (XLR Line). MIC GAIN pak nepůsobí, TRIM ano.',
    'phantom': '+48V: fantomové napájení pro kondenzátorové mikrofony.',
    'phase': 'PHASE: otočí polaritu signálu – hodí se při více mikrofonech na jednom zdroji.',
    'mute': 'MUTE: ztlumí celý kanál.',
    'hpf_freq': 'HPF: kmitočet horní propusti 20–250 Hz (12 dB/okt). Ořízne hukot a basy pod nastaveným kmitočtem.',
    'hpf_in': 'HPF IN: zapne horní propust v signálové cestě.',
    'sc_hpf': 'S/C HPF: horní propust nepůsobí na signál, ale jen na postranní řetězec kompresoru – kompresor pak méně reaguje na basy. Má přednost před HPF IN.',
    'all_eq_in': 'ALL EQ IN: hlavní vypínač ekvalizéru (kromě HPF). Tip: rychlé porovnání s EQ a bez.',
    'post_comp': 'POST COMP: dá EQ až za kompresor (jinak je EQ před ním).',
    'lf_gain': 'LF: zdvih / útlum basů ±15 dB, střed = 0.',
    'lf_freq': 'LF HZ: kmitočet basového pásma 35, 60, 100 nebo 220 Hz.',
    'lf_in': 'LF IN: zapne basové pásmo.',
    'lf_peak': 'PEAK (LF): stisknuto = zvonová křivka (Q asi 2,5), vypnuto = shelf.',
    'lmf_gain': 'LMF: zdvih / útlum nižších středů ±15 dB.',
    'lmf_q': 'Q (LMF): šířka pásma 0,7 (široké) až 5 (úzké), střed 2.',
    'lmf_freq': 'LMF HZ: kmitočet nižších středů 70–1400 Hz (střed knobu asi 500 Hz).',
    'lmf_hmf_in': 'LMF/HMF IN: zapne obě střední pásma najednou.',
    'hmf_gain': 'HMF: zdvih / útlum vyšších středů ±15 dB.',
    'hmf_q': 'Q (HMF): šířka pásma 0,7–5.',
    'hmf_freq': 'HMF HZ: kmitočet vyšších středů 0,7–14 kHz (střed knobu asi 5 kHz).',
    'de_ess': 'DE-ESS: de-esser v pásmu HMF – tlumí sykavky a ostré špičky na kmitočtu a šířce HMF. Úplně vlevo = vypnuto.',
    'hf_gain': 'HF: zdvih / útlum výšek ±15 dB.',
    'hf_freq': 'HF HZ: kmitočet výškového pásma 4,7, 6,8, 12 nebo 25 kHz.',
    'hf_in': 'HF IN: zapne výškové pásmo.',
    'hf_peak': 'PEAK (HF): stisknuto = zvonová křivka (Q asi 2,5), vypnuto = shelf.',
    'threshold': 'THRESHOLD: práh kompresoru −30 až +20 dB. Čím víc doleva, tím víc komprese; úplně vpravo skoro žádná.',
    'ratio': 'RATIO: poměr komprese od 1,1:1 (jemně) po LIMIT (asi 20:1).',
    'blend': 'BLEND: paralelní komprese – 0 = jen nekomprimovaný signál, úplně vpravo = 100 % kompresoru.',
}
HELP = {'rupertneve.portico2.ch': {'source': 'Rupert Neve Designs Portico II Channel User Guide, s. 4, 10–15 (' + URL + ')', 'controls': HELP_C}}

DB_PATCH = {'status': 'profil rupertneve.portico2.ch částečně hotový – běh 30. 12. 17:16 (jen ruční zadání, rozmístění neověřené; kompresor bez Attack/Release/Gain/FF-FB/Fast/Silk/Texture)',
            'manual': 'Portico II Channel User Guide, ' + URL,
            'note': '30 ovladačů (předzesilovač, filtr, EQ, Threshold/Ratio/Blend); zbytek kompresoru (s. 16–19) nečten doslovně → doplnit.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [portico2ch()]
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
            if x['id'] == 'rupertneve.portico2.ch':
                x.update(DB_PATCH)
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
