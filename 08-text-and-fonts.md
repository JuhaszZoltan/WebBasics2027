# 8. Szöveg és betűk

| | |
|---|---|
| **Témakör** | betűtípus, méret, mértékegységek, igazítás, díszítés, listák stílusa |
| **Előfeltétel** | 7. fejezet: működő `style.css` |
| **Törzsfeladatok** | 8.1–8.5. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch08`](samples/ch08) |

Egy weboldal nagy része szöveg. Ha a betűk jók, az oldal fele már kész.

![A kezdőlap talpatlan betűkkel, középre zárt fejléccel, nagybetűs menüvel](img/ch08.png)

## 8.1. Betűtípus

**Cél:** az egész oldal talpatlan betűvel, kényelmesen olvasható méretben.

```css
body {
  color: #1b1b3a;
  background-color: #fff8e7;
  font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: 1.125rem;
  line-height: 1.6;
}
```

> **Új elem: `font-family`**
>
> Nem egy betűtípust adsz meg, hanem egy **listát**. A böngésző az elsőt használja, amelyik a látogató gépén megvan. A lista végén mindig általános név álljon:
>
> | Név | Milyen? |
> |---|---|
> | `sans-serif` | talpatlan, egyszerű vonalú; képernyőn ez a megszokott |
> | `serif` | talpas, mint a könyvekben |
> | `monospace` | minden betűje egyforma széles, mint a kódban |
>
> Ha a név több szóból áll, idézőjelbe kerül: `"Segoe UI"`.

> **Jó tudni: saját betűtípus**
>
> Ha olyan betűt szeretnél, amely a látogatónál nincs meg, le kell töltetned vele. Erre való a [Google Fonts](https://fonts.google.com/): kiválasztod a betűt, bemásolod a kapott `<link>` sort a `<head>`-be, és a nevét a `font-family` elejére írod. Ne vigyük túlzásba: oldalanként kettő bőven elég. A vizsgán ilyenkor a feladat megadja, honnan töltsd be.

## 8.2. Méret és mértékegység

A címsorok közös szabálya a `h3`-ra is kiterjed, és szorosabb sorközt kap:

```css
h1,
h2,
h3 {
  color: #7b2d8b;
  line-height: 1.2;
}

h1 {
  font-size: 2.5rem;
}

h2 {
  font-size: 1.75rem;
}

h3 {
  font-size: 1.25rem;
}
```

> **Új elem: mértékegységek**
>
> | Egység | Mihez képest? | Mire jó? |
> |---|---|---|
> | `px` | rögzített képpont | szegély, apró távolságok |
> | `rem` | a böngésző alapbetűmérete, többnyire 16 képpont | betűméret, térköz |
> | `em` | **ennek az elemnek** a betűmérete (`font-size` esetén a szülőé) | ami a betűvel együtt nőjön |
> | `%` | többnyire a szülő mérete | szélesség |
> | `vw`, `vh` | az ablak szélességének, magasságának 1%-a | teljes képernyős részek |
>
> Tehát `2.5rem` = 2,5 × 16 = 40 képpont. A tizedesjel **pont**, a szám és az egység közé nem kerül szóköz. Nulla után nem kell egység.

**Miért `rem`, ha a `px` egyszerűbb?** Aki rosszabbul lát, a böngészőjében nagyobb alapbetűt állít be. A `rem`-ben megadott méret ehhez igazodik, a `px`-ben megadott nem.

Az `em` csapdája, hogy egymásba ágyazva szorzódik. Ha a `li` betűje `0.9em`, a beágyazott listáé már 0,9 × 0,9 = 0,81-szeres lesz. A `rem` nem szorzódik.

> **Új elem: `line-height`**
>
> A sorok távolsága. Egység nélkül add meg: `1.6` azt jelenti, a betűméret 1,6-szerese. Folyó szövegnél 1,4 és 1,7 között kellemes, címsornál kevesebb kell.

## 8.3. Igazítás és díszítés

```css
header {
  text-align: center;
}

nav ul {
  list-style: none;
}

nav a {
  font-weight: 700;
  text-transform: uppercase;
  text-decoration: none;
  letter-spacing: 0.05em;
}

nav a:hover {
  text-decoration: underline;
}

figcaption,
caption {
  font-size: 0.9em;
  font-style: italic;
}

footer {
  font-size: 0.875rem;
  text-align: center;
}
```

> **Új elem: szövegtulajdonságok**
>
> | Tulajdonság | Értékei | Mit csinál? |
> |---|---|---|
> | `font-weight` | `normal` (400), `bold` (700), vagy szám | vastagság |
> | `font-style` | `normal`, `italic` | dőlt |
> | `text-align` | `left`, `center`, `right`, `justify` | igazítás; a `justify` sorkizárt |
> | `text-decoration` | `none`, `underline`, `line-through` | aláhúzás, áthúzás |
> | `text-transform` | `none`, `uppercase`, `lowercase`, `capitalize` | nagybetűssé alakít, a HTML-ben marad a rendes szöveg |
> | `letter-spacing` | például `0.05em` | a betűk közti plusz távolság |
> | `white-space` | `normal`, `nowrap`, `pre` | `nowrap`: nem törhet új sorba; `pre`: megtartja a szóközöket |
> | `list-style-type` | `disc`, `circle`, `square`, `decimal`, `none` | a felsorolás jele |
> | `list-style-position` | `outside`, `inside` | a jel a szövegen kívül (ez az alap) vagy a szöveg elején áll |
> | `cursor` | `default`, `pointer`, `not-allowed` | az egérmutató alakja |
>
> A `font` egyetlen sorban több mindent beállít: `font: italic 700 1.2rem/1.5 Georgia, serif`. A sorrend kötött, a méret és a betűtípus kötelező. Bővebben: [Styling text](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling) (MDN).

> **Tipikus hiba: a `text-align: center` nem mozdítja a képet, a táblázatot, a dobozt**
>
> A `text-align` az elemen **belüli** szöveget és sorközi elemeket igazítja, és a **szülőnek** adod meg. A logó azért kerül középre, mert a kép sorközi elem, és a szülője, a `header` kapta az igazítást. Magát a dobozt a margó viszi középre: a következő fejezetben megtanulod.

## 8.4. A listák és a pontszám

**Cél:** a menü pontok nélkül, a „Mit hozz magaddal?” lista négyzetekkel, a pontszám számológépszerű betűvel.

```css
.score {
  color: white;
  background-color: #1b1b3a;
  font-family: Consolas, Menlo, monospace;
  white-space: nowrap;
}
```

```css
#bring > ul {
  list-style-type: square;
}
```

A `>` miatt csak a külső lista kap négyzetet. (Szóközzel a belső is kapna.)

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed a menüt. | Nagybetűs, pontok nélkül. A forrásban kisbetűvel van. |
| Megnézed a `visit.html` listáját. | A külső elemek előtt négyzet, a belsők előtt karika. |
| Szűkíted az ablakot. | A „48 200 pont” soha nem törik ketté. |
| A böngésző beállításaiban megnöveled a betűméretet. | Minden szöveg arányosan nő. |

## 8.5. Függőleges igazítás

> **Új elem: `vertical-align`**
>
> Sorközi elemek és táblázatcellák függőleges helyzete. Értékei: `baseline` (az alapvonalon, ez az alap), `top`, `middle`, `bottom`.
>
> ```css
> td {
>   vertical-align: top;
> }
> ```
>
> Dobozok középre igazítására **nem** való: arra a Flexbox (13. fejezet).

## Mekkora?

A gyökér betűmérete 16 képpont. Számold ki, hány képpontos a három szöveg:

```css
section {
  font-size: 1.25rem;
}

section h2 {
  font-size: 2em;
}

section small {
  font-size: 0.8rem;
}
```

## Gyakorló feladatok

### 8/1. Meghívó ★☆☆

**Kapott fájl:** [`files/08-1-invitation`](files/08-1-invitation): [`texts.txt`](files/08-1-invitation/texts.txt)

![Rózsaszín hátterű meghívó középre igazított, talpas betűkkel](img/t08-1.png)

1. Talpas betűtípus, legalább egy tartalékkal és a megfelelő családnévvel a végén. Az alapméret `1.25rem`, a sorköz 1,8.
2. Minden középre igazítva.
3. A főcím **a kódban kisbetűs** („Tizenöt leszek”), a képernyőn nagybetűs, vékony és ritkított.
4. A dátum félkövér és aláhúzott, a megszólítás kisebb és dőlt.
5. A lista elől tűnjenek el a pontok, a link alól a vonal.

### 8/2. Akciós szórólap ★★☆

**Kapott fájl:** [`files/08-2-flyer`](files/08-2-flyer): [`texts.txt`](files/08-2-flyer/texts.txt)

![Zöldséges szórólapja: áthúzott régi árak, mellettük nagy piros új árak](img/t08-2.png)

1. A régi ár áthúzott és szürke, az új nagy, piros és félkövér. Két különböző elem legyen.
2. Az ár és a „Ft/kg” soha ne törjön ketté.
3. A jelmondat nagybetűs, a betűi között `0.3em` hely van.
4. Az apró betűs rész `0.75rem`, sorkizárt.
5. Kicsinyítsd le az ablakot. Hol rossz ötlet a sorkizárt szöveg?

**A saját oldaladon:** adj neki saját betűtípust, kényelmes sortávolságot, és jelek nélküli menüt.

## Összefoglalás

- `font-family`: lista, a végén általános név.
- Betűméretnek `rem`, sortávolságnak egység nélküli szám.
- `text-align` a szülőre kerül, és a benne lévő szöveget igazítja.
- Ami a kinézethez tartozik (nagybetű, aláhúzás), az a CSS dolga, ne a HTML-é.

> **Vizsgaszemmel**
>
> - A „sorkizárt” a `text-align: justify`. A „félkövér” a `font-weight: bold`. Ezeket a párokat tudd fejből.
> - Ha a feladat képpontban adja meg a méretet, úgy írd be, ahogy kéri, ne számold át.
> - A link aláhúzását a `text-decoration: none` veszi le, és a szabálynak a **linkre** kell vonatkoznia (`nav a`), nem a listára.
