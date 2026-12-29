# 14. Reszponzív oldal

| | |
|---|---|
| **Témakör** | viewport, rugalmas képek, médialekérdezés, töréspont, mobile first |
| **Előfeltétel** | 13. fejezet |
| **Törzsfeladatok** | 14.1–14.5. |
| **Becsült idő** | 90–120 perc |
| **Mintakód** | [`samples/ch14`](samples/ch14) |

A **reszponzív** (responsive) oldal alkalmazkodik ahhoz, amin nézik. Nem készül külön telefonos és külön asztali változat: ugyanaz a HTML, ugyanaz a CSS, csak a szabályok egy része a képernyő szélességétől függ.

![A gépek oldala telefonon: egy oszlop](img/ch14-phone.png)

![Ugyanaz az oldal tableten: két oszlop, egysoros fejléc](img/ch14-tablet.png)

> **Háttér: egy cikk, amely nevet adott neki**
>
> 2010-ben már sokan interneteztek telefonról, és a cégek külön mobilos oldalt készítettek, külön címmel. Ethan Marcotte webtervező az *A List Apart* magazinban azt írta: ez nem tartható, mert minden évben új képernyőméretek jönnek. Az építészetből vett kifejezéssel azt javasolta, hogy a felület **válaszoljon** (respond) a körülményekre.
>
> Három hozzávalót nevezett meg: folyékony rács, rugalmas képek, médialekérdezések. Mindhárom létezett már. Az újdonság az volt, hogy együtt használta őket, és nevet adott nekik. Ebben a fejezetben pontosan ezzel a hárommal dolgozol. (Forrás: [Responsive Web Design](https://alistapart.com/article/responsive-web-design/), 2010. május 25.)

## 14.1. Nézd meg telefonként

**Cél:** látod a hibát, mielőtt javítod.

1. Nyisd meg a gépek oldalát, **F12**, majd kattints a telefon ikonra (**Ctrl+Shift+M**).
2. Fent válassz egy készüléket, vagy húzd a szélét a kívánt szélességre.
3. Nézd végig mindhárom oldalt 390 képpont szélességben. Mi nem fér el? Mi túl kicsi?

> **Új elem: a viewport**
>
> A **viewport** az oldalból látható terület. A telefonok az oldalt eredetileg 980 képpont szélesnek képzelték, és lekicsinyítették. Ezt kapcsolja ki az 1. fejezet óta ott lévő sor:
>
> ```html
> <meta name="viewport" content="width=device-width, initial-scale=1">
> ```
>
> „A szélesség legyen a készülék szélessége, a nagyítás egyszeres.” Töröld próbaképp: a telefonos nézetben minden apró lesz.

## 14.2. Rugalmas képek, táblázatok

A 800 képpontos kép kilóg a 390 képpontos kijelzőről. Két sor megoldja:

```css
img {
  max-width: 100%;
  height: auto;
}
```

A kép kisebb lehet az eredetinél, nagyobb nem, és az aránya megmarad. Ez a szabály szinte minden oldalon ott van.

Két további szabály ugyanide, ami szintén kilóghat egy keskeny kijelzőről. A `section` és az `a` meglévő szabálya marad, ezek **hozzájuk adódnak**:

```css
section {
  overflow-x: auto;
}

a {
  overflow-wrap: anywhere;
}
```

Az első miatt a széles táblázat a saját szakaszán belül görgethető, nem az egész oldal. A második megengedi, hogy a hosszú e-mail-cím a közepén is új sorba törjön.

## 14.3. Mobile first

**Cél:** az alapszabályok a telefonra szólnak, a nagyobb képernyő kapja a kiegészítést.

![A dobozok telefonon egymás alatt, nagy képernyőn részben egymás mellett](img/mobile-first.svg)

> **Új elem: mobile first**
>
> Előbb a **legkisebb** képernyőre tervezel, aztán bővíted. Telefonon minden egymás alatt van, és ez a böngésző alapviselkedése: kevesebb szabály kell. A nagyobb képernyőn **hozzáadsz** oszlopokat, ahelyett hogy a kicsin visszavonnád őket.
>
> Ugyanez tágabban a **fokozatos bővítés** (progressive enhancement): az alap mindenkinél működik, a jobb böngésző vagy nagyobb képernyő többet kap.

Írd át az alapszabályokat a telefonhoz: kisebb címsorok, középre zárt fejléc megtapadás nélkül (sok helyet venne el), és a képtár egyetlen oszlop. A változó szabályok lejjebb vannak, ezeket pedig töröld:

- a `.gallery` szabályából a `grid-template-columns` sort;
- a `header` szabályából a `position`, a `top` és a `z-index` sort, valamint a három flexes sort (`display`, `align-items`, `gap`);
- a `nav { margin-left: auto; }` szabályt;
- a `section` szabályából a `scroll-margin-top` sort. A `padding` itt `1rem` legyen.

A nagyobb képernyőn ezek visszajönnek a 14.4. részben. A változó szabályok:

```css
h1 {
  font-size: 1.75rem;
}

h2 {
  font-size: 1.5rem;
}
```

```css
header {
  color: white;
  background-color: #1b1b3a;
  padding: 1rem;
  border-bottom: 6px solid #ff6b35;
  text-align: center;
}
```

```css
nav ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
}
```

```css
.gallery {
  display: grid;
  gap: 1.5rem;
}
```

## 14.4. Médialekérdezés

**Cél:** 768 képponttól két, 992-től három oszlop.

A `style.css` **végére**:

```css
@media (min-width: 768px) {
  h1 {
    font-size: 2.5rem;
  }

  h2 {
    font-size: 1.75rem;
  }

  header {
    display: flex;
    align-items: center;
    gap: 1rem;
    position: sticky;
    top: 0;
    z-index: 10;
  }

  nav {
    margin-left: auto;
  }

  section {
    padding: 1.5rem;
    scroll-margin-top: 7rem;
  }

  .gallery {
    grid-template-columns: repeat(2, 1fr);
  }
}
```

```css
@media (min-width: 992px) {
  .gallery {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

> **Új elem: `@media`**
>
> A **médialekérdezés** (media query) egy feltétel: a kapcsos zárójelben lévő szabályok csak akkor érvényesek, ha igaz.
>
> - `(min-width: 768px)`: 768 képpont **és fölötte**. Mobile first oldalon ezt használod.
> - `(max-width: 767px)`: legfeljebb 767 képpont. Akkor kell, ha a nagy képernyőből indulsz ki.
> - `(min-width: 768px) and (max-width: 991px)`: egy tartomány.
> - `print`: nyomtatáskor.
>
> Az a szélesség, ahol az elrendezés vált, a **töréspont** (breakpoint).
>
> A blokk a stíluslap **végén** legyen. A médialekérdezés nem ad nagyobb fajsúlyt, így egyforma szelektornál az utolsó szabály győz.

![Az elterjedt töréspontok: 576, 768, 992, 1200, 1400](img/breakpoints.svg)

Ezeket az értékeket a Bootstrap használja, és sokan mások is. Nem törvény: ott legyen töréspont, ahol a **te** tartalmad kezd rosszul kinézni.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 390 képpont szélesen nézed a képtárat. | Egy oszlop, a fejléc középen, és görgetéskor eltűnik. |
| 767-ről 768 képpontra lépsz. | Két oszlop, a menü jobbra ugrik, a fejléc megtapad. |
| 992 képpontnál. | Három oszlop. |
| Bármelyik oldalon, 320 képpontnál. | Nincs vízszintes görgetősáv. |

## 14.5. Nyomtatás

Ki nyomtat ma weboldalt? Például aki a nyitvatartást kiteszi a hűtőre.

```css
@media print {
  nav,
  .to-top {
    display: none;
  }

  body {
    background-color: white;
  }
}
```

Nézd meg az eredményt a nyomtatási képen (**Ctrl+P**).

> **Tipikus hiba: vízszintes görgetősáv telefonon**
>
> Valami szélesebb a képernyőnél. A gyanúsítottak: rögzített szélesség (`width: 960px` a `max-width` helyett), `max-width` nélküli kép, széles táblázat, hosszú, törhetetlen szó. A DevToolsban vidd végig az egeret a fa sorain: amelyik kilóg, az lesz.

## Mi lesz az eredmény?

```css
p {
  color: black;
}

@media (min-width: 600px) {
  p {
    color: blue;
  }
}

@media (min-width: 900px) {
  p {
    color: red;
  }
}
```

Milyen színű a szöveg 500, 600, 800 és 1000 képpontnál? És ha a két `@media` blokkot felcseréled?

## Gyakorló feladatok

### 14/1. Pocsolya Fesztivál ★★★

**Kapott fájlok:** [`files/14-1-festival`](files/14-1-festival): [`texts.txt`](files/14-1-festival/texts.txt), [`images`](files/14-1-festival/images) mappa

![A fesztivál oldala széles képernyőn: nagy fejléckép, alatta három hasáb](img/t14-1.png)

Írd **mobile first** módon: az alap a telefon, a médialekérdezések csak hozzátesznek.

1. Telefonon minden egymás alatt, a főcím `2rem`.
2. 600 képponttól a két nap egymás mellett, a jegyek alattuk teljes szélességben.
3. 900 képponttól három hasáb, a fejléckép magasabb, a főcím `3.5rem`. A 600-nál megadott `span 2` itt is érvényes: vedd vissza (`grid-column: span 1`).
4. A cím mögött 75%-os sötét doboz van, hogy a kép fölött is olvasható maradjon.
5. Próbáld ki 320, 599, 600, 899 és 900 képpont szélességben. Miért pont ezekben?

### 14/2. Nyomtatható recept ★★☆

**Kapott fájlok:** [`files/14-2-recipe`](files/14-2-recipe): [`texts.txt`](files/14-2-recipe/texts.txt), [`images`](files/14-2-recipe/images) mappa

![Palacsintarecept: menü, bal oldalt kép, jobb oldalt a hozzávalók, alattuk a lépések](img/t14-2.png)

1. A kép soha nem szélesebb a helyénél, és az aránya megmarad.
2. 768 képponttól a kép és a hozzávalók egymás mellett vannak, addig egymás alatt.
3. Nyomtatásban (**Ctrl+P**, az előnézet elég) nincs menü és nincs kép, a címsorok feketék.
4. Az egész recept férjen el egy lapon.

**A saját oldaladon:** tedd reszponzívvá: 768 képpont alatt minden egymás alatt, fölötte a képed a szöveg mellett.

## Összefoglalás

- `<meta name="viewport" …>` nélkül nincs reszponzív oldal.
- `img { max-width: 100%; height: auto; }`
- Mobile first: az alap a telefon, `@media (min-width: …)` bővíti.
- A médialekérdezések a stíluslap végére kerülnek.

> **Vizsgaszemmel**
>
> - Az alapvizsga feladata reszponzív oldalt kér, megadott törésponttal. A „768 képpont alatt” `max-width: 767px`, a „768 képponttól” `min-width: 768px`. Az egy képpontos eltérés is számíthat.
> - Ne bízd a végére: minden kész rész után nézd meg keskenyen is.
> - Ha a feladat megengedi a Bootstrapet, a töréspontokat az osztálynevek intézik helyetted. Erről szól a következő fejezet.
