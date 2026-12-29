# 16. Bootstrap II.: menü, fejléckép, gombok

| | |
|---|---|
| **Témakör** | navigációs sáv, fejléckép, gombok; a dokumentáció használata |
| **Előfeltétel** | 15. fejezet |
| **Törzsfeladatok** | 16.1–16.3. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch16`](samples/ch16) |

A rács után a kész építőelemek (component) következnek. Két fejezet végére egyoldalas, teljes értékű bemutatkozó oldala lesz a Pixelpincének. Most a felső része készül el.

![A félkész oldal: sötét navigációs sáv, fejléckép, alatta a gépek képei](img/ch16.png)

**Innen indulj:** az előző fejezet oldala jó alap. A menü és a fejléckép az eddigi `<header>` helyére kerül, a gépek képei maradnak, a hírek most kimaradnak. A `container` osztály a `<main>`-ről a szakaszokra kerül (`container mb-5`), mert a fejléckép az ablak teljes szélességét kitölti. A láblécről vedd le a `container-fluid` és az `mt-4` osztályt. A `style.css`-ből töröld a `body` és a `h1, h2` szabályt: a háttér fehér lesz, a fejléckép címe pedig csak így lehet fehér. A `text-white` ugyanis a doboz színe, a cím csak örökölné, és a saját `h1` szabályod erősebb az öröklésnél.

**Így használd a dokumentációt:** nyisd meg a [getbootstrap.com/docs/5.3](https://getbootstrap.com/docs/5.3/) oldalt, keresd meg az elemet, másold ki a hozzád legközelebb álló példát, és írd át a tartalmát. Fejből senki nem írja ezeket. Amit tudnod kell: melyik osztály mit csinál, hogy bátran törölj a példából, ami nem kell.

## 16.1. Navigációs sáv

**Cél:** menü, amely telefonon egy gomb mögé csukódik.

```html
<header>
  <nav class="navbar navbar-expand-md bg-dark fixed-top" data-bs-theme="dark">
    <div class="container">
      <a class="navbar-brand" href="#">
        <img src="images/logo.png" alt="" width="32" height="32">
        Pixelpince
      </a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#menu"
        aria-controls="menu" aria-expanded="false" aria-label="Menü megnyitása">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="menu">
        <ul class="navbar-nav ms-auto">
          <li class="nav-item"><a class="nav-link" href="#gallery">Gépek</a></li>
          <li class="nav-item"><a class="nav-link" href="#cup">Bajnokság</a></li>
        </ul>
      </div>
    </div>
  </nav>
</header>
```

![Telefonon a menü lenyitva](img/ch16-menu.png)

> **Új elem: `navbar`**
>
> | Osztály, attribútum | Mit csinál? |
> |---|---|
> | `navbar-expand-md` | 768 képponttól egy sorban, alatta összecsukva |
> | `data-bs-theme="dark"` | sötét háttérhez világos betűk |
> | `fixed-top` | mindig fent marad; a másik lehetőség a `sticky-top` |
> | `navbar-brand` | a logó és a név |
> | `navbar-toggler` | a gomb, amely csak telefonon látszik |
> | `data-bs-target="#menu"` | melyik dobozt nyissa ki a gomb: az `id`-nek egyeznie kell |
> | `ms-auto` | a menüpontok jobbra tolódnak |
> | `active` a linken | az éppen megnyitott oldal |
>
> Az `aria-…` attribútumok a képernyőolvasónak szólnak. A logónál azért üres az `alt`, mert mellette ott a név: fölösleges volna kétszer felolvasni.

A `fixed-top` kiemeli a menüt a sorból, ezért a tartalom alá csúszna. A `style.css`-be:

```css
body {
  padding-top: 56px;
}
```

```css
section {
  scroll-margin-top: 72px;
}
```

> **Tipikus hiba: nem nyílik le a menü**
>
> Hiányzik a `bootstrap.bundle.min.js`, vagy a `data-bs-target` és az `id` nem egyezik. A 4-es Bootstraphez írt példákban `data-toggle` áll `bs` nélkül: az itt nem működik.

## 16.2. Fejléckép

```html
<div class="hero text-white text-center p-5 mb-4">
  <h1 class="display-4 fw-bold">Egy zseton, egy játék</h1>
  <p class="lead">Retró játékterem a Kőhíd utca 12. alatti pincében.</p>
  <a href="#gallery" class="btn btn-warning btn-lg">Nézd meg a gépeket</a>
</div>
```

```css
.hero {
  background: linear-gradient(rgb(0 0 0 / 60%), rgb(0 0 0 / 60%)),
    url("images/cellar.jpg") center / cover;
}
```

A kép fölött egy félig átlátszó fekete réteg van, hogy a fehér szöveg olvasható maradjon.

> **Jó tudni: hova lett a jumbotron?**
>
> A 4-es Bootstrapben az ilyen nagy, figyelemfelkeltő dobozt a `jumbotron` osztály adta. Az 5-ösből kivették, mert pár segédosztályból bármikor összerakható: `p-5 mb-4 bg-light rounded-3`. Ha egy feladat „jumbotront” kér, ezt a dobozt várja. Ugyanígy járt a 3-as változat `panel` eleme: a mai neve `card`.

## 16.3. Gombok

**Cél:** a bajnokságra gombbal lehessen jelentkezni.

A gépek szakasza után egy új:

```html
<section id="cup" class="container mb-5">
  <h2>Szombati bajnokság</h2>
  <p>A nevezés ingyenes, de csak <strong>16 hely</strong> van.</p>
  <a href="mailto:bajnoksag@pixelpince.example" class="btn btn-outline-dark">Jelentkezem</a>
</section>
```

> **Új elem: `btn`**
>
> ```html
> <button type="button" class="btn btn-primary">Mentés</button>
> <a href="#prices" class="btn btn-outline-secondary btn-sm">Árak</a>
> ```
>
> - Mindig két osztály: `btn` és a szín, például `btn-primary`, `btn-success`, `btn-danger`, `btn-warning`, `btn-dark`.
> - `btn-outline-…`: csak a körvonala színes. `btn-link`: gomb, amely linknek látszik.
> - `btn-lg`, `btn-sm`: nagyobb, kisebb. Teljes szélesség: `w-100`.
> - Több gomb egyben: `<div class="btn-group">…</div>`.
>
> **Link vagy gomb?** Ha máshova visz, `<a>`. Ha csinál valamit az oldalon, `<button>`.

## Mit látsz?

Milyen színű és mekkora a gomb? Melyik osztály felesleges?

```html
<a href="#" class="btn btn-danger btn-outline-danger btn-lg w-100">Törlés</a>
```

## Kapott oldal

Ez a részlet a 4-es Bootstraphez készült. Írd át az 5-ösre! Négy helyen kell hozzányúlni.

```html
<nav class="navbar navbar-expand-lg navbar-light bg-light">
  <a class="navbar-brand" href="#">Sakk-klub</a>
  <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#nav" aria-label="Menü">
    <span class="navbar-toggler-icon"></span>
  </button>
  <div class="collapse navbar-collapse" id="nav">
    <ul class="navbar-nav ml-auto">
      <li class="nav-item"><a class="nav-link" href="#">Tagok</a></li>
      <li class="nav-item"><a class="btn btn-primary" href="#">Belépek</a></li>
    </ul>
  </div>
</nav>
```

*Segítség:* a `container` hiánya is számít: a 4-esben elhagyható volt, az 5-ösben a `navbar`-ba kell egy.

## Gyakorló feladatok

### 16/1. Pacsi Kutyaiskola ★★☆

**Kapott fájlok:** [`files/16-1-dog-school`](files/16-1-dog-school): [`texts.txt`](files/16-1-dog-school/texts.txt), [`images`](files/16-1-dog-school/images) mappa

![Kutyaiskola: rögzített menü jobb oldalt zöld gombbal, alatta kutyás fejléckép sötét dobozban fehér szöveggel](img/t16-1.png)

1. A menü felül rögzített, `lg` méret alatt hamburgergombbal nyílik.
2. A „Jelentkezem” link gombnak látszik, és levelet nyit.
3. A fejléckép saját CSS-ben van megadva, és a tetejét nem takarja el a menü.
4. A sárga gomb a tanfolyamokhoz ugrik, a cím ott sem csúszik a menü alá (12. fejezet).
5. A két tanfolyam `md` mérettől egymás mellett.

### 16/2. Kvízkérdés ★☆☆

**Kapott fájl:** [`files/16-2-quiz-buttons`](files/16-2-quiz-buttons): [`texts.txt`](files/16-2-quiz-buttons/texts.txt)

![Kvízkérdés négy nagy válaszgombbal, két oszlopban, alattuk az Előző és a Következő gomb](img/t16-2.png)

1. A válaszok nagy gombok, a teljes oszlopszélességben. `md` mérettől két oszlopban.
2. A jó válasz teli zöld, egy rossz teli piros, a többi csak keretes kék.
3. Az „Előző” és a „Következő” a sor két végén van.
4. Az utóbbi kettő másik kérdésre visz, a válaszok viszont itt maradnak: melyik legyen `<a>`, és melyik `<button>`?

A gombok még nem csinálnak semmit. A folytatásuk a JavaScript.

## Összefoglalás

- A példát a dokumentációból másolod, és átírod.
- `navbar`: menü, amely telefonon gomb mögé csukódik; a `data-bs-target` és az `id` egyezzen.
- `btn` és egy színosztály; linkre és gombra is kerülhet.
- A mozgó elemek a `data-bs-…` attribútumokkal működnek, és kell hozzájuk a JavaScript-fájl.

> **Vizsgaszemmel**
>
> - A vizsgán a dokumentáció jellemzően elérhető, de az idő kevés. Készíts előre egy vázat gyakorlásból annyiszor, hogy öt perc alatt meglegyen: Bootstrap bekötve, menü, konténer, lábléc.
> - A „jumbotron” kérésére ma egy `p-5` osztályú, hátteres doboz a válasz.
