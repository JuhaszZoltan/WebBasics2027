# 2. Linkek és képek

| | |
|---|---|
| **Témakör** | hivatkozások, elérési út, képek, képaláírás |
| **Előfeltétel** | 1. fejezet: a Pixelpince kezdőlapja |
| **Törzsfeladatok** | 2.1–2.5. |
| **Becsült idő** | 90–120 perc |
| **Mintakód** | [`samples/ch02`](samples/ch02) |

A web attól web, hogy az oldalai egymásra mutatnak. Ebben a fejezetben elkészül a második oldal, a gépek képtára, és összekötöd a kezdőlappal.

![A gépek oldala két képpel és képaláírással](img/ch02-machines.png)

## 2.1. A képek a helyükre kerülnek

**Cél:** rend a mappában, mielőtt több fájlod lenne.

1. Töltsd le a jegyzet fájljait (**WebBasicsFiles2027**) a [legfrissebb kiadás](https://github.com/JuhaszZoltan/WebBasics2027/releases/latest) oldaláról, és csomagold ki.
2. A [`pixelpince`](files/pixelpince) mappából másold a saját mappádba az `images` mappát.
3. Hozz létre egy új, üres fájlt `machines.html` néven.

```text
pixelpince
├─ images
│  ├─ cellar.jpg
│  ├─ logo.png
│  ├─ machine-jump.jpg
│  ├─ machine-space.jpg
│  └─ …
├─ index.html
└─ machines.html
```

A képek külön mappában vannak, a HTML-fájlok a főmappában.

## 2.2. Kép az oldalon

**Cél:** a pince képe a kezdőlapon.

Az első két bekezdés közé, a `<h2>` elé írd:

```html
<img src="images/cellar.jpg" alt="Téglafalú pince öt játékgéppel" width="800" height="350">
```

> **Új elem: `img`**
>
> Üres elem: nincs záró címkéje.
>
> - `src` (source): melyik fájl a kép.
> - `alt` (alternative text): mit ábrázol. Ezt olvassa fel a képernyőolvasó, és ez jelenik meg, ha a kép nem tölthető be. **Kötelező.** Ne azt írd, hogy „kép”, hanem azt, ami rajta van. A csak díszítő képnél üres: `alt=""`.
> - `width`, `height`: a méret képpontban, mértékegység nélkül. A kettő aránya egyezzen a kép arányával, különben torzul. Ha megadod, a böngésző már a kép letöltése előtt fenntartja a helyét, és nem ugrál a szöveg.
>
> Ha a kép fölé vitt egérnél szöveget szeretnél, arra a `title` attribútum való. Az `alt`-ot nem helyettesíti. Bővebben: [HTML images](https://www.w3schools.com/html/html_images.asp) (W3Schools).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az oldalt. | A pince képe a `h1` alatti bekezdés után látszik. |
| A `src`-ben elrontasz egy betűt. | A kép helyén egy törött ikon és az `alt` szövege jelenik meg. |
| A `height` értékét 100-ra állítod. | A kép összenyomódik. Állítsd vissza! |
| Törlöd a `height` attribútumot. | A kép arányos marad: a hiányzó méretet a böngésző kiszámolja. |

> **Háttér: hogyan került kép a webre?**
>
> 1993 februárjában egy huszonegy éves amerikai egyetemista, Marc Andreessen levelet írt a webfejlesztők közös levelezőlistájára: új címkét javasolt `IMG` néven, egy `SRC` tulajdonsággal, záró címke nélkül. A listán hosszú vita indult. Volt, aki általánosabb megoldást szeretett volna, amely nemcsak képet, hanem bármilyen fájlt be tud ágyazni.
>
> Andreessen közben elkészült a saját böngészőjével, a Mosaic-kal, és abban már ez működött. Az emberek elkezdték használni, így az `img` maradt, és azóta is pontosan úgy írjuk, ahogy abban a levélben állt. (Az eredeti levél: [www-talk, 1993](https://lists.w3.org/Archives/Public/www-talk/1993JanFeb/0182.html).)

## 2.3. Elérési út

A `src="images/cellar.jpg"` a képhez vezető **elérési út** (path). Ez a leggyakoribb hibaforrás kezdőknél, ezért érdemes rászánni pár percet.

| Írásmód | Jelentése | Példa |
|---|---|---|
| `logo.png` | ugyanabban a mappában, ahol a HTML-fájl van | `src="logo.png"` |
| `images/logo.png` | lépj be az `images` mappába | `src="images/logo.png"` |
| `../logo.png` | lépj egy mappával feljebb | `src="../logo.png"` |
| `/images/logo.png` | a webhely gyökerétől indulva | csak szerverrel működik, dupla kattintással nem |
| `https://…` | teljes cím: egy másik webhely fájlja | `href="https://…"` |

Az első három a **relatív** út: a mostani fájl helyétől számít. A saját fájljaidra mindig így hivatkozz, perjellel (`/`), nem a Windowsban megszokott `\` jellel.

> **Tipikus hiba: `C:\Users\…`**
>
> Ha a kódodban `C:\` vagy `file:///` szerepel, az oldal csak a te gépeden működik. A vizsgán ez azt jelenti, hogy a javító gépén nem lesznek képek.

## 2.4. Link másik oldalra

**Cél:** a kezdőlapról át lehet menni a gépekhez, és vissza.

1. A `machines.html` fájlban készítsd el a vázat a szokásos módon. A `<title>` legyen `Gépek – Pixelpince`.
2. A `<head>` végére, **mindkét** oldalon, írd be a böngészőfül ikonját:

```html
<link rel="icon" href="images/logo.png">
```

3. A `<body>` elejére, szintén mindkét oldalon, írd be a két linket:

```html
<body>
  <p>
    <a href="index.html">Kezdőlap</a>
    <a href="machines.html">Gépek</a>
  </p>
```

> **Új elem: `a`**
>
> Az `a` (anchor) **hivatkozás**, köznapi nevén link.
>
> - `href`: hova visz. Lehet a saját oldalad (`machines.html`), másik webhely (`https://…`) vagy e-mail-cím (`mailto:…`).
> - `target="_blank"`: új lapon nyílik meg. Csak külső oldalnál használd, akkor is ritkán.
> - A két címke közé az kerül, amire kattintani lehet. Legyen beszédes: „nézd meg a gépeinket”, ne „kattints ide”.

4. A szövegben is elhelyezhetsz linket, és a kép is lehet link, ha az `<img>`-et az `<a>`-ba teszed. A „Mi vár odalent?” bekezdésének a végére kerül:

```html
Nézd meg <a href="machines.html">a gépeinket</a>!</p>
```

5. A bajnokságra e-mailben lehet jelentkezni. Ez a kezdőlap utolsó bekezdése, a sorsolás alatt:

```html
<p>Jelentkezés: <a href="mailto:bajnoksag@pixelpince.example">bajnoksag@pixelpince.example</a></p>
```

6. A gépek oldalán pedig egy külső oldalra is hivatkozol:

```html
<h1>A gépeink</h1>
<p>Honnan jöttek a pénzbedobós gépek? Olvass utána:
  <a href="https://hu.wikipedia.org/wiki/Játéktermi_játék" target="_blank">játéktermi játék</a>
  (Wikipédia).</p>
```

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A kezdőlapon a „Gépek” linkre kattintasz. | A gépek oldala nyílik meg, ugyanazon a lapon. |
| Onnan a „Kezdőlap”-ra kattintasz. | Visszajutsz. |
| A „játéktermi játék” linkre kattintasz. | A Wikipédia új lapon nyílik meg. |
| Az e-mail-címre kattintasz. | A levelezőprogram nyílna meg. Ha a gépeden nincs beállítva, lehet, hogy semmi nem történik. |
| Megnézed a böngészőfület. | A sárga szellem ikonja látszik a cím előtt. |

> **Jó tudni: miért lila?**
>
> A meglátogatott linket a böngésző lilával, az újat kékkel mutatja. Ez is az alapstílus része, a 7. fejezetben átszínezed.

## 2.5. Kép aláírással

**Cél:** a gépek képei, mindegyik alatt a nevük és egy mondat.

```html
<figure>
  <img src="images/machine-space.jpg" alt="Kék játékgép, a képernyőjén pixeles űrlények" width="400" height="300">
  <figcaption>Űrkapitány: lődd le a sorban ereszkedő űrlényeket!</figcaption>
</figure>
```

> **Új elem: `figure` és `figcaption`**
>
> A `figure` olyan ábra, amelynek aláírása van; az aláírás a `figcaption`. Így nemcsak az ember látja, hogy a két dolog összetartozik, hanem a kereső és a képernyőolvasó is.

Készítsd el a másik gépet is: a kép `machine-jump.jpg`, az aláírás *Banánugró: szedd össze a banánt, mielőtt a majom észrevesz!*. Az `alt` szövegét te írd meg.

Végül a hátralévő három gép, ugyanígy. A 4. fejezettől mind az öt kell:

| Kép | Aláírás |
|---|---|
| `machine-race.jpg` | Neon Rali: előzz, fékezz, és ne nézd a naplementét! |
| `machine-maze.jpg` | Labi 8: egyél meg minden pöttyöt, de a szellemet kerüld el! |
| `machine-pinball.jpg` | Holdfény: tartsd játékban a golyót, ameddig csak bírod! |

**Továbbfejlesztési lehetőségek:**

- A kezdőlap képére kattintva is a gépek oldala nyíljon meg.
- Írd meg, mi látszik, ha az `<img>`-ből kihagyod az `alt`-ot, és a kép nem tölthető be.

## Mit látsz?

Az alábbi fájlszerkezetben a `rules.html` a `pages` mappában van. Melyik `src` helyes a logóhoz?

```text
pixelpince
├─ images
│  └─ logo.png
└─ pages
   └─ rules.html
```

a) `images/logo.png` b) `../images/logo.png` c) `pages/images/logo.png` d) `..\images\logo.png`

## Gyakorló feladatok

### 2/1. A belső bolygók ★☆☆

**Kapott fájlok:** [`files/02-1-planets`](files/02-1-planets): [`texts.txt`](files/02-1-planets/texts.txt), [`images`](files/02-1-planets/images) mappa négy képpel

![Négy bolygó képe egymás alatt, mindegyik alatt felirattal](img/t02-1.png)

1. Minden kép `figure`, felirattal. 200 képpont széles és magas.
2. Az `alt` azt írja le, ami a képen **látszik**. A bolygó neve már ott van a feliratban.
3. A „Naprendszer” szó a magyar Wikipédia szócikkére mutat, és új lapon nyílik.
4. A Föld képe is legyen link: a Vénuszra kattintva ne történjen semmi, a Földre kattintva nyíljon meg a hazád Wikipédia-szócikke.

### 2/2. Kirándulás három mappában ★★☆

Az osztálykirándulás oldalai mappákba vannak rendezve, és minden linknek működnie kell.

**Kapott fájlok:** [`files/02-2-trip`](files/02-2-trip): [`texts.txt`](files/02-2-trip/texts.txt), [`photos`](files/02-2-trip/photos) mappa két képpel

```text
02-2-trip
├── index.html
├── photos
│   ├── castle.jpg
│   └── lake.jpg
└── places
    ├── castle.html
    └── lake.html
```

![A vár oldala: link a kezdőlapra, címsor, nagy kép, link a tóhoz](img/t02-2.png)

1. Készítsd el a három oldalt a fenti helyükön, a képeket ne mozgasd.
2. A kezdőlapon a két kép 320 képpont széles, és maga a kép a link.
3. A vár és a tó oldala egymásra is, a kezdőlapra is mutat.
4. Nevezd át a szülőmappát, és próbáld végig újra. Ha most elromlott valami, egy abszolút útvonal maradt benne.

**Fejtörő:** miért más a kép útvonala az `index.html`-ben, mint a `castle.html`-ben?

**A saját oldaladon:** legyen egy `hobby.html` nevű második oldal is, két képpel, és kösd össze a kettőt. Ha nem saját fotó, az aláírásban szerepeljen a szerzője.

## Összefoglalás

- `<img src="…" alt="…">`: a kép; az `alt` kötelező.
- `<a href="…">…</a>`: a link; a `target="_blank"` új lapot nyit.
- A saját fájljaidra relatív úttal hivatkozz: `mappa/fájl`, felfelé `../`.
- `<figure>` + `<figcaption>`: kép az aláírásával.

> **Vizsgaszemmel**
>
> - Minden képhez írj `alt`-ot, akkor is, ha a feladat nem említi: a validátor hibának veszi a hiányát.
> - A feladat gyakran pontosan megadja, hogy egy link új lapon nyíljon-e. A `target="_blank"` külön pontot érhet.
> - Mielőtt beadod, másold át az egész mappát egy másik helyre, és nyisd meg onnan. Ha minden kép megvan, az útvonalaid jók.
