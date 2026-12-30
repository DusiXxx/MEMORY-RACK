# Vlastni kresba panelu + profil (beh 30. 12. 2026, 11:16 Praha): AMS Neve 33609/N (2kanalovy kompresor / limiter)
# Hodnoty VYHRADNE podle textu "33609/N Dual Compressor / Limiter User Manual", document 527-409, Issue 1.0
# (c) 2015 AMS Neve Ltd; Introduction s. 4 (2U), Front Panel Description s. 5-6, Specification s. 9;
# www.ams-neve.com/wp-content/uploads/2022/01/33609N1.0usermanual.pdf.
# Text neuvadi typ ovladacu ani polohy (aretace) Threshold / Recovery / Ratio / Gain -> spojite knoby s rozsahem
# ze Specification, verified=False + openQuestions. Fotka kresbu necte (layoutVerified=False).
#
#   RM_OUT=Assets python3 Tools/build_gear_2026_12_30f.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from build_new_panels import font, text_c, save, OUT, rack_holes
from build_pro_panels import knob, button, knob_ticks, push, rotary

SRC = ('AMS Neve 33609/N Dual Compressor / Limiter User Manual, document 527-409, Issue 1.0 (© 2015 AMS Neve Ltd), '
       'Introduction s. 4 (2U rack-mount), Front Panel Description s. 5–6, Specification s. 9; '
       'www.ams-neve.com/wp-content/uploads/2022/01/33609N1.0usermanual.pdf (čteno 30. 12. 2026)')


def neve33609():
    W, H = 2400, 442
    col, ink = (92, 100, 112), (240, 240, 240)
    img = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(img)
    rack_holes(d, W, H, (40, 44, 50), (130, 136, 146))
    text_c(d, (W // 2, 30), 'AMS NEVE  33609/N  –  DUAL COMPRESSOR / LIMITER', font(22), ink)
    c = []
    # spolecne: Power (neuklada se), External / Internal, Mono / Stereo
    d.rectangle((150, 190, 190, 230), fill=(180, 30, 20), outline=(200, 200, 200), width=2)
    text_c(d, (170, 255), 'POWER', font(14), ink)
    c.append(dict(rotary('ext_int', 'External / Internal', 170, 340, 20, ['Internal', 'External'],
                         'External / Internal: volí interní nebo externí řízení (s. 5). Internal = LED svítí červeně, External = zeleně. Typ přepínače text neuvádí.',
                         a0=-40, a1=40, verified=False), group='Global'))
    text_c(d, (170, 380), 'EXT / INT', font(13), ink)
    c.append(dict(rotary('mono_stereo', 'Mono / Stereo', 1200, 360, 20, ['Mono', 'Stereo'],
                         'Mono / Stereo: páčkový přepínač; ve Stereo jsou postranní řetězce obou kanálů propojené (s. 5).',
                         a0=-40, a1=40, verified=True), group='Global'))
    text_c(d, (1200, 400), 'MONO / STEREO', font(13), ink)
    for ch, x0 in (('c1', 260), ('c2', 1300)):
        n = 'kanál 1' if ch == 'c1' else 'kanál 2'; grp = 'Channel 1' if ch == 'c1' else 'Channel 2'
        text_c(d, (x0 + 420, 70), grp.upper(), font(16), ink)
        # meter GR (jen kresba)
        d.rectangle((x0, 100, x0 + 120, 180), fill=(230, 220, 180), outline=(30, 30, 30), width=3)
        text_c(d, (x0 + 60, 195), 'GR', font(13), ink)
        c.append(dict(rotary(f'{ch}_bypass', 'Bypass / In', x0 + 60, 300, 20, ['Bypass', 'In'],
                             f'Bypass / In: páčkový přepínač – Bypass = signál jde přímo, In = přes kompresor/limiter (s. 5; {n}).',
                             a0=-40, a1=40, verified=True), group=grp))
        text_c(d, (x0 + 60, 340), 'BYPASS / IN', font(12), ink)
        # LIMIT
        text_c(d, (x0 + 290, 110), 'LIMIT', font(16), ink)
        push(d, x0 + 200, 180, 'LIMIT IN', ink, w=40, h=30)
        bd = button(f'{ch}_lim_in', 'Limit In', x0 + 200, 180, f'Limit In: zapne limiter do signálové cesty (s. 5; {n}). Typ spínače text neuvádí.',
                    colour='#c8c8c8', group=grp, w=40, h=30); bd['verified'] = False; c.append(bd)
        c.append(dict(rotary(f'{ch}_lim_attack', 'Limit Attack', x0 + 200, 320, 18, ['Fast', 'Slow'],
                             f'Limit Attack: Fast ≈ 2 ms, Slow ≈ 4 ms (s. 5, s. 9; {n}). Typ přepínače text neuvádí.',
                             a0=-40, a1=40, verified=False), group=grp))
        text_c(d, (x0 + 200, 355), 'ATTACK', font(12), ink)
        for k, nm, x, mn, mx, note in (
                ('lim_threshold', 'Limit Threshold', x0 + 300, '4 dBu', '15 dBu', 'Limit Threshold (dBu): práh limiteru, rozsah 4 až 15 dBu (Specification s. 9)'),
                ('lim_recovery', 'Limit Recovery', x0 + 420, '50 ms', 'a2', 'Limit Recovery (ms): doba návratu 50 ms až 800 ms + automatické polohy a1 (100 ms / 2000 ms) a a2 (50 ms / 5000 ms) (s. 5, s. 9)')):
            knob_ticks(d, x, 270, 34, 11, ink)
            text_c(d, (x, 330), nm.split()[1].upper(), font(12), ink)
            c.append(dict(knob(f'{ch}_{k}', nm, x, 270, 34, f'{note}; {n}. Typ ovladače a aretace text neuvádí.',
                               minLabel=mn, maxLabel=mx, colour='#303030', verified=False), group=grp))
        # COMPRESS
        text_c(d, (x0 + 720, 110), 'COMPRESS', font(16), ink)
        push(d, x0 + 520, 180, 'COMP IN', ink, w=40, h=30)
        bd = button(f'{ch}_comp_in', 'Compress In', x0 + 520, 180, f'Compress In: zapne kompresor do signálové cesty (s. 5; {n}). Typ spínače text neuvádí.',
                    colour='#c8c8c8', group=grp, w=40, h=30); bd['verified'] = False; c.append(bd)
        c.append(dict(rotary(f'{ch}_comp_attack', 'Compress Attack', x0 + 520, 320, 18, ['Fast', 'Slow'],
                             f'Compress Attack: Fast ≈ 3 ms, Slow ≈ 6 ms se sníženou citlivostí pod 100 Hz (s. 5, s. 9; {n}). Typ přepínače text neuvádí.',
                             a0=-40, a1=40, verified=False), group=grp))
        text_c(d, (x0 + 520, 355), 'ATTACK', font(12), ink)
        for k, nm, x, mn, mx, note in (
                ('comp_threshold', 'Compress Threshold', x0 + 620, '', '', 'Compress Threshold (dBu): práh kompresoru (s. 5) – rozsah text neuvádí'),
                ('comp_ratio', 'Compress Ratio', x0 + 735, '1.5:1', '6:1', 'Compress Ratio: poměr komprese 1.5:1 až 6:1 (Specification s. 9)'),
                ('comp_recovery', 'Compress Recovery', x0 + 850, '100 ms', 'a2', 'Compress Recovery (ms): doba návratu 100 ms až 1500 ms + automatické polohy a1 (100 ms / 2000 ms) a a2 (50 ms / 5000 ms) (s. 6, s. 9)'),
                ('comp_gain', 'Compress Gain', x0 + 965, '', '', 'Gain: dorovnání úrovně (make-up) po kompresi (s. 6) – rozsah text neuvádí')):
            knob_ticks(d, x, 270, 34, 11, ink)
            text_c(d, (x, 330), nm.split()[1].upper(), font(12), ink)
            c.append(dict(knob(f'{ch}_{k}', nm, x, 270, 34, f'{note}; {n}. Typ ovladače a aretace text neuvádí.',
                               minLabel=mn, maxLabel=mx, colour='#303030', verified=False), group=grp))
    save(img, 'neve33609_rack.jpg')
    return dict(id='neve.33609n', name='AMS Neve 33609/N', manufacturer='AMS Neve', formFactor='19" 2U', kind='compressor', category='mixing',
                w=W, h=H, image='neve33609_rack.jpg', profileVersion=1, layoutVerified=False, anchor='',
                imageNote='Vlastní kresba (ne fotografie výrobce). Ovladače podle manuálu 33609/N Issue 1.0, rozmístění orientační – z fotky se nečte.',
                sources=[SRC],
                openQuestions=['Typ ovladačů (otočný přepínač / potenciometr) a počet poloh u Limit/Compress Threshold, Recovery, Ratio a Gain text neuvádí – v profilu spojité knoby.',
                               'Rozsah Compress Threshold a Compress Gain text neuvádí (jen testovací hodnoty −18 dBu a 20 dB, s. 9).',
                               'Recovery: pevné hodnoty v ms a pořadí poloh a1 / a2 text nevyjmenovává – na knobu jen 50 ms (100 ms) … a2 orientačně.',
                               'Pořadí ovladačů zleva doprava text neuvádí (popis s. 5–6 jde: Power, metry, External/Internal, Bypass/In, Mono/Stereo, LIMIT, COMPRESS).',
                               'Power a metry GR se neukládají.'],
                controls=c)


HELP_C = {
    'ext_int': 'External / Internal: přepíná interní a externí řízení (konektor Tandem Control Voltage & External Control Signals vzadu). Internal = LED červeně, External = zeleně. Normálně Internal.',
    'mono_stereo': 'Mono / Stereo: ve Stereo se postranní řetězce obou kanálů propojí – oba kanály se stahují stejně a stereo obraz neuhýbá. Mono = každý kanál samostatně (dva mono kompresory).',
}
for ch in ('c1', 'c2'):
    n = 'kanál 1' if ch == 'c1' else 'kanál 2'
    HELP_C.update({
        f'{ch}_bypass': f'Bypass / In ({n}): Bypass = signál jde přímo (tvrdý bypass), In = přes kompresor/limiter. Tip: přepínej pro porovnání se zpracovaným zvukem.',
        f'{ch}_lim_in': f'Limit In ({n}): zapne limiter do cesty. Limiter i kompresor můžou běžet zároveň.',
        f'{ch}_lim_attack': f'Limit Attack ({n}): náběh limiteru Fast ≈ 2 ms nebo Slow ≈ 4 ms.',
        f'{ch}_lim_threshold': f'Limit Threshold ({n}): práh limiteru 4 až 15 dBu – nad touto úrovní limiter nepustí signál výš.',
        f'{ch}_lim_recovery': f'Limit Recovery ({n}): jak rychle se limiter po špičce vrací – 50 až 800 ms, nebo automaticky a1 (100 ms / 2 s) a a2 (50 ms / 5 s) podle signálu.',
        f'{ch}_comp_in': f'Compress In ({n}): zapne kompresor do cesty.',
        f'{ch}_comp_attack': f'Compress Attack ({n}): náběh kompresoru Fast ≈ 3 ms nebo Slow ≈ 6 ms; Slow je méně citlivý na basy pod 100 Hz (filtr v postranním řetězci).',
        f'{ch}_comp_threshold': f'Compress Threshold ({n}): práh, od kterého kompresor začne stahovat. Rozsah manuál v textu neuvádí.',
        f'{ch}_comp_ratio': f'Compress Ratio ({n}): poměr komprese 1.5:1 (jemně) až 6:1 (silně). Např. 3:1 = co je 3 dB nad prahem, vyjde jen 1 dB nad prahem.',
        f'{ch}_comp_recovery': f'Compress Recovery ({n}): doba návratu kompresoru 100 až 1500 ms, nebo automaticky a1 (100 ms / 2 s) a a2 (50 ms / 5 s).',
        f'{ch}_comp_gain': f'Gain ({n}): dorovnání úrovně (make-up) po kompresi – vrátí hlasitost, kterou komprese ubrala.',
    })
HELP = {'neve.33609n': {'source': 'manuál AMS Neve 33609/N User Manual, doc. 527-409, Issue 1.0 (© 2015), s. 4–6 a 9 (www.ams-neve.com/wp-content/uploads/2022/01/33609N1.0usermanual.pdf)',
                        'controls': HELP_C}}

DB_PATCH = {'status': 'profil hotový – běh 30. 12. 11:16 (neve.33609n, jen ruční zadání, rozmístění neověřené)',
            'manual': 'AMS Neve 33609/N User Manual, doc. 527-409, Issue 1.0 (© 2015), www.ams-neve.com/wp-content/uploads/2022/01/33609N1.0usermanual.pdf',
            'note': '24 ovladačů; polohy Threshold/Recovery/Ratio/Gain text neuvádí (spojité knoby s rozsahem ze Specification).'}

if __name__ == '__main__':
    path = os.path.join(OUT, 'profiles.json')
    data = json.load(open(path, encoding='utf-8'))
    new = [neve33609()]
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
            if x['id'] == 'neve.33609':
                x.update(DB_PATCH)
            if x['id'] == 'ua.610b':
                x['note'] = ('SOLO/610 (manuál Part 65-00055 Rev. B, © 2011, mcgill.ca) je stolní „lunchbox“ 5¾" šířky, do racku jen na polici '
                             '(3 kusy = 3U) → zatím nebráno, panel 19" by nebyl pravdivý (běh 30. 12. 11:16). '
                             'SSL 500 G Comp: user guide V2.0 (2020) nemá hodnoty Attack/Release/Ratio v textu, recall sheet nepřečten.')
        json.dump(db, open(dbp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in new:
        h = HELP.get(p['id'], {'controls': {}})['controls']
        miss = [x['id'] for x in p['controls'] if x['id'] not in h]
        print(p['id'], len(p['controls']), 'bez napovedy:', miss)
