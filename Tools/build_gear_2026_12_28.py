# Vlastni kresby panelu + profily (beh 28. 12. 2026):
#   elysia karacter 500 (500 series, 2 sloty, stereo), Manley Stereo Variable Mu (19" 2U)
# Hodnoty VYHRADNE podle manualu vyrobce (zdroj v profilu). Co manual nerika (potisk stupnic, presne
# rozmisteni, typ ovladace), se NEvymysli: uklada se poloha, verified=False a je to v openQuestions.
# Rozmisteni orientacni -> layoutVerified = False (fotka tyto kresby necte, jen rucni zadani).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_28.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, rack_holes, save, OUT
from build_pro_panels import knob, rotary, button, knob_ticks, rotary_labels, push

KAR_SRC = 'elysia karacter 500 – User Manual (EN s. 4–6 ovladače, s. 12 specifikace), images.equipboard.com/uploads/item/manual/35045/elysia-karacter-500-manual.pdf'
VM_SRC = 'Manley Stereo Variable Mu Limiter Compressor – Owner\'s Manual Rev 5.2 (s. 5 Front Panel, s. 13 specifikace), vintageking.com/cdn/shop/files/manley-variable-mu-manual.pdf'

def toggle(cid, name, x, y, opts, note, group, verified=False):
    return dict(id=cid, name=name, group=group, type='selector', options=opts, verified=verified, note=note,
                x=x, y=y, r=30, draw=dict(kind='vlever', points=[[x, y - 30], [x, y + 30]], colour='#d8d8d8'))

# ---------------------------------------------------------------------------------- elysia karacter 500
def karacter():
    W, H = 900, 1576
    col, ink = (38, 38, 42), (235, 235, 235)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), outline=(80, 80, 86), width=3)
    text_c(d, (W / 2, 70), 'karacter', font(56), ink)
    text_c(d, (W / 2, H - 60), 'elysia', font(36), ink)
    c = []
    knobs = (('drive', 'Drive', 'Intenzita saturace / zkreslení; po směru hodinových ručiček víc (manuál).', '', '', ''),
             ('color', 'Color', 'Poměr harmonických a kmitočtů; střed = rovně, vlevo „dub“, vpravo „shred“ (manuál).', 'dub', 'shred', 'flat'),
             ('gain', 'Gain', 'Výstupní zisk; střed = beze změny, vlevo ubírá, vpravo přidává (manuál). Rozsah v dB manuál neuvádí.', '-', '+', '0'),
             ('mix', 'Mix', 'Poměr suchý / zpracovaný signál: vlevo 100 % dry, vpravo 100 % wet (manuál).', 'dry', 'wet', ''))
    for ch, x, grp in (('l', 240, 'Left / Mid'), ('r', 660, 'Right / Side')):
        for i, (k, nm, note, mn, mx, ce) in enumerate(knobs):
            y = 260 + i * 270
            knob_ticks(d, x, y, 95, 11, ink)
            text_c(d, (x, y + 140), nm, font(28), ink)
            kd = knob(ch + '_' + k, nm, x, y, 95, note + ' Potisk stupnice manuál neuvádí – ukládá se poloha.',
                      colour='#d0d0d0', minLabel=mn, maxLabel=mx, centreLabel=ce, verified=False)
            kd['group'] = grp
            c.append(kd)
        for j, (k, nm, note) in enumerate((('fet', 'FET Shred', 'Saturace v kvalitě masteringu (LED nesvítí) / zkreslení inspirované elektronkou (LED svítí) (manuál).'),
                                           ('turbo', 'Turbo Boost', 'Další „kopanec“ pro divoké zkreslení – jen v režimu FET Shred (manuál).'),
                                           ('on', 'On', 'Zapne kanál, nebo přepne na hardwarový bypass (manuál).'))):
            bx = x - 120 + j * 120
            push(d, bx, 1330, nm, ink)
            bd = button(ch + '_' + k, nm, bx, 1330, note, colour='#ff3b2a', group=grp)
            bd['verified'] = False
            c.append(bd)
    for k, nm, x, note in (('ms', 'M/S Mode', 380, 'Přepne ze stereo na M/S: levé ovladače zpracují Mid, pravé Side (manuál).'),
                           ('link', 'Stereo Link', 520, 'Spojí oba kanály; levé ovladače a spodní spínače řídí oba kanály (manuál).')):
        push(d, x, 1460, nm, ink)
        bd = button(k, nm, x, 1460, note, colour='#ff3b2a', group='Global')
        bd['verified'] = False
        c.append(bd)
    save(img, 'karacter500.jpg')
    return dict(id='elysia.karacter.500', name='elysia karacter 500', manufacturer='elysia', formFactor='500 series, 2 sloty (stereo)', slots500=2,
                kind='other', category='mixing', w=W, h=H, image='karacter500.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu elysia, rozmístění orientační – z fotky se nečte.',
                sources=[KAR_SRC],
                openQuestions=['Manuál neobsahuje kresbu panelu ani potisk stupnic – rozmístění a stupnice ověřit na fotce zepředu.',
                               'Manuál neříká, zda jsou knoby plynulé, nebo s aretací – ukládá se poloha.',
                               'Které spínače patří kterému kanálu (manuál mluví o „horních“ a „spodních“ spínačích) a kde je M/S a Stereo Link, neověřeno.'],
                controls=c)

# ---------------------------------------------------------------------------------- Manley Stereo Variable Mu (2U)
def varimu():
    W, H = 2400, 442
    col, ink = (150, 160, 170), (20, 20, 30)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (40, 40, 40), (110, 110, 110))
    text_c(d, (W / 2, 50), 'MANLEY  STEREO VARIABLE MU', font(34), ink)
    c = []
    rec = ['0.2 s', '0.4 s', '0.6 s', '4 s', '8 s']
    inp = ['-8 dB', '-4 dB', '-2 dB', '-1 dB', '0 dB', '+1 dB', '+2 dB', '+4 dB', '+8 dB']
    for ch, x0, grp in (('l', 120, 'Left'), ('r', 1300, 'Right')):
        def gx(i): return x0 + i * 130
        for i, (k, nm, opts) in enumerate((('bypass', 'IN / BYPASS', ['IN', 'BYPASS']), ('mode', 'COMP / LIMIT', ['COMP', 'LIMIT']))):
            text_c(d, (gx(i), 330), nm, font(18), ink)
            c.append(toggle(ch + '_' + k, nm, gx(i), 230, opts,
                            ('IN / BYPASS: v BYPASS jde signál drátem ze vstupu na výstup (manuál).' if k == 'bypass' else
                             'COMPRESS 1,5:1 měkké koleno / LIMIT 4:1 ostřejší koleno, nad 12 dB redukce až 20:1 (manuál).') +
                            ' Která poloha páčky je která, neověřeno.', grp))
        rotary_labels(d, gx(2.2), 230, 55, [o.split(' ')[0] for o in rec], ink, size=16)
        text_c(d, (gx(2.2), 330), 'RECOVERY', font(20), ink)
        r = rotary(ch + '_recovery', 'RECOVERY', gx(2.2), 230, 55, rec,
                   'Doba uvolnění, 5 poloh: 0,2 / 0,4 / 0,6 / 4 / 8 s (manuál). Pořadí po otočení neověřeno.', verified=False)
        r['group'] = grp; c.append(r)
        for i, (k, nm, note, mn, mx) in enumerate((('threshold', 'THRESHOLD', 'Plynulý práh; nejsilnější účinek na MIN (zcela doleva) (manuál).', 'MIN', 'MAX'),
                                                   ('output', 'OUTPUT', 'Plynulý útlum výstupu; zcela doleva = plný útlum, jen v režimu IN (manuál).', '', ''),
                                                   ('attack', 'ATTACK', 'Plynulý attack 25 ms (Fast) – 50 ms (Med) – 70 ms (Slow) (manuál).', 'FAST', 'SLOW'))):
            x = gx(3.6 + i * 1.25)
            knob_ticks(d, x, 230, 62, 11, ink)
            text_c(d, (x, 330), nm, font(20), ink)
            kd = knob(ch + '_' + k, nm, x, 230, 62, note + ' Potisk stupnice manuál neuvádí – ukládá se poloha.', colour='#1a1a1a',
                      minLabel=mn, maxLabel=mx, verified=False)
            kd['group'] = grp; c.append(kd)
        x = gx(7.4)
        rotary_labels(d, x, 230, 55, [o.split(' ')[0] for o in inp], ink, size=14)
        text_c(d, (x, 330), 'INPUT', font(20), ink)
        r = rotary(ch + '_input', 'INPUT', x, 230, 55, inp,
                   'Krokový vstupní zisk −8 / −4 / −2 / −1 / 0 / +1 / +2 / +4 / +8 dB; 12 hodin = jednotkový zisk (manuál; do konce 2011 plynulý potenciometr).',
                   verified=False)
        r['group'] = grp; c.append(r)
    for k, nm, x, opts, note in (('link', 'LINK', 1200, ['SEP', 'LINK'], 'SEP / MONO: kanály nezávislé; LINK: oba kanály stejná redukce v dB, měřáky zůstávají samostatné (manuál).'),
                                 ('hp_sc', 'HP SC', 1200, ['OUT', 'IN'], 'Horní propust v postranním řetězci 6 dB/okt.: IN = kompresor méně reaguje na basy (manuál).')):
        y = 170 if k == 'link' else 300
        text_c(d, (x, y + 52), nm, font(16), ink)
        c.append(toggle(k, nm, x, y, opts, note + ' Umístění na panelu a polohy páčky neověřeny.', 'Center'))
    save(img, 'varimu.jpg')
    return dict(id='manley.varimu', name='Manley Stereo Variable Mu', manufacturer='Manley Laboratories', formFactor='19" 2U', category='mastering',
                kind='compressor', w=W, h=H, image='varimu.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Hodnoty podle manuálu Manley Rev 5.2 (standardní verze, ne Mastering), rozmístění orientační – z fotky se nečte.',
                sources=[VM_SRC],
                openQuestions=['Manuál neuvádí rozmístění ovladačů ani potisk stupnic THRESHOLD / OUTPUT – pošli fotku zepředu.',
                               'Verze Mastering (T-bar) má jiné kroky (INPUT 5 poloh po 2 dB, ATTACK 11 kroků 15–90 ms, THRESHOLD 24 kroků) – tento profil je standardní verze.',
                               'Kusy do konce 2011 (MSLC83273) mají INPUT plynulý, ne krokový.',
                               'Polohy páček (IN/BYPASS, COMP/LIMIT, LINK, HP SC) neověřeny.'],
                controls=c)

HELP = {
    'elysia.karacter.500': {'source': 'manuál elysia karacter 500 (EN), s. 4–6', 'controls': {}},
    'manley.varimu': {'source': 'manuál Manley Stereo Variable Mu Rev 5.2, s. 5 a 13', 'controls': {}},
}
kh = HELP['elysia.karacter.500']['controls']
for ch, nm in (('l', 'levý kanál (v M/S Mid)'), ('r', 'pravý kanál (v M/S Side)')):
    kh[ch + '_drive'] = f'Drive – {nm}: celková intenzita saturace / zkreslení. Doprava víc.'
    kh[ch + '_color'] = f'Color – {nm}: mění vztah harmonických a kmitočtů. Střed = rovně, doleva víc „dub“ (tmavší), doprava víc „shred“ (ostřejší).'
    kh[ch + '_gain'] = f'Gain – {nm}: výstupní úroveň. Střed = beze změny, doleva ubírá, doprava přidává. Tip: srovnej hlasitost se suchým signálem.'
    kh[ch + '_mix'] = f'Mix – {nm}: poměr suchého a zpracovaného signálu. Zcela vlevo 100 % dry, zcela vpravo 100 % wet – paralelní saturace.'
    kh[ch + '_fet'] = f'FET Shred – {nm}: LED nesvítí = saturace v kvalitě masteringu, LED svítí = zkreslení inspirované elektronkou.'
    kh[ch + '_turbo'] = f'Turbo Boost – {nm}: přidá „kopanec“ pro opravdu divoké zkreslení. Funguje jen v režimu FET Shred.'
    kh[ch + '_on'] = f'On – {nm}: zapne kanál, vypnutý = hardwarový bypass.'
kh['ms'] = 'M/S Mode: přepne ze stereo na Mid/Side. Levé knoby a spodní spínače řídí Mid, pravé knoby a horní spínače Side.'
kh['link'] = 'Stereo Link: spojí kanály pro stereo zdroj – levé knoby a spodní spínače pak řídí oba kanály.'
vh = HELP['manley.varimu']['controls']
for ch, nm in (('l', 'levý kanál'), ('r', 'pravý kanál')):
    vh[ch + '_bypass'] = f'IN / BYPASS – {nm}: v BYPASS se obvod limiteru obejde a signál jde drátem ze vstupu na výstup.'
    vh[ch + '_mode'] = f'COMP / LIMIT – {nm}: COMPRESS = 1,5:1 s měkkým kolenem, LIMIT = 4:1 s ostřejším kolenem; nad 12 dB redukce poměr roste až na 20:1.'
    vh[ch + '_recovery'] = f'RECOVERY – {nm}: doba uvolnění v 5 krocích: 0,2 / 0,4 / 0,6 / 4 / 8 s.'
    vh[ch + '_threshold'] = f'THRESHOLD – {nm}: plynulý práh komprese; nejsilnější účinek na MIN (zcela doleva). Manley uvádí běžnou redukci 2–6 dB.'
    vh[ch + '_output'] = f'OUTPUT – {nm}: plynulý útlum výstupu (zcela doleva = plný útlum). Působí jen v režimu IN.'
    vh[ch + '_attack'] = f'ATTACK – {nm}: plynulý náběh 25 ms (Fast), 50 ms (Med) až 70 ms (Slow).'
    vh[ch + '_input'] = f'INPUT – {nm}: krokový vstupní zisk −8 až +8 dB, 12 hodin = jednotkový zisk. Víc vstupu = víc zkreslení a saturace elektronek.'
vh['link'] = 'LINK: SEP = kanály nezávislé; LINK = oba kanály stejná redukce v dB (pro stereo). Měřáky zůstávají samostatné.'
vh['hp_sc'] = 'HP SC: horní propust 6 dB/okt. v postranním řetězci – IN = kompresor méně reaguje na basy (u 100 Hz typicky −1 až −3 dB).'

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [karacter(), varimu()]
    ids = {p['id'] for p in new}
    data['profiles'] = [p for p in data['profiles'] if p['id'] not in ids] + new
    json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    hp = os.path.join(OUT, 'control_help.json')
    hd = json.load(open(hp, encoding='utf-8'))
    hd['profiles'].update(HELP)
    json.dump(hd, open(hp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        miss = [x['id'] for x in p['controls'] if x['id'] not in HELP[p['id']]['controls']]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
