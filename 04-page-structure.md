# 4. Az oldal szerkezete

| | |
|---|---|
| **Témakör** | szemantikus elemek, `div` és `span`, `id` és `class`, ugrás az oldalon belül |
| **Előfeltétel** | 3. fejezet: három oldal, szöveggel, képekkel, táblázatokkal |
| **Törzsfeladatok** | 4.1–4.5. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch04`](samples/ch04) |

Az oldalaidon minden megvan, de az elemek egyetlen hosszú sorban állnak. Most részekre osztod őket: fejléc, menü, tartalom, lábléc. A böngészőben ettől szinte semmi nem változik, a következő fejezetekben mégis ezen múlik minden.

![A kezdőlap részei: header, benne nav, alatta main három sectionnel, végül footer](img/layout.svg)

## 4.1. Fejléc, tartalom, lábléc

**Cél:** a kezdőlap négy nagy részre bontva.

1. Az oldal teteje, a logóval, a névvel és a menüvel, egy `<header>` elembe kerül. A menü ezen belül egy `<nav>`-ba:

```html
<header>
  <img src="images/logo.png" alt="A Pixelpince logója: sárga szellem" width="64" height="64">
  <h1>Pixelpince</h1>
  <nav>
    <ul>
      <li><a href="index.html">Kezdőlap</a></li>
      <li><a href="machines.html">Gépek</a></li>
      <li><a href="visit.html">Látogatás</a></li>
    </ul>
  </nav>
</header>
```

2. A teljes tartalom egy `<main>` elembe kerül.
3. A `<main>` után, a `</body>` elé jön a lábléc:

```html
<footer>
  <p>&copy; 2027 Pixelpince · Kőhíd utca 12.</p>
  <p><a href="#">Vissza az oldal tetejére</a></p>
</footer>
```

> **Új elem: szemantikus elemek**
>
> **Szemantikus** (semantic) az az elem, amelynek a neve elárulja a szerepét.
>
> | Elem | Szerepe |
> |---|---|
> | `header` | fejléc: logó, cím, menü |
> | `nav` | navigáció: a fontosabb linkek csoportja |
> | `main` | az oldal lényege; **oldalanként egy** |
> | `section` | egy témához tartozó rész, saját címsorral |
> | `article` | önmagában is érthető egység: hír, blogbejegyzés, termék |
> | `aside` | mellékes tartalom: ajánló, reklám, oldalsáv |
> | `footer` | lábléc: szerzői jog, elérhetőség |
>
> Bővebben: [HTML semantic elements](https://www.w3schools.com/html/html5_semantic_elements.asp) (W3Schools).

**Miért jó ez, ha nem látszik?**

- A képernyőolvasót használó ember egy gombnyomással a `main`-re ugorhat, és nem kell minden oldalon végighallgatnia a menüt.
- A kereső tudja, melyik a lényeg, és melyik a menü.
- Te is gyorsabban eligazodsz a kódban, és a CSS-ben is könnyebb rájuk hivatkozni.

> **Háttér: honnan jöttek ezek a nevek?**
>
> A HTML5 előtt mindenre `div`-et használtak, és a szerepét egy név árulta el: `<div id="header">`, `<div class="footer">`. A HTML megújításán dolgozó csoport 2004 körül ezekből a bevett szokásokból indult ki, amikor külön elemeket javasolt.
>
> Alig két évvel később a csoport vezetője, Ian Hickson a Google-nél megszámolta, milyen osztályneveket használnak a fejlesztők a valódi weboldalakon. A leggyakoribbak között ott volt a `footer`, a `header` és a `nav` is: a felmérés utólag igazolta, hogy jó neveket választottak. (Forrás: [webdesignerdepot.com](https://webdesignerdepot.com/the-harsh-truth-about-html5s-structural-semantics-part-1/).)

## 4.2. Szakaszok

**Cél:** a tartalom témánként egy-egy `section`.

```html
<section id="welcome">
  <h2>Mi vár odalent?</h2>
  <p>Retró játékterem a <strong>Kőhíd utca 12.</strong> alatti pincében.
    Egy zseton, egy joystick, és <em>megint</em> tizenkét éves vagy.</p>
  <img src="images/cellar.jpg" alt="Téglafalú pince öt játékgéppel" width="800" height="350">
  <p>Öt felújított játékgép, egy hűtő tele málnaszörppel,
    és egy tábla, amelyen a heti rekordok állnak.
    Ha versenyeznél, nézd meg <a href="#cup">a szombati bajnokságot</a>!</p>
</section>
```

Három szakasz lesz: `welcome`, `news`, `cup`. A `cup` a szombati bajnokságé: a címe itt már `h2`, alatta a sorsolásról szóló bekezdés. A jelentkezés sora a 4.3. részben kerül a végére. Az „Egy zseton, egy játék” rész kimarad. A hírek mindegyike önállóan is megállja a helyét, ezért `article`:

```html
<section id="news">
  <h2>Hírek</h2>
  <article>
    <h3>Megérkezett a Holdfény</h3>
    <p>Három hónapig javítottuk, most végre gurul benne a golyó.
      Új flipperünk rekordja <span class="score">48 200 pont</span>.</p>
  </article>
  <article>
    <h3>Málnaszörp-hét</h3>
    <p>Minden tíz zsetonhoz jár egy pohár szörp, amíg el nem fogy.</p>
  </article>
</section>
```

> **Jó tudni: `section` vagy `article`?**
>
> Tedd fel a kérdést: ha ezt a részt kivágnám, és egy másik oldalra tenném, értelmes maradna? Ha igen, `article`. Ha csak egy fejezete ennek az oldalnak, `section`. Ha egyik sem, csak formázás miatt kell összefogni néhány elemet, akkor `div`.

A gépek és a látogatás oldalát ugyanígy bontsd fel. Ott a fejlécben a „Pixelpince” sima bekezdés, a `<h1>` pedig a `<main>` elejére kerül („A gépeink”, „Látogatás”): minden oldalnak a saját témája a főcíme.

A szakaszok azonosítói, mert a következő fejezetek ezekre hivatkoznak:

| Oldal | Szakaszok |
|---|---|
| `machines.html` | `gallery`: „Képtár” címmel, benne mind az öt gép |
| `visit.html` | `prices`: a két táblázat; `play`: a számozott lista; `bring`: a „Mit hozz magaddal?” |

## 4.3. `div` és `span`

**Cél:** összefogsz és megjelölsz olyan részeket, amelyeknek nincs külön elemük.

Az első részlet a `cup` szakasz végére kerül, a második a Holdfényről szóló hírben van:

```html
<div class="notice">
  <p>A nevezés ingyenes, de csak 16 hely van.</p>
  <p>Jelentkezés: <a href="mailto:bajnoksag@pixelpince.example">bajnoksag@pixelpince.example</a></p>
</div>
```

```html
<p>Három hónapig javítottuk, most végre gurul benne a golyó.
  Új flipperünk rekordja <span class="score">48 200 pont</span>.</p>
```

> **Új elem: `div` és `span`**
>
> Egyiknek sincs jelentése: arra valók, hogy a CSS vagy a JavaScript meg tudja fogni, ami bennük van.
>
> - A `div` (division) **blokk**: új sorban kezdődik, és teljes szélességű. Több elemet fog össze.
> - A `span` **sorközi**: a szöveg egy darabját jelöli meg, sortörés nélkül.
>
> Először mindig szemantikus elemet keress, és csak akkor használj `div`-et, ha nincs megfelelő.

> **Új elem: `id` és `class`**
>
> - Az `id` egyedi azonosító: egy oldalon **egyszer** szerepelhet. Mint a rendszám.
> - A `class` osztály: akárhány elemen szerepelhet, és egy elemnek több is lehet, szóközzel elválasztva: `class="notice big"`. Mint a „piros autók”.
>
> Mindkettő bármilyen elemen állhat. A nevük angol, kisbetűs, kötőjeles legyen, és számítson a jelentése: `notice`, ne `red-box`. Ha holnap kékre fested, a `notice` akkor is igaz marad.

## 4.4. Ugrás az oldalon belül

**Cél:** egy link a kezdőlap tetejéről a bajnoksághoz visz.

Az `id` a horgony (0.2. rész). A link a `#` jellel hivatkozik rá:

```html
Ha versenyeznél, nézd meg <a href="#cup">a szombati bajnokságot</a>!</p>
```

| Írásmód | Hova visz? |
|---|---|
| `href="#cup"` | ezen az oldalon a `cup` azonosítójú elemhez |
| `href="index.html#cup"` | a kezdőlapra, azon belül a `cup` elemhez |
| `href="#"` | az oldal tetejére |

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Alacsonyra húzod a böngészőablakot, és a „szombati bajnokságot” linkre kattintasz. | Az oldal a bajnokság címéhez ugrik, a cím végén megjelenik a `#cup`. |
| A lábléc linkjére kattintasz. | Az oldal tetejére ugrasz. |
| A menü linkjeire kattintasz mindhárom oldalon. | Mindenhonnan mindenhova el lehet jutni. |

## 4.5. A fa

A böngésző az oldalt faként tárolja: minden elem benne van egy másikban, a `html` kivételével.

![A kezdőlap elemei faként: html alatt head és body, a body alatt header, main, footer](img/tree.svg)

> **Új elem: szülő, gyerek, testvér**
>
> - Ha a `main` közvetlenül tartalmazza a `section`-t, a `main` a **szülő** (parent), a `section` a **gyerek** (child).
> - A közös szülő gyerekei **testvérek** (sibling).
> - Ami bárhol lejjebb van, az **leszármazott** (descendant).
>
> Ezt a fát **DOM**-nak hívják (Document Object Model). A CSS ebben keres (7. fejezet), a JavaScript ezt alakítja át (18. fejezet).

## Mit látsz?

Rajzold le a fáját ennek a részletnek. Ki a `strong` szülője? Kik az `h3` testvérei?

```html
<article>
  <h3>Málnaszörp-hét</h3>
  <p>Minden tíz zsetonhoz jár <strong>egy pohár</strong> szörp.</p>
  <p>Amíg el nem fogy.</p>
</article>
```

## Kapott oldal

Írd át szemantikus elemekre. Melyik `div` maradhat?

```html
<div id="header">
  <p>Sakk-klub</p>
  <div class="menu">
    <a href="index.html">Kezdőlap</a>
    <a href="results.html">Eredmények</a>
  </div>
</div>
<div id="content">
  <div class="news">
    <h2>Új elnökünk van</h2>
    <p>Kovács Edit vette át a klub vezetését.</p>
  </div>
</div>
<div id="bottom">Kapcsolat: sakk@klub.example</div>
```

## Gyakorló feladatok

### 4/1. Könyvklub drótvázból ★★☆

A megrendelő csak egy vázlatot küldött. Találd meg, melyik doboz melyik elem!

**Kapott fájl:** [`files/04-1-book-club`](files/04-1-book-club): [`texts.txt`](files/04-1-book-club/texts.txt)

```text
+----------------------------------------------+
| Szamárfül könyvklub     Ezt olvassuk · Talál…|   fejléc, menü
+----------------------------------------------+
| Havonta egy könyv, …                         |   az oldal címe
| +------------------------------------------+ |
| | Ezt olvassuk                             | |   szakasz
| |  [ Nemo kapitány ]  [ Tanár úr kérem ]   | |   két önálló írás
| +------------------------------------------+ |
| | Találkozók                               | |   szakasz
| +------------------------------------------+ |
| | Hová lett?                               | |   mellékes
+----------------------------------------------+
| © 2027 Szamárfül könyvklub                   |   lábléc
+----------------------------------------------+
```

1. Minden dobozhoz a jelentése szerinti elemet válaszd. `div` csak egy helyen kell: az „Aki nem fejezte be…” bekezdés köré, `notice` osztállyal.
2. A „412 oldalból” rész kapjon `pages` osztályt, új sor nélkül.
3. A menü listában van, és a két szakaszra ugrik.
4. CSS nem kell. Az oldal most egyszerűen néz ki, a 13. fejezet után viszont pár perc alatt ilyenre alakítod, mint a vázlat.

### 4/2. Gyakori kérdések ★☆☆

**Kapott fájl:** [`files/04-2-faq`](files/04-2-faq): [`texts.txt`](files/04-2-faq/texts.txt)

![Számozott kérdéslista, alatta a kérdések egyenként, válasszal és visszalinkkel](img/t04-2.png)

1. A felső lista minden kérdése a saját válaszához ugrik.
2. Minden válasz alatt van egy link, amely az oldal tetejére visz.
3. Az azonosítók angolul, ékezet nélkül, és mindegyik más.
4. A lábléc e-mail-címére kattintva a levelező nyílik meg.

A próbához húzd kicsire az ablakot, különben nincs hová ugrani.

**A saját oldaladon:** legyen `header`, `nav`, `main`, legalább két `section` és `footer`.

## Összefoglalás

- `header`, `nav`, `main`, `section`, `article`, `aside`, `footer`: a nevük a szerepük.
- `div`: jelentés nélküli blokk, `span`: jelentés nélküli szövegdarab.
- `id`: egyszer egy oldalon, `class`: bárhányszor.
- `href="#azonosító"`: ugrás az oldalon belül.

> **Vizsgaszemmel**
>
> - A vizsgán **drótvázat** (wireframe) kapsz: egy vázlatos rajzot arról, mi hova kerül. Első lépésként írd rá a dobozokra, melyik lesz `header`, `nav`, `main`, `section`, `footer`.
> - A megadott `id` és `class` neveket pontosan úgy írd, ahogy a feladat kéri: a kapott CSS vagy a javítási útmutató ezekre épül.
> - Egy azonosító kétszer az oldalon validálási hiba, akkor is, ha minden jól néz ki.
