# 5. Hibakeresés

| | |
|---|---|
| **Témakör** | HTML-ellenőrző, a hibaüzenetek olvasása, fejlesztői eszközök |
| **Előfeltétel** | 4. fejezet |
| **Törzsfeladatok** | 5.1–5.3. |
| **Becsült idő** | 60 perc |
| **Mintakód** | [`samples/ch05`](samples/ch05) |

A böngésző elnéző: a hibás HTML-ből is kirajzol valamit, és nem szól. Ezért látszik jónak olyan oldal is, amely egy másik böngészőben szétesik. Ebben a fejezetben megtanulod megtalálni, amit a böngésző elhallgat.

## 5.1. A validátor

**Cél:** egy hibás oldal minden hibáját megtalálod és kijavítod.

1. A `pixelpince` mappában hozz létre egy `records.html` fájlt, és másold bele ezt a kódot. Szándékosan hibás:

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
</head>
<body>
  <h1>Rekordok</h2>
  <img src="images/machine-maze.jpg">
  <ul>
    <p>A hét legjobbjai:</p>
    <li>Zsófi: 31 400 pont
    <li>Bence: 29 850 pont</li>
  </ul>
  <p>A lista <strong><em>minden</strong></em> vasárnap frissül.</p>
  <div id="rules">Csak saját eredmény ér.</div>
  <div id="rules">Döntetlennél a korábbi pont az első.</div>
</body>
</html>
```

2. Nyisd meg a böngészőben. Első ránézésre semmi baja.
3. Nyisd meg a [validator.w3.org/nu](https://validator.w3.org/nu/) oldalt. A *Check by* listában válaszd a *file upload* pontot, add meg a fájlt, és kattints a **Check** gombra. Ha egyszerűbb, a *text input* ponttal be is másolhatod a kódot.

> **Új elem: validátor**
>
> A **validátor** (validator) összeveti a kódodat a HTML szabványával, és felsorolja az eltéréseket. A piros **Error** hiba, a sárga **Warning** figyelmeztetés. Az **Info** csak megjegyzés. A Prettier például a `<br>`-t `<br />`-re írja át; a validátor megjegyzi, hogy a perjel fölösleges, de ez nem hiba.

A fenti kódra ezeket írja (a sorszámokat elhagytam):

| Üzenet | Mit jelent? | Javítás |
|---|---|---|
| Element “head” is missing a required instance of child element “title”. | nincs cím | `<title>` a `head`-be |
| End tag “h2” seen, but there were open elements. | `h1`-et nyitottál, `h2`-t zártál | `</h1>` |
| An “img” element must have an “alt” attribute… | nincs `alt` | `alt="…"` |
| Element “p” not allowed as child of element “ul”… | az `ul`-ben közvetlenül csak `li` lehet | a bekezdés a lista elé |
| End tag “strong” violates nesting rules. | a két elem keresztezi egymást | amit később nyitottál, azt zárd előbb |
| No “em” element in scope but a “em” end tag seen. | az előző hiba következménye | magától eltűnik |
| Duplicate ID “rules”. | kétszer ugyanaz az `id`; egy külön sor azt is megmondja, hol volt az első | más név, vagy `class` |
| Consider adding a “lang” attribute… | figyelmeztetés: hiányzik a nyelv | `<html lang="hu">` |

4. Javítsd ki a hibákat **fentről lefelé**, és minden javítás után ellenőrizd újra. Egy hiba gyakran több üzenetet okoz, ezért kettő-három javítás után a lista a felére csökkenhet.

A javított oldal:

```html
<body>
  <h1>Rekordok</h1>
  <img src="images/machine-maze.jpg" alt="Zöld játékgép, a képernyőjén labirintus">
  <p>A hét legjobbjai:</p>
  <ul>
    <li>Zsófi: 31 400 pont</li>
    <li>Bence: 29 850 pont</li>
  </ul>
  <p>A lista <strong><em>minden</em></strong> vasárnap frissül.</p>
  <div id="rules">Csak saját eredmény ér.</div>
  <div id="ties">Döntetlennél a korábbi pont az első.</div>
</body>
```

> **Jó tudni: amiről a validátor hallgat**
>
> A „Zsófi” sorból is hiányzik a `</li>`, mégsem szól érte: a szabvány megengedi, hogy a `li`, a `td` vagy a `p` záró címkéje elmaradjon. Ettől még **mindig írd ki**: aki a kódodat olvassa, nem fogja találgatni, szándékos volt-e.
>
> A validátor a tartalmat sem érti. Azt nem veszi észre, hogy a kép `alt` szövege „kép”, vagy hogy a link rossz oldalra mutat.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefuttatod a javított fájlt. | „Document checking completed. No errors or warnings to show.” |
| Ellenőrzöd a három oldaladat. | Egyik sem ad hibát. Ha igen, javítsd ki. |

A `records.html` csak gyakorlásra kellett: ha végeztél vele, töröld.

## 5.2. Kell-e mindig feltölteni?

Van gyorsabb út is. A VS Code-hoz és a böngészőkhöz is vannak bővítmények, amelyek helyben ellenőriznek; keress rá az Extensions panelen arra, hogy *html validate*. A vizsgán azzal kell boldogulnod, ami a gépen van, ezért a hivatalos oldalt is ismerd.

Szoktasd rá magad: **minden befejezett résznél ellenőrizz**, ne csak a végén. Három új sor között könnyebb megtalálni a hibát, mint háromszáz között.

## 5.3. A fejlesztői eszközök

**Cél:** megnézed, hogyan érti a böngésző az oldaladat, és kipróbálsz egy változtatást mentés nélkül.

1. Nyisd meg a kezdőlapot, kattints jobb gombbal a „Hírek” címsorra, és válaszd a *Vizsgálat* (Inspect) pontot. Ugyanez a billentyűzetről: **F12**.
2. Megnyílik a **fejlesztői eszköztár** (developer tools, DevTools). Az *Elements* (magyarul *Elemek*) fülön az oldal fája látszik, kijelölve a címsor.
3. Vidd az egeret a fa sorai fölé: az oldalon színes téglalap jelzi, melyik elemről van szó.
4. Kattints duplán a „Hírek” szóra a **fában**, írj be mást, és nyomj **Enter**t.

> **Új elem: a DevTools fülei**
>
> | Fül | Mire való? | Hol kell? |
> |---|---|---|
> | **Elements** | a fa és a CSS-szabályok | 7–17. fejezet |
> | **Console** | hibaüzenetek, JavaScript kipróbálása | 18. fejezettől |
> | **Network** | milyen fájlokat kért le az oldal, és mi lett velük | hiányzó képnél, stíluslapnál |
> | telefon ikon (**Ctrl+Shift+M**) | az oldal különböző képernyőméreteken | 14. fejezet |

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Átírod a szöveget a DevToolsban. | Az oldalon azonnal megváltozik. |
| Frissíted az oldalt (**F5**). | Visszaáll az eredeti: a DevTools **nem a fájlt** írja át, csak a megnyitott oldalt. |
| Elrontod egy kép nevét, mentesz, és megnézed a *Network* fület frissítés után. | A hibás fájl sora piros. Live Serverrel a *Status* oszlopban `404` áll: nincs ilyen fájl. (Dupla kattintással megnyitott oldalnál nincs szerver, ezért `404` sincs, csak hibaüzenet.) |

> **Tipikus hiba: „de hát kijavítottam!”**
>
> Ha a változás nem látszik, sorban nézd végig: elmentetted a fájlt? Azt a fájlt nézed, amelyiket szerkeszted? (A címsor megmutatja.) Nem a régi, elmentett változatot kapod? A **Ctrl+F5** mindent újra letölt.

## Kapott oldal

Öt hiba van benne. Keresd meg őket szemmel, és csak utána futtasd le a validátort. Mindegyiket megtalálja?

```html
<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="UTF-8">
  <title>Hangszertár</title>
</head>
<body>
  <h1>Kölcsönözhető hangszerek</h1>
  <table>
    <tr><th>Név</th><th>Díj</th></tr>
    <caption>Árak naponta</caption>
    <tr><td>Ukulele</td><td>500 Ft</td></tr>
    <tr><td>Cselló</td></tr>
  </table>
  <a href="contact.html>Kapcsolat</a>
  <p>Bővebben a <a href="#rules">szabályzatban</a>.</p>
  <h4>Nyitvatartás</h4>
</body>
</html>
```

## Gyakorló feladatok

### 5/1. Hibás heti menü ★★☆

A menza oldala „jónak látszik”. A validátor mást mond.

**Kapott fájlok:** [`files/05-1-menu-errors`](files/05-1-menu-errors): [`index.html`](files/05-1-menu-errors/index.html), [`images`](files/05-1-menu-errors/images) mappa

1. **Futtatás előtt** olvasd végig a kódot, és írd le, hány hibát látsz.
2. Futtasd le a validátort, és javíts **felülről lefelé**, minden javítás után újra ellenőrizve. Egy javítás néha több üzenetet is eltüntet.
3. A végén se hiba, se figyelmeztetés ne maradjon.
4. Készíts listát: mi volt a hiba, és mi a hivatalos üzenet hozzá.

### 5/2. Rejtett hibák ★★★

Ezt az oldalt valaki már rendbe tette, állítólag. Hét hiba van benne, és nem mindegyiket találja meg a validátor.

**Kapott fájlok:** [`files/05-2-hidden-errors`](files/05-2-hidden-errors): [`index.html`](files/05-2-hidden-errors/index.html), [`images`](files/05-2-hidden-errors/images) mappa

![A kutyás verseny oldala javítás után: menü, szabályok, kép, háromoszlopos táblázat](img/t05-2.png)

1. Kattints végig minden linket. Melyik nem azt csinálja, amit ígér?
2. Miért nem látszik a kép? A konzol és a *Network* fül megmondja.
3. Melyik sorban van több cella, mint a fejlécben? Egészítsd ki a táblázatot a kép szerint.
4. A kép leírása a validátornak megfelel. Neked is?
5. Telefonon apró betűkkel jelenik meg az oldal. Mi hiányzik a fejrészből?

**A saját oldaladon:** ellenőrizd mindkét oldalt. Írd fel a talált hibákat és a javításukat: ez lesz a saját hibalistád.

## Összefoglalás

- A böngésző nem szól a hibákért, a validátor igen: [validator.w3.org/nu](https://validator.w3.org/nu/).
- Fentről lefelé javíts, és ellenőrizz újra minden javítás után.
- **F12**: DevTools. Amit ott átírsz, frissítéskor elvész.

> **Vizsgaszemmel**
>
> - Az alapvizsgán a HTML-kód ellenőrzése a feladat része. Hagyj rá legalább öt percet, és ne az utolsó ötöt.
> - Ha a hiba üzenetét nem érted, nézd meg a sorszámot, **és az előtte lévő sort**: a lemaradt idézőjel vagy záró címke gyakran egy sorral feljebb van.
