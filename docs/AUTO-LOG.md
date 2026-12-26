# Rack Memory – log automatické práce

Nové záznamy nahoru. Databáze přístrojů a jejich stav: `Data/hardware_db.json`.

## 2026-12-26 22:20 – chat: nové přístroje
- **dbx 160A** (7 ovladačů) a **Tube-Tech CL 1B** (9 ovladačů): profily, vlastní kresby panelu a nápověda ke všem ovladačům, vše podle oficiálních manuálů. Rozmístění orientační = ruční zadání, z fotky se zatím nečtou. Builder: `Tools/build_gear_2026_12.py`.
- **SSL 500 Bus Compressor** a **API 550A** vráceny do „plán“: oficiální manuály neuvádějí hodnoty přepínačů (SSL ATTACK/RATIO/RELEASE/HPF, API kmitočty pásem) a obchody se rozcházejí podle verze. Nejdřív najít oficiální specifikaci.
- Testy: 3131 OK, 0 selhalo; nápověda 182/182 ovladačů; profilů 21.

## 2026-12-26 21:05 – chat (DusiX: „začni tvořit databázi a přidávat další hardware“)
- Založena databáze `Data/hardware_db.json`: 19 hotových profilů a ~35 přístrojů v plánu.
- Rozpracováno v chatu: dbx 160A a Tube-Tech CL 1B (hotové, viz výš). SSL a API 550A jsou zase volné.
- Naplánované běhy: vezměte si další položky se stavem „plán“ a stav v databázi přepište na „rozpracováno – běh <čas>“ hned v prvním pushi.
