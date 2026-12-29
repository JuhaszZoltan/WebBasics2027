# Weboldalak készítése kezdőknek

Magyar nyelvű jegyzet és feladatgyűjtemény HTML-ről, CSS-ről és Bootstrapről, teljesen kezdőknek. Előismeret nem kell.

Végig egy kitalált játékterem, a **Pixelpince** oldala épül. Mellette minden fejezet végén két-három **önálló kis feladat** áll: elveszett macska, buszmenetrend, fesztivál, kiadó lakás. A jegyzet az informatikai ágazati alapvizsga weboldalas feladatáig tart, három teljes, 40 pontos feladatsorral.

A folytatása a [JavaScript-jegyzet](https://github.com/JuhaszZoltan/JavaScriptBasics2027), amely az Angular-, a Web API- és az MVC-jegyzethez vezet.

![A Pixelpince oldala](img/ch17.png)

**Verzió:** 0.19.1 (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/WebBasics2027/releases/latest

A kiadás oldaláról letölthető:

- a teljes jegyzet PDF-ben (`WebBasicsNotes…`),
- a kommentelt mintakód (`WebBasicsSamples…`): a jegyzet a fájlok nevével és sorszámaival hivatkozik rá,
- a feladatokhoz kapott fájlok (`WebBasicsFiles…`).

## Fejezetek

| # | Fejezet | Miről szól? | Állapot |
|---|---|---|---|
| 0 | [Mi történik, amikor megnyitsz egy weboldalt?](00-how-the-web-works.md) | mi történik egy oldal megnyitásakor; eszközök | lektorálásra vár |
| 1 | [Az első weboldal](01-first-page.md) | váz, címsorok, bekezdések, kiemelés | lektorálásra vár |
| 2 | [Linkek és képek](02-links-and-images.md) | elérési út, `img`, `a`, `figure` | lektorálásra vár |
| 3 | [Listák és táblázatok](03-lists-and-tables.md) | `ul`, `ol`, `table`, összevont cella | lektorálásra vár |
| 4 | [Az oldal szerkezete](04-page-structure.md) | szemantikus elemek, `div`, `span`, `id`, `class` | lektorálásra vár |
| 5 | [Hibakeresés](05-finding-errors.md) | validátor, fejlesztői eszközök | lektorálásra vár |
| 6 | [Git, GitHub és csapatmunka](06-git-and-teamwork.md) | verziókezelés, GitHub Pages, csapatmunka | lektorálásra vár |
| 7 | [CSS: az első stíluslap](07-css-first-steps.md) | szabály, szelektor, fajsúly, színek | lektorálásra vár |
| 8 | [Szöveg és betűk](08-text-and-fonts.md) | betűk, mértékegységek, igazítás | lektorálásra vár |
| 9 | [A dobozmodell](09-box-model.md) | margó, belső margó, szélesség, reset | lektorálásra vár |
| 10 | [Szegély, árnyék, háttérkép](10-borders-and-backgrounds.md) | szegély, lekerekítés, árnyék, háttérkép | lektorálásra vár |
| 11 | [Megjelenítés és lebegtetés](11-display-and-float.md) | `display`, `float`, körbefolyás | lektorálásra vár |
| 12 | [Pozíció](12-position.md) | `absolute`, `fixed`, `sticky`, `z-index` | lektorálásra vár |
| 13 | [Flexbox és Grid](13-flexbox-and-grid.md) | rugalmas sorok, rácsok | lektorálásra vár |
| 14 | [Reszponzív oldal](14-responsive-page.md) | médialekérdezés, mobile first, nyomtatás | lektorálásra vár |
| 15 | [Bootstrap I.: konténer, rács, segédosztályok](15-bootstrap-grid.md) | konténer, rács, segédosztályok | lektorálásra vár |
| 16 | [Bootstrap II.: menü, fejléckép, gombok](16-bootstrap-navbar-and-buttons.md) | navigációs sáv, fejléckép, gombok | lektorálásra vár |
| 17 | [Bootstrap III.: kártya, táblázat, figyelmeztetés](17-bootstrap-cards-and-tables.md) | kártya, táblázat, lista, figyelmeztetés | lektorálásra vár |
| 18 | [Ismerkedés a JavaScripttel](18-meet-javascript.md) | beágyazás, konzol, az első program | lektorálásra vár |
| 19 | [Felkészülés az alapvizsgára](19-exam-preparation.md) | időbeosztás, ellenőrzőlista, három feladatsor | lektorálásra vár |
| A | [Követelmények és fejezetek](appendix-a-requirements.md) | KKK, PTT és a mai gyakorlat | lektorálásra vár |
| B | [Fogalomtár](appendix-b-glossary.md) | magyar és angol szakkifejezések | lektorálásra vár |
| C | [Válaszok és megoldások](appendix-c-solutions.md) | válaszok a kérdésekre; hol van a kódban a vizsgasorok elvárása | lektorálásra vár |

A jegyzet a Bootstrap **5.3.9**-es változatával készült. Minden HTML- és CSS-minta átment a W3C ellenőrzőjén.

Az önálló feladatokhoz nincs közzétett megoldás: a képernyőképből, a követelményekből és a fejezet anyagából ellenőrizhetők.

## Mappák

| Hely | Mi van benne? |
|---|---|
| `00-….md` – `19-….md`, `appendix-….md` | a fejezetek és a függelékek |
| `samples` | kommentelt mintakód: a Pixelpince a fejezetek végén, a három vizsgasor teljes megoldása |
| `files` | amit a feladatokhoz kapsz: szövegek, képek, hibás oldalak |
| `img` | képernyőképek és ábrák |
| `tools` | a PDF elkészítése |

## A PDF elkészítése

Kell hozzá: Python 3, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) és a [JetBrains Mono](https://www.jetbrains.com/lp/mono/) betűtípus.

```sh
sh tools/build.sh
```

Az eredmény a `web-basics.pdf`: minden fejezet egy fájlban, borítóval.

## Verziószámozás

- **1.0:** minden fejezet kész és lektorált.
- **0.N:** N a legutolsó kész fejezet sorszáma.
- **0.N.x:** javítás a meglévő fejezetekben.

A jegyzet a mintakódra sorszámmal hivatkozik, ezért a kettő mindig ugyanabból a kiadásból való legyen.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). Az illusztrációk a jegyzethez készültek, ugyanazzal a licenccel felhasználhatók.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). A teljes szöveg a [LICENSE](LICENSE) fájlban van.
