# Vlastni kresba panelu + profil (beh 29. 12. 2026, 11:16 UTC): Behringer ULTRAPATCH PRO PX3000 (patchbay)
# Hodnoty VYHRADNE podle zdroje vyrobce (zdroj v profilu). Co zdroj nerika (rozmisteni, ktera rada je A/B,
# vyska v U), se NEvymysli: openQuestions. Fotka kresbu necte.
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_29g.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes

PX_SRC = ('Behringer ULTRAPATCH PRO PX3000 – Product Information Document „Multi-Functional 48-Point 3-Mode Balanced Patchbay“, '
          '© MUSIC Group IP Ltd. 2016, s. 1–2 (kopie: fullcompass.com/common/files/40151-PX3000DataSheet.pdf, čteno 29. 12. 2026)')
PX_QSG = ('Behringer PX3000 Quick Start Guide – oddíly NORMAL / HALF-NORMAL / THRU MODE (kopie třetí strany: '
          'manuals.plus/behringer/ultrapatch-pro-px3000-multi-functional-48-point-3-mode-balanced-patchbay-manual, čteno 29. 12. 2026)')


def px3000():
    W, H = 2400, 221
    img = Image.new('RGB', (W, H), (28, 28, 30)); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(70, 70, 74), width=3)
    rack_holes(d, W, H, (6, 6, 6), (90, 90, 94))
    white = (225, 225, 225)
    d.text((70, 88), 'behringer', font=font(26), fill=white)
    d.text((70, 124), 'PX3000', font=font(20), fill=(170, 170, 170))
    x0, x1, n = 300, 2230, 24
    dx = (x1 - x0) / (n - 1)
    topY, botY = 74, 150
    for k in range(n):
        x = x0 + dx * k
        for y in (topY, botY):
            d.ellipse((x - 25, y - 25, x + 25, y + 25), fill=(70, 70, 74))
            d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(8, 8, 8))
        text_c(d, (x, 112), str(k + 1), font(18), (180, 180, 180))
    save(img, 'behringer_px3000.jpg')
    return dict(id='behringer.px3000', name='Behringer ULTRAPATCH PRO PX3000', manufacturer='Behringer', formFactor='patchbay', category='', kind='patchbay',
                w=W, h=H, image='behringer_px3000.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba, ne fotografie výrobce. 48 jacků TRS (Behringer), 24 kanálů A/B podle příkladů v Quick Start Guide; rozteče orientační.',
                sources=[PX_SRC, PX_QSG],
                openQuestions=['Zdroj neříká, která přední řada je jack A a která B – v profilu A = horní, B = dolní (neověřeno, pošli fotku zepředu).',
                               'Počet řad a výška v U nejsou v datasheetu uvedeny; rozměry v Quick Start Guide (kopie třetí strany) mají nejasné pořadí H × W × D.',
                               'Typ a poloha přepínačů režimu („top-side switches“, na každý kanál zvlášť) nejsou blíž popsány.'],
                patchbay=dict(channels=24, topY=topY, bottomY=botY, x0=x0, dx=dx, jackR=25, bottomContinues=False,
                              modes=['N', 'HN', 'T'], modeNames=['Normal', 'Half Normal', 'Thru'],
                              modeHow='Přepínač každého kanálu na horní straně přístroje („top-side switches“, Behringer) – zepředu není vidět.',
                              topLabel='horní řada 1–24 (jack A – přiřazení neověřeno)', bottomLabel='dolní řada 1–24 (jack B – přiřazení neověřeno)',
                              note='Normal: zadní jacky A a B jsou spojené, zástrčka v předním A nebo B spojení přeruší. Half Normal: zástrčka v A spojení nepřeruší (jen odbočí), v B ano. Thru: každý zadní jack je spojený jen se svým předním (Behringer).'),
                controls=[])


if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [px3000()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        print(p['id'], len(p['controls']), 'ovladacu (patchbay – rezimy kanalu)')
