# 15. Bootstrap I.: konténer, rács, segédosztályok

| | |
|---|---|
| **Témakör** | CSS-keretrendszer, CDN, konténer, 12 oszlopos rács, térköz- és szövegosztályok |
| **Előfeltétel** | 14. fejezet: médialekérdezés, mobile first |
| **Törzsfeladatok** | 15.1–15.5. |
| **Becsült idő** | 2 × 90 perc |
| **Mintakód** | [`samples/ch15`](samples/ch15) |

Az előző nyolc fejezetben mindent magad írtál meg. Most megnézed, hogyan megy ugyanez **kész osztályokkal**.

![A Pixelpince Bootstrappel: a hírek 8 és 4 oszlopon, a gépek négyesével](img/ch15.png)

## 15.1. Mi az a Bootstrap?

A **Bootstrap** egy CSS-**keretrendszer** (framework): egy több ezer soros, kipróbált stíluslap és hozzá egy kevés JavaScript. Te csak osztályneveket írsz a HTML-be.

| Előnye | Hátránya |
|---|---|
| gyors: egy menü vagy kártya percek alatt kész | ha nem írsz hozzá saját stílust, a te oldalad is olyan lesz, mint mindenki másé |
| a reszponzív viselkedés be van építve | sok osztály kerül a HTML-be |
| minden böngészőben egyformán működik | a felét soha nem használod, mégis letöltődik |
| csapatban mindenki ugyanazokat a neveket ismeri | ha nem érted a CSS-t alatta, nem tudod megjavítani |

Ezért jött a CSS előbb. Amit eddig tanultál, az a Bootstrap „belseje”.

> **Háttér: Twitter Blueprint**
>
> 2010-ben a Twitternél minden csapat másképp nézett ki belső eszközöket épített, és nehéz volt karbantartani őket. Egy tervező, Mark Otto, és egy fejlesztő, Jacob Thornton nekiállt egy közös stílusgyűjteménynek. Az első neve Twitter Blueprint volt.
>
> Annyira bevált, hogy 2011. augusztus 19-én bárki számára ingyen elérhetővé tették, Bootstrap néven. A 3-as változattól mobile first: az alap a telefon, a nagyobb képernyő a kiegészítés. Ma már független fejlesztők csapata gondozza. (Forrás: [Bootstrap, About](https://getbootstrap.com/docs/5.3/about/overview/).)

## 15.2. Bekötés

**Cél:** egy új oldal, amelyen már él a Bootstrap.

1. Hozz létre egy új mappát `pixelpince-bootstrap` néven, másold bele az `images` mappát, és nyisd meg a VS Code-ban.
2. Hozz létre egy üres `style.css` fájlt és egy `index.html`-t ezzel a vázzal:

```html
<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pixelpince – retró játékterem</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css" rel="stylesheet"
    integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX" crossorigin="anonymous">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="container">
    <h1>Pixelpince</h1>
    <p>Retró játékterem a Kőhíd utcában.</p>
  </main>

  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
    integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu" crossorigin="anonymous"></script>
</body>
</html>
```

A két hosszú sort ne gépeld be: a [getbootstrap.com](https://getbootstrap.com/) kezdőlapján, az *Include via CDN* résznél másolható.

> **Új elem: CDN**
>
> A **CDN** (Content Delivery Network) szerverek hálózata a világ több pontján, amelyek gyakran használt fájlokat szolgálnak ki. Nem kell letöltened semmit, a látogató böngészője onnan kéri el a Bootstrapet.
>
> - Az `integrity` a fájl ujjlenyomata. Ha valaki a szerveren kicserélné a fájlt, a böngésző nem futtatná le.
> - Az első sor a CSS, a `<body>` végén a második a JavaScript. Az utóbbi csak a mozgó részekhez kell, például a lenyíló menühöz.
>
> Internet nélkül is használhatod: töltsd le a fájlokat (*Download → Compiled CSS and JS*), tedd a mappádba, és azokra hivatkozz.

> **Tipikus hiba: a saját stílus nem hat**
>
> A saját `style.css` a Bootstrap **után** jöjjön. Egyforma fajsúlynál az utolsó szabály győz (7.4. rész).
>
> Ha a sorrend jó, és mégsem hat, a Bootstrap szelektora az erősebb. A menü linkjeit a `.nav-link` osztály színezi: a `nav a` két elem, kevesebb egy osztálynál. A `nav a.nav-link` már nyer. A DevTools *Elements* fülén látod, melyik szabály van áthúzva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az oldalt. | Más a betűtípus, és a szöveg nem tapad az ablak széléhez. |
| Kikapcsolod az internetet, és **Ctrl+F5**. | Visszajön a böngésző régi alapstílusa. |

A Bootstrap a reset feladatát is elvégzi: a `* { margin: 0; }` szabályra itt nincs szükség.

## 15.3. A rács

![A 12 oszlop és három felosztása: 4+4+4, 8+4, 3+6+3](img/grid-12.svg)

> **Új elem: konténer, sor, oszlop**
>
> ```html
> <div class="container">
>   <div class="row">
>     <div class="col-md-8">tartalom</div>
>     <div class="col-md-4">oldalsáv</div>
>   </div>
> </div>
> ```
>
> - `container`: középre zárt, töréspontonként rögzített szélességű doboz. A `container-fluid` mindig teljes szélességű.
> - `row`: egy sor, 12 egyenlő részre osztva.
> - `col-…`: hány részt foglal el. Egy sorban az összeg 12; ami nem fér ki, új sorba kerül.
>
> A `row` közvetlen gyerekei **csak oszlopok** lehetnek, a tartalom az oszlopba kerül.

> **Új elem: töréspont az osztálynévben**
>
> | Osztály | Mettől érvényes? |
> |---|---|
> | `col-6` | mindig |
> | `col-sm-6` | 576 képponttól |
> | `col-md-6` | 768-tól |
> | `col-lg-6` | 992-től |
> | `col-xl-6` | 1200-tól |
> | `col-xxl-6` | 1400-tól |
>
> Mint a `min-width`: a megadott mérettől **fölfelé** érvényes, amíg egy nagyobb felül nem írja. A `class="col-12 col-md-6 col-lg-3"` telefonon egy, tableten kettő, laptopon négy oszlopot ad. Szám nélkül (`col`, `col-md`) az oszlopok egyenlően osztoznak.

**Cél:** a hírek nagy képernyőn egymás mellett, 2 : 1 arányban.

A `<main>` tartalma:

```html
<img src="images/cellar.jpg" alt="Téglafalú pince öt játékgéppel" class="img-fluid rounded mb-4">

<section id="news" class="mb-4">
  <h2>Hírek</h2>
  <div class="row g-4">
    <article class="col-12 col-md-8">
      <h3>Megérkezett a Holdfény</h3>
      <div class="row">
        <div class="col-4">
          <img src="images/machine-pinball.jpg" alt="Kék flipperasztal" class="img-fluid rounded">
        </div>
        <div class="col-8">
          <p>Három hónapig javítottuk, most végre gurul benne a golyó.</p>
          <p>A rekordja <strong>48 200 pont</strong>.</p>
        </div>
      </div>
    </article>
    <article class="col-12 col-md-4">
      <h3>Málnaszörp-hét</h3>
      <p>Minden tíz zsetonhoz jár egy pohár szörp, amíg el nem fogy.</p>
    </article>
  </div>
</section>
```

Nézd meg a „Holdfény” hírt: az oszlopon **belül** új `row` kezdődik. Ez a rácsok **egymásba ágyazása** (nesting). A belső sor megint 12 részre oszlik, de már csak a külső oszlop szélességében.

> **Új elem: `gutter`**
>
> Az oszlopok közti rés neve **gutter**. A soron állítod: `g-3` mindkét irányban, `gx-3` csak vízszintesen, `gy-3` csak függőlegesen. 0-tól 5-ig adható meg.

**Cél:** a gépek telefonon kettesével, laptopon négyesével.

```html
<section id="gallery">
  <h2>Gépek</h2>
  <div class="row g-3">
    <figure class="col-6 col-lg-3">
      <img src="images/machine-space.jpg" alt="Kék játékgép, a képernyőjén pixeles űrlények" class="img-fluid rounded">
      <figcaption class="text-body-secondary">Űrkapitány</figcaption>
    </figure>
```

Ugyanígy készül a Banánugró, a Neon Rali és a Labi 8. A Holdfény most a hírek között szerepel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1000 képpont szélesen nézed. | A két hír egymás mellett, a gépek egy sorban négyen. |
| 800 képponton. | A hírek még egymás mellett, a gépek kettesével. |
| 390 képponton. | A hírek egymás alatt, a gépek kettesével. |
| A `col-md-8` helyére `col-md-9`-et írsz. | 9 + 4 = 13: a második hír új sorba csúszik. |

![Ugyanez telefonon](img/ch15-phone.png)

## 15.4. Segédosztályok

> **Új elem: térköz**
>
> A név részekből áll: `mb-4` = **m**argin, **b**ottom, 4-es fokozat.
>
> | Rész | Lehet |
> |---|---|
> | mi | `m` margó, `p` belső térköz |
> | hol | `t` fent, `b` lent, `s` elöl (nálunk bal), `e` hátul (jobb), `x` vízszintesen, `y` függőlegesen, semmi: mindenhol |
> | mennyi | 0: 0, 1: 0,25rem, 2: 0,5rem, 3: 1rem, 4: 1,5rem, 5: 3rem, `auto` |
>
> Töréspont is kerülhet bele: `mt-3 mt-md-5`. Az `mx-auto` ugyanaz, mint a `margin: 0 auto` vízszintes része.

> **Új elem: szöveg és szín**
>
> | Osztály | Mit csinál? |
> |---|---|
> | `text-start`, `text-center`, `text-end` | igazítás; `text-md-start`: csak 768-tól |
> | `fw-bold`, `fst-italic`, `text-uppercase`, `text-nowrap` | félkövér, dőlt, nagybetűs, nem törik |
> | `fs-1` … `fs-6` | betűméret, az 1-es a legnagyobb |
> | `lead` | bevezető bekezdés |
> | `display-1` … `display-6` | nagy, vékony címsor |
> | `text-primary`, `text-success`, `text-danger`, `text-body-secondary` | betűszín |
> | `bg-dark`, `bg-light`, `bg-warning` | háttérszín |
> | `text-bg-success` | háttér, hozzá illő betűszínnel |
> | `d-none`, `d-block`, `d-flex` | megjelenés; `d-none d-md-block`: csak 768 képponttól látszik |
> | `justify-content-between`, `align-items-center` | a Flexbox igazításai (13. fejezet); a `row` is flexes szülő, a `d-flex` is azzá tesz |
>
> A színek neve a **szerepük**: `primary` a fő szín, `success` a siker, `danger` a veszély, `warning` a figyelmeztetés.

> **Új elem: képek**
>
> - `img-fluid`: a már ismert `max-width: 100%; height: auto`.
> - `rounded`: lekerekített, `rounded-circle`: kör, `img-thumbnail`: vékony kerettel.
> - `float-start`, `float-end`: lebegtetés; a szülőre `clearfix`.

## 15.5. Fejléc és lábléc

```html
<header class="container py-3">
  <h1 class="display-5 fw-bold text-center text-md-start">Pixelpince</h1>
  <p class="lead text-center text-md-start">Retró játékterem a Kőhíd utca 12. alatti pincében.</p>
</header>
```

```html
<footer class="container-fluid bg-dark text-white text-center py-3 mt-4">
  <p class="mb-0">&copy; 2027 Pixelpince</p>
</footer>
```

A saját `style.css` csak azt tartalmazza, amihez nincs osztály:

```css
body {
  background-color: #fff8e7;
}

h1,
h2 {
  color: #7b2d8b;
}
```

> **Jó tudni: régi leírások**
>
> A neten sok a 3-as és a 4-es Bootstraphez írt tanács. Ezek az 5-ösben már másképp vannak:
>
> | 4-es | 5-ös |
> |---|---|
> | `ml-3`, `mr-3`, `pl-3`, `pr-3` | `ms-3`, `me-3`, `ps-3`, `pe-3` |
> | `text-left`, `text-right` | `text-start`, `text-end` |
> | `float-left`, `float-right` | `float-start`, `float-end` |
> | `font-weight-bold` | `fw-bold` |
> | `data-toggle="…"` | `data-bs-toggle="…"` |
> | `badge-success` | `text-bg-success` |
>
> A dokumentációban mindig nézd meg, melyik változatnál jársz: a cím része, `…/docs/5.3/…`.

## Mit látsz?

Rajzold le az elrendezést 400, 800 és 1300 képpont szélességen!

```html
<div class="row">
  <div class="col-12 col-md-6 col-xl-3">A</div>
  <div class="col-12 col-md-6 col-xl-3">B</div>
  <div class="col-12 col-xl-6">C</div>
</div>
```

## Kapott kód

Két hiba miatt nem kerül egymás mellé a két doboz. Melyik kettő?

```html
<div class="container">
  <div class="col-md-6">
    <p>bal</p>
  </div>
  <div class="colmd-6">
    <p>jobb</p>
  </div>
</div>
```

## Gyakorló feladatok

### 15/1. A szerkesztőség ★☆☆

**Kapott fájlok:** [`files/15-1-team`](files/15-1-team): [`texts.txt`](files/15-1-team/texts.txt), [`images`](files/15-1-team/images) mappa

![Négy szerkesztő kerek arcképe egymás mellett, alattuk név, feladat és egy mondat](img/t15-1.png)

Saját CSS **nem kell**, minden megoldható Bootstrap-osztállyal.

1. Telefonon két, `lg` mérettől négy oszlop. (A `row-cols-2 row-cols-lg-4` a soron adja meg az oszlopok számát.)
2. A képek kerekek és rugalmasak, a szöveg középre igazított.
3. A nevek `h2` elemek, de ötös címsornak látszanak: ezt a `h5` **osztály** adja.
4. A feladatkör halványabb. Az ajánló mondat kiemelt bekezdés (`lead`).

### 15/2. Három nap a hegyekben ★★☆

**Kapott fájlok:** [`files/15-2-zigzag`](files/15-2-zigzag): [`texts.txt`](files/15-2-zigzag/texts.txt), [`images`](files/15-2-zigzag/images) mappa

![Három sor: kép balra, szöveg jobbra, majd fordítva, majd megint ugyanúgy](img/t15-2.png)

1. `md` mérettől a kép és a szöveg egymás mellett, függőlegesen középre igazítva.
2. A középső sorban a kép jobb oldalt van. **Telefonon viszont mindhárom sorban a kép van felül.** Ezért a HTML-ben mindig a kép az első, és az `order-md-2` osztály viszi `md`-től hátra.
3. A képek lekerekítettek, a sorok között nagyobb hely van.
4. Miért rossz megoldás egyszerűen felcserélni a két oszlopot a HTML-ben?

**A saját oldaladon:** alakítsd át Bootstrapre. Hány sor marad a saját stíluslapodból?

## Összefoglalás

- Kész osztályok, a saját stíluslap utánuk töltődik be.
- `container` → `row` → `col-*`, soronként 12.
- `col-md-6`: 768 képponttól fölfelé fél sor.
- `mb-3`, `py-4`, `text-center`, `fw-bold`: a gyakori beállítások saját CSS nélkül.

> **Vizsgaszemmel**
>
> - Az alapvizsga követelményei között ott van a Bootstrap: konténer, rács, tipográfia, képek, táblázat, gomb. A dokumentáció szerkezetét ismerd jól.
> - Ha a feladat osztálynevet ad meg, azt írd be, ne saját CSS-t. Ha pedig saját stílust kér, ne a Bootstrapbe írj bele.
> - Írd fel magadnak az öt töréspontot: 576, 768, 992, 1200, 1400.
