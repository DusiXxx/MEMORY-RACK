# Vlastni kresba panelu + profil (beh 30. 12. 2026, 15:16 Praha): Kush Audio Clariphonic (puvodni hardware, 2kanalovy paralelni EQ)
# Hodnoty VYHRADNE podle textu puvodniho manualu "The Clariphonic" (12 s., (c) 2010 Kush Audio, LLC), s. 1, 2, 4-8;
# kopie manualmachine.com/kushaudio/theclariphonic/20987259-user-manual. Vyska 1U a "chicken-head" knoby jen z recenze
# Sound On Sound (Eric James, zari 2011), www.soundonsound.com/reviews/kush-audio-clariphonic -> openQuestions.
# Mk3 (thehouseofkush.com/pages/clariphonic-mk3-manual) je plugin (Boost/Cut, Skew, XY) - do profilu se nebere.
# Manual nema stupnice knobu ani fyzicke rozdeleni poloh na prepinace -> prepinace verified=False, layoutVerified=False.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30h.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

URL = 'manualmachine.com/kushaudio/theclariphonic/20987259-user-manual'
SOS = 'www.soundonsound.com/reviews/kush-audio-clariphonic'
SRC = ('Kush Audio „The Clariphonic“ User Manual (12 s., © 2010 Kush Audio, LLC), s. 1, 2, 4–8; kopie ' + URL +
       ' (čteno 30. 12. 2026). Výška 1U a typ knobů jen z recenze Sound On Sound (září 2011), ' + SOS)

FOCUS = ['Lift', 'Open', 'Tight', 'Out', 'Diffuse']
CLAR = ['Presence', 'Sheen', 'Out', 'Shimmer', 'Silk']


def clariphonic():
    W, H = 2400, 221
    col, ink = (196, 160, 70), (25, 25, 25)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (90, 70, 30), (60, 50, 30))
    text_c(d, (W // 2, 24), 'KUSH AUDIO  CLARIPHONIC  –  PARALLEL EQ', font(20), ink)
    c = []
    for ch, x0 in (('c1', 300), ('c2', 1300)):
        n = 'kanál 1' if ch == 'c1' else 'kanál 2'; grp = 'Channel 1' if ch == 'c1' else 'Channel 2'
        text_c(d, (x0 + 400, 56), grp.upper(), font(14), ink)
        knob_ticks(d, x0 + 80, 125, 34, 11, ink)
        text_c(d, (x0 + 80, 185), 'FOCUS', font(12), ink)
        c.append(dict(knob(f'{ch}_focus_gain', 'Focus Gain', x0 + 80, 125, 34,
                           f'Focus gain: přimíchá ekvalizovaný signál Focus enginu k suchému FF signálu (s. 2; {n}). Stupnici manuál neuvádí.',
                           colour='#202020', verified=True), group=grp))
        c.append(dict(rotary(f'{ch}_focus', 'Focus', x0 + 230, 125, 18, FOCUS,
                             f'Focus: Lift (~800 Hz a výš), Open (~3 kHz a výš), Tight (zvon), Out (bypass enginu), Diffuse (plató shelf) – mapa ovladačů s. 4; {n}. '
                             'Rozdělení poloh na fyzické přepínače manuál neuvádí.', a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 230, 165), 'FOCUS', font(12), ink)
        knob_ticks(d, x0 + 400, 125, 34, 11, ink)
        text_c(d, (x0 + 400, 185), 'CLARITY', font(12), ink)
        c.append(dict(knob(f'{ch}_clarity_gain', 'Clarity Gain', x0 + 400, 125, 34,
                           f'Clarity gain: přimíchá ekvalizovaný signál Clarity enginu k suchému FF signálu (s. 2; {n}). Stupnici manuál neuvádí.',
                           colour='#202020', verified=True), group=grp))
        c.append(dict(rotary(f'{ch}_clarity', 'Clarity', x0 + 550, 125, 18, CLAR,
                             f'Clarity: Presence (~5 kHz), Sheen (~9 kHz), Out (bypass enginu), Shimmer (~19 kHz), Silk (~39 kHz) – mapa ovladačů s. 8; {n}. '
                             'Rozdělení poloh na fyzické přepínače manuál neuvádí.', a0=-60, a1=60, verified=False), group=grp))
        text_c(d, (x0 + 550, 165), 'CLARITY', font(12), ink)
        push(d, x0 + 700, 125, '', ink, w=36, h=28); text_c(d, (x0 + 700, 160), 'FF', font(12), ink)
        c.append(button(f'{ch}_ff', 'FF', x0 + 700, 125,
                        f'FF: stisknutím ztlumí suchý Full Frequency signál ve sběrnici – slyšet jsou jen enginy (s. 2; {n}).',
                        colour='#d8d8d8', group=grp, w=36, h=28))
    save(img, 'clariphonic_rack.jpg')
    return dict(id='kush.clariphonic', name='Kush Audio Clariphonic', manufacturer='Kush Audio', formFactor='19" 1U', kind='eq', category='mixing',
                w=W, h=H, image='clariphonic_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle původního manuálu (© 2010), rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Výška 1U jen z recenze Sound On Sound (2011), manuál výšku neuvádí – ověřit.',
                               'Manuál řadí polohy Focus (Lift, Open, Tight, Out, Diffuse; „two switches and a knob“, s. 4) a Clarity (Presence, Sheen, Out, Shimmer, Silk, s. 8) do mapy, '
                               'ale neříká, jak jsou rozdělené na fyzické páčky (recenze: „three-way toggle switches“) – v profilu zatím jeden volič na engine.',
                               'Stupnice knobů Focus/Clarity gain manuál ani recenze neuvádějí (recenze: „chicken-head“).',
                               'Rozpor nejvyššího kmitočtu: s. 1 „800hz – 38k“ × s. 8 Silk ~39k.',
                               'Zadní přepínače Bal/Unbal (jeden na kanál) se neukládají; verze Mk3 je plugin (Boost/Cut, Skew) a do profilu nepatří.'],
                controls=c)


HELP_C = {}
for ch in ('c1', 'c2'):
    n = 'kanál 1' if ch == 'c1' else 'kanál 2'
    HELP_C.update({
        f'{ch}_focus_gain': f'Focus gain ({n}): kolik ekvalizovaného signálu Focus enginu se přimíchá k suchému (FF) signálu. Clariphonic je paralelní EQ – jen přidává, neubírá.',
        f'{ch}_focus': f'Focus ({n}): Lift = nejnižší shelf (~800 Hz a výš, středy), Open = vyšší středy (~3 kHz a výš), Tight = tvar zvonu (kolem 14 kHz zase klesá), '
                       f'Diffuse = shelf, který stoupá až za slyšitelné pásmo, Out = Focus engine vypnutý ze sběrnice.',
        f'{ch}_clarity_gain': f'Clarity gain ({n}): kolik ekvalizovaného signálu Clarity enginu se přimíchá k suchému (FF) signálu.',
        f'{ch}_clarity': f'Clarity ({n}): Presence (~5 kHz, „kousnutí“), Sheen (~9 kHz, klasické výšky), Shimmer (~19 kHz), Silk (~39 kHz, čistý vzduch), Out = Clarity engine vypnutý.',
        f'{ch}_ff': f'FF ({n}): stisknutím ztlumí suchý signál (Full Frequency) ve sběrnici – uslyšíš jen to, co přidávají enginy. Tip: dobré pro poslech, co EQ přesně dělá.',
    })
HELP = {'kush.clariphonic': {'source': 'Kush Audio The Clariphonic User Manual (© 2010), s. 2, 4–8 (' + URL + ')',
                             'controls': HELP_C}}

DB_PATCH = {'status': 'profil kush.clariphonic hotový – běh 30. 12. 15:16 (jen ruční zadání, rozmístění neověřené)',
            'manual': 'The Clariphonic User Manual © 2010 Kush Audio, kopie ' + URL,
            'note': '10 ovladačů; rozdělení poloh Focus/Clarity na páčky a stupnice knobů v openQuestions. Mk3 = plugin, nebráno.'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [clariphonic()]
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
            if x['id'] == 'kush.clariphonic':
                x.update(DB_PATCH)
            if x['id'] == 'focusrite.isa':
                x['note'] = (x.get('note', '') + ' Běh 30. 12. 15:16: ISA One (User Guide v1.2, FA0187-04, s. 11) je volně stojící skříňka '
                             '220 mm šířky s madlem, bez 19" montáže → nebráno (stejně jako UA SOLO/610).')
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
