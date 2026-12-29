# Vlastni kresba panelu + profil (beh 29. 12. 2026, 19:16 UTC): elysia museq (19", 2U, stereo EQ)
# Hodnoty VYHRADNE podle manualu elysia museq (zdroj v profilu). Co manual nerika (rozmisteni, smer stupnic, poradi zarazek,
# typ spinacu), se NEvymysli: verified=False + openQuestions; fotka kresby necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29k.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push

MQ_SRC = ('elysia museq – User Manual (© 2009 elysia GmbH, CE prohlášení Nettetal 01.07.2009; číslo verze neuvedeno), s. 6 (Controls), '
          's. 8 (konektory, Brightness trimmer), s. 9 (LED), s. 10–13 (Reference: Low/High, Bottom/Middle/Top, Warm), s. 14 (Technical Data, 2 U); '
          'kopie dokumentu elysia na barryrudolph.com/recall/manuals/elysiamuseq.pdf (čteno 29. 12. 2026)')

UN = ' Manuál: každý potenciometr má 23 kroků (s. 6); pořadí hodnot na stupnici a rozmístění neověřeny – ukládá se poloha.'
# (klic, nazev pasma, gain popis, freq min, freq max, freq popis, spinac 1 (klic, nazev, popis))
BANDS = (
 ('low', 'Low', 'Low Shelf: zdvih až 15 dB, s Cut Gain útlum až 15 dB; v režimu Low Cut nastavuje míru rezonance (s. 10–11).',
  '9 Hz', '200 Hz', 'Kmitočet Low Shelf / Low Cut, 9–200 Hz (s. 10).',
  ('low_cut', 'Low Cut', 'Přepne Low Shelf na Low Cut s rezonanční špičkou; LED svítí = Low Cut (s. 9, s. 11).')),
 ('bottom', 'Bottom', 'Parametrický peak filtr: zdvih nebo s Cut Gain útlum až 15 dB (s. 11).',
  '18 Hz', '400 Hz', 'Kmitočet parametrického peak filtru, 18–400 Hz (s. 11).',
  ('narrow_q', 'Narrow Q', 'Přepne Q z nízkého (široká křivka, Q 0,5) na vysoké (úzká, Q 1,3); LED svítí = vysoké Q (s. 9, s. 11, s. 14).')),
 ('middle', 'Middle', 'Parametrický peak filtr: zdvih nebo s Cut Gain útlum až 15 dB (s. 12).',
  '150 Hz', '3.5 kHz', 'Kmitočet parametrického peak filtru, 150 Hz – 3,5 kHz (s. 12).',
  ('narrow_q', 'Narrow Q', 'Přepne Q z nízkého (široká křivka) na vysoké (úzká); LED svítí = vysoké Q (s. 9, s. 12).')),
 ('top', 'Top', 'Parametrický peak filtr: zdvih nebo s Cut Gain útlum až 15 dB (s. 12).',
  '700 Hz', '16 kHz', 'Kmitočet parametrického peak filtru, 700 Hz – 16 kHz (s. 12).',
  ('narrow_q', 'Narrow Q', 'Přepne Q z nízkého (široká křivka) na vysoké (úzká); LED svítí = vysoké Q (s. 9, s. 12).')),
 ('high', 'High', 'High Shelf: zdvih až 15 dB, s Cut Gain útlum až 15 dB; v režimu High Cut nastavuje míru rezonance (s. 10–11).',
  '1.8 kHz', '35 kHz', 'Kmitočet High Shelf / High Cut, 1,8–35 kHz (s. 10).',
  ('high_cut', 'High Cut', 'Přepne High Shelf na High Cut s rezonanční špičkou; LED svítí = High Cut (s. 9, s. 11).')),
)
CUT = 'Přepne knob Gain pásma ze zdvihu na útlum; LED svítí = útlum (s. 9–12).'
SW = ' Typ spínače (tlačítko / páčka) a rozmístění neověřeny.'

def museq_rack():
    W, H = 2400, 442
    col, ink = (58, 60, 66), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (10, 10, 12), (90, 90, 94))
    text_c(d, (W / 2, 60), 'museq', font(34), ink)
    text_c(d, (W / 2, 105), 'elysia', font(22), ink)
    c = []
    for ch, x0, grp in (('l', 170, 'Left'), ('r', 1400, 'Right')):
        for i, (bk, bn, gnote, fmin, fmax, fnote, sw1) in enumerate(BANDS):
            x = x0 + i * 190
            for k, nm, y, note, mn, mx in (('gain', 'Gain', 120, gnote, '0 dB', '15 dB'), ('freq', 'Frequency', 280, fnote, fmin, fmax)):
                knob_ticks(d, x, y, 46, 23, ink)
                text_c(d, (x, y + 66), bn + ' ' + nm, font(16), ink)
                kd = knob(f'{ch}_{bk}_{k}', f'{bn} {nm}', x, y, 46, note + UN, colour='#d0d0d0', minLabel=mn, maxLabel=mx, verified=False)
                kd['group'] = grp
                c.append(kd)
            for j, (sk, sn, sno) in enumerate((sw1, ('cut_gain', 'Cut Gain', CUT))):
                bx, by = x - 34 + j * 68, 395
                push(d, bx, by, '', ink, w=40, h=24)
                text_c(d, (bx, by - 24), sn, font(13), ink)
                bd = button(f'{ch}_{bk}_{sk}', f'{bn} {sn}', bx, by, sno + SW, colour='#ff3b2a', group=grp, w=40, h=24)
                bd['verified'] = False
                c.append(bd)
    for k, nm, x, grp, note in (('l_on', 'Left', 1110, 'Left', 'Zapne kanál; vypnutý = hardwarový bypass, vstup jde přímo na výstup (s. 6).'),
                                ('l_warm', 'Warm', 1165, 'Left', 'Warm: sníží rychlost přeběhu (slew rate) výstupních zesilovačů, přidá harmonické – „vintage“ teplý zvuk (s. 6, s. 13).'),
                                ('r_warm', 'Warm', 1235, 'Right', 'Warm: sníží rychlost přeběhu (slew rate) výstupních zesilovačů, přidá harmonické – „vintage“ teplý zvuk (s. 6, s. 13).'),
                                ('r_on', 'Right', 1290, 'Right', 'Zapne kanál; vypnutý = hardwarový bypass, vstup jde přímo na výstup (s. 6).')):
        push(d, x, 300, '', ink, w=40, h=24)
        text_c(d, (x, 270), nm, font(15), ink)
        bd = button(k, nm, x, 300, note + SW + ' Manuál uvádí v přehledu „Left Warm Warm Right“ – Warm bráno po kanálech.', colour='#ff3b2a', group=grp, w=40, h=24)
        bd['verified'] = False
        c.append(bd)
    save(img, 'museq_rack.jpg')
    return dict(id='elysia.museq', name='elysia museq', manufacturer='elysia', formFactor='19" rack, 2U',
                kind='eq', category='mixing', w=W, h=H, image='museq_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia museq (2009), rozmístění orientační – z fotky se nečte.',
                sources=[MQ_SRC],
                openQuestions=['Rozmístění na panelu manuál slovy neuvádí – pořadí pásem Low, Bottom, Middle, Top, High podle s. 6, polohy orientační; pošli fotku zepředu.',
                               'Potenciometry mají 23 kroků, ale pořadí hodnot na stupnicích a směr nejde z textu manuálu spolehlivě přečíst – ukládá se poloha (krajní hodnoty podle rozsahů).',
                               'Je Warm jeden spínač, nebo jeden na kanál? Přehled na s. 6 zní „Left Warm Warm Right“ – bráno 2×.',
                               'Rozsah rezonance (Gain v režimu Low Cut / High Cut) manuál neuvádí.',
                               'Typ spínačů (tlačítko / páčka) neuveden. Link manuál nezmiňuje – v profilu není. Trimr jasu loga se neukládá.'],
                controls=c)

HELP = {'elysia.museq': {'source': 'manuál elysia museq (© 2009), s. 6–14 (kopie barryrudolph.com/recall/manuals/elysiamuseq.pdf)', 'controls': {}}}
h = HELP['elysia.museq']['controls']
TXT = {
 'low_gain': 'Low Gain – {nm}: dolní shelf, zdvih až 15 dB (s Cut Gain útlum až 15 dB). Když je zapnutý Low Cut, nastavuje tento knob míru rezonanční špičky.',
 'low_freq': 'Low Frequency – {nm}: kmitočet dolního shelfu / Low Cut, 9–200 Hz.',
 'low_low_cut': 'Low Cut – {nm}: z dolního shelfu udělá Low Cut (horní propust) s rezonanční špičkou; LED svítí = Low Cut.',
 'low_cut_gain': 'Cut Gain (Low) – {nm}: Gain pásma Low bude ubírat místo přidávat; LED svítí = útlum. Platí jen pro shelf.',
 'bottom_gain': 'Bottom Gain – {nm}: zdvih (s Cut Gain útlum) až 15 dB v pásmu Bottom.',
 'bottom_freq': 'Bottom Frequency – {nm}: kmitočet peak filtru 18–400 Hz – basy a spodní středy.',
 'bottom_narrow_q': 'Narrow Q (Bottom) – {nm}: úzká křivka (vyšší Q) místo široké; LED svítí = úzká. Na chirurgické zásahy úzká, na barvu široká.',
 'bottom_cut_gain': 'Cut Gain (Bottom) – {nm}: Gain pásma Bottom bude ubírat místo přidávat; LED svítí = útlum.',
 'middle_gain': 'Middle Gain – {nm}: zdvih (s Cut Gain útlum) až 15 dB v pásmu Middle.',
 'middle_freq': 'Middle Frequency – {nm}: kmitočet peak filtru 150 Hz – 3,5 kHz – středy.',
 'middle_narrow_q': 'Narrow Q (Middle) – {nm}: úzká křivka (vyšší Q) místo široké; LED svítí = úzká.',
 'middle_cut_gain': 'Cut Gain (Middle) – {nm}: Gain pásma Middle bude ubírat místo přidávat; LED svítí = útlum.',
 'top_gain': 'Top Gain – {nm}: zdvih (s Cut Gain útlum) až 15 dB v pásmu Top.',
 'top_freq': 'Top Frequency – {nm}: kmitočet peak filtru 700 Hz – 16 kHz – horní středy a výšky.',
 'top_narrow_q': 'Narrow Q (Top) – {nm}: úzká křivka (vyšší Q) místo široké; LED svítí = úzká.',
 'top_cut_gain': 'Cut Gain (Top) – {nm}: Gain pásma Top bude ubírat místo přidávat; LED svítí = útlum.',
 'high_gain': 'High Gain – {nm}: horní shelf, zdvih až 15 dB (s Cut Gain útlum až 15 dB). Když je zapnutý High Cut, nastavuje míru rezonanční špičky.',
 'high_freq': 'High Frequency – {nm}: kmitočet horního shelfu / High Cut, 1,8–35 kHz.',
 'high_high_cut': 'High Cut – {nm}: z horního shelfu udělá High Cut (dolní propust) s rezonanční špičkou; LED svítí = High Cut.',
 'high_cut_gain': 'Cut Gain (High) – {nm}: Gain pásma High bude ubírat místo přidávat; LED svítí = útlum. Platí jen pro shelf.',
}
for ch, nm in (('l', 'levý kanál'), ('r', 'pravý kanál')):
    for k, t in TXT.items():
        h[f'{ch}_{k}'] = t.format(nm=nm)
    h[f'{ch}_on'] = f'{"Left" if ch == "l" else "Right"} – {nm}: zapne EQ kanálu; vypnutý = hardwarový bypass (vstup rovnou na výstup) – rychlé porovnání.'
    h[f'{ch}_warm'] = f'Warm – {nm}: zpomalí výstupní zesilovače (nižší slew rate), přidá harmonické a „vintage“ teplý zvuk.'

DB = {'id': 'elysia.museq', 'manufacturer': 'elysia', 'model': 'museq', 'kind': 'eq', 'format': '19" 2U',
      'status': 'profil hotový – běh 29. 12. 19:16 (elysia.museq, jen ruční zadání, rozmístění neověřené)',
      'manual': 'barryrudolph.com/recall/manuals/elysiamuseq.pdf (© 2009 elysia GmbH)',
      'note': 'stereo, 5 pásem na kanál (Low, Bottom, Middle, Top, High), 23 kroků na potenciometr; Link manuál neuvádí'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [museq_rack()]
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
