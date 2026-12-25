# Čtení zářezů elysia (rmcv-0.14.0)

26. 12. 2026

## Co bylo špatně

Na skutečných fotkách se u stříbrných knobů elysia (xmax, xfilter ME/1U) často vůbec nenašlo čelo knobu. Zářez se pak nečetl a hodnota zůstala nezadaná. Diagnostika (`RM_DUMP`) ukázala dvě příčiny:

| příčina | kde | práh dřív |
|---|---|---|
| tmavá fotka: jas čela 0,20–0,247 | xmax (varianta „tma“) | čelo se hledalo až od jasu 0,25 |
| pás čela tmavšího knobu se měřil stejně přísně jako u světlého | xfilter, xmax | rozptyl pod 0,030 a medián > jas − 0,10, obojí pevně |

Prahy čela se teď počítají z jasu samotného knobu:
- čelo se hledá od jasu 0,15,
- limit rozptylu je `min(0,030; 0,030 · jas / 0,75)`, tedy nikdy volnější než dřív,
- medián pásu je relativní k jasu.

## Výsledek (Linux, stejné fotky)

| sada | 0.13 (rmcv-0.12.0) | 0.14 (rmcv-0.14.0) |
|---|---|---|
| umělá sada | 761/910, 1 špatně | 761/910, 1 špatně (beze změny) |
| skutečné fotky | 374/672, 8 špatně | **385/672, 8 špatně** |
| z toho stupňové knoby | 30/189, 5 špatně | 36/189, 4 špatně |

## Co jsem zkusil a zahodil

Všechno na stejné sadě:

| varianta | umělá sada | skutečné fotky | proč ne |
|---|---|---|---|
| volnější pás i na světlých fotkách | 728/910, 3 špatně | 385, 7 špatně | zhoršila umělou sadu |
| jen nižší práh jasu | 761, 1 | 385, **12 špatně** | víc chyb |
| náhradní volnější pokus, když přísný selže (rozptyl 0,040) | 761, 1 | 399, **18 špatně** | víc chyb |
| totéž s rozptylem 0,050 | 761, 1 | 407, **20 špatně** | víc chyb |
| náhradní pokus jen s jistotou ≥ 0,95 | 761, 1 | 398, **18 špatně** | chyby mají vysokou jistotu, práh nepomůže |

Z dat platí dvě věci:
- Čtení s nízkou jistotou (pod 0,6) jsou na skutečných fotkách skoro vždy špatně (25 z 28). Současný práh je tedy správně přísný.
- Další zlepšení musí přijít z lepšího hledání čela a zářezu, ne z nižšího prahu.

## Ladění

    RM_DUMP=/tmp/zarezy.tsv build/RackMemoryTests photoset Tests/photo_dataset/catalog.json Tests/photo_dataset/local
    RM_DUMP=/tmp/synt.tsv  build/RackMemoryTests regress Tests/regression

Řádek výpisu: fotka, model, ovladač, počet kroků, úhel zářezu v panelu, jistota, přečteno ano/ne, pravda, podmínky.

## Neověřeno

- Na Macu se výsledek může drobně lišit (jiný kompilátor). U nvelope to bylo dřív 13/16 na Macu proti 14/16 tady.
- Verze algoritmu je nová (`rmcv-0.14.0`), takže starší výsledky v cache se přepočítají.
