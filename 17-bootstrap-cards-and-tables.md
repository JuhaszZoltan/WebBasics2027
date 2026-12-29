# 17. Bootstrap III.: kártya, táblázat, figyelmeztetés

| | |
|---|---|
| **Témakör** | kártya, jelvény, táblázat, lista, figyelmeztetés; a többi kész elem |
| **Előfeltétel** | 16. fejezet |
| **Törzsfeladatok** | 17.1–17.4. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch17`](samples/ch17) |

Elkészül az oldal többi része: a gépek kártyái, az árak táblázata és a bajnokság doboza.

![A kész oldal: sötét navigációs sáv, fejléckép, négy kártya](img/ch17.png)

## 17.1. Kártyák

**Cél:** a négy gép kártyán, egyforma magasan, a gomb mindig alul.

A 16. fejezet képsorát cseréld le. Az első kártya:

```html
<div class="row row-cols-1 row-cols-sm-2 row-cols-lg-4 g-4">
  <div class="col">
    <article class="card h-100">
      <img src="images/machine-space.jpg" alt="Kék játékgép, a képernyőjén pixeles űrlények" class="card-img-top">
      <div class="card-body d-flex flex-column">
        <h3 class="card-title h5">Űrkapitány <span class="badge text-bg-success">2 személyes</span></h3>
        <p class="card-text">Lődd le a sorban ereszkedő űrlényeket!</p>
        <a href="#prices" class="btn btn-primary mt-auto">Mennyibe kerül?</a>
      </div>
    </article>
  </div>
```

> **Új elem: `card`**
>
> - `card`: keretes doboz. `card-img-top`: kép a tetején, `card-body`: a szöveges rész, `card-title`, `card-text`: cím, szöveg. Lehet `card-header` és `card-footer` is.
> - `h-100`: kitölti az oszlop teljes magasságát, így egy sorban mind egyforma.
> - `d-flex flex-column` a törzsön és `mt-auto` a gombon: a gomb leül a kártya aljára (13/1. feladat).
>
> A `row-cols-1 row-cols-sm-2 row-cols-lg-4` a **sorra** kerül, és azt mondja meg, hány oszlop legyen egy sorban. Ilyenkor az oszlopokon elég a `col`.

> **Új elem: `badge`**
>
> Kis jelvény a szöveg mellett: `badge text-bg-success`. Darabszámhoz, állapothoz való. Lekerekítve: `rounded-pill`.

A másik három kártyát te írd meg, mindegyiket saját `col` oszlopban, és a negyedik után zárd le a sort (`</div>`). A szövegek hossza legyen eltérő, és figyeld meg, hogy a gombok akkor is egy vonalban maradnak.

## 17.2. Táblázat és lista

**Cél:** új szakasz az áraknak, balra a táblázattal, jobbra egy listával.

A menübe a „Gépek” után új pont kerül:

```html
<li class="nav-item"><a class="nav-link" href="#prices">Árak</a></li>
```

A `gallery` szakasz után pedig az új szakasz váza, 8 + 4 oszloppal:

```html
<section id="prices" class="container mb-5">
  <h2>Árak</h2>
  <div class="row g-4">
    <div class="col-md-8">
      <!-- ide kerül a táblázat -->
    </div>
    <div class="col-md-4">
      <!-- ide kerül a lista -->
    </div>
  </div>
</section>
```

A táblázat:

```html
<div class="table-responsive">
  <table class="table table-striped table-hover align-middle">
    <caption>Az árak 2027. szeptember 1-jétől érvényesek.</caption>
    <thead class="table-dark">
      <tr>
        <th>Jegy</th>
        <th class="text-end">Hétköznap</th>
        <th class="text-end">Hétvége</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>1 zseton</td>
        <td class="text-end">200 Ft</td>
        <td class="text-end">200 Ft</td>
      </tr>
      <tr>
        <td>10 zseton</td>
        <td class="text-end">1800 Ft</td>
        <td class="text-end">1800 Ft</td>
      </tr>
      <tr>
        <td>Napijegy</td>
        <td class="text-end">3500 Ft</td>
        <td class="text-end">4500 Ft</td>
      </tr>
    </tbody>
  </table>
</div>
```

A lista:

```html
<ul class="list-group">
  <li class="list-group-item active">Mit hozz magaddal?</li>
  <li class="list-group-item">jókedvet</li>
  <li class="list-group-item">egy barátot</li>
  <li class="list-group-item">pulóvert</li>
</ul>
```

![Az árak táblázata és mellette a lista](img/ch17-prices.png)

> **Új elem: `table` és `list-group`**
>
> | Osztály | Mit csinál? |
> |---|---|
> | `table` | ez kapcsolja be a táblázat formázását |
> | `table-striped`, `table-hover` | csíkos sorok, kiemelés az egér alatt |
> | `table-bordered`, `table-sm` | vonalak minden cella körül, kisebb térköz |
> | `table-dark`, `table-warning` | szín a táblázatra, sorra vagy cellára |
> | `table-responsive` a táblázat **köré** tett `div`-en | keskeny képernyőn a táblázat görgethető, nem az egész oldal |
> | `list-group`, `list-group-item` | keretes lista; az `active` kiemelt |
> | `list-unstyled`, `list-inline` | jelek nélküli, illetve egysoros lista |
>
> A Bootstrap a `caption`-t a táblázat **alá** teszi. Ha fölé szeretnéd: `<table class="table caption-top">`.
>
> Az árakat jobbra zárd (`text-end`): így egymás alá kerülnek a helyi értékek.

## 17.3. Figyelmeztetés

```html
<section id="cup" class="container mb-5">
  <h2>Szombati bajnokság</h2>
  <div class="alert alert-warning" role="alert">
    A nevezés ingyenes, de csak <strong>16 hely</strong> van.
  </div>
  <a href="mailto:bajnoksag@pixelpince.example" class="btn btn-outline-dark">Jelentkezem</a>
</section>
```

> **Új elem: `alert`**
>
> `alert alert-warning`: színes üzenetdoboz. A szín ugyanaz a készlet, mint a gomboknál. A `role="alert"` hatására a képernyőolvasó felolvassa, ha menet közben jelenik meg.

## 17.4. Ami még van

Ezekkel a többi jegyzetben vagy más oldalakon találkozhatsz. Mindegyiknek külön lapja van a dokumentációban.

| Elem | Mire való? | Osztály, amelyről megismered |
|---|---|---|
| lenyíló menü (dropdown) | egy gomb alatt több lehetőség | `dropdown`, `data-bs-toggle="dropdown"`, `dropdown-menu`, `dropdown-item` |
| fülek (navs and tabs) | váltás részek között | `nav nav-tabs`, `nav nav-pills`, `nav nav-underline` |
| lapozó (pagination) | hosszú lista oldalakra bontva | `pagination`, `page-item`, `page-link` |
| felugró ablak (modal) | kérdés vagy űrlap az oldal fölött | `modal`, `data-bs-toggle="modal"` |
| értesítés (toast) | rövid üzenet a sarokban, eltűnik | `toast` |
| lenyíló szakaszok (accordion) | gyakori kérdések | `accordion` |
| töltésjelző (spinner) | várakozás a szerverre | `spinner-border` |
| képváltó (carousel) | váltakozó nagy képek | `carousel` |

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1200 képponton nézed. | Négy kártya egy sorban, a gombok egy vonalban. |
| 800 képponton. | Kettesével állnak a kártyák, a menü még egy sorban. |
| 390 képponton, a menügombra kattintva. | Lenyílik a menü, a kártyák egymás alatt. |
| A menü „Árak” pontjára kattintasz. | Az Árak címsor látszik, nem takarja a menü. |
| Lefuttatod a validátort. | Nincs hiba. |

**Továbbfejlesztési lehetőségek:**

- Tedd be az ötödik gépet is. Mi történik a kártyák sorával? Próbáld ki a `justify-content-center` osztályt a soron.
- A „Mennyibe kerül?” gomb helyett nyíljon meg egy ablak a gép leírásával. Keresd meg a dokumentációban a *Modal* elemet.
- Az iskolai évkönyvhöz a legjobb játékosok képei: `carousel`.

## Mit látsz?

Hány kártya van egy sorban 500, 800 és 1300 képpont szélesen? Melyik kártyán lesz a gomb a legalján?

```html
<div class="row row-cols-1 row-cols-md-2 row-cols-xl-4 g-3">
  <div class="col">
    <div class="card h-100">
      <div class="card-body d-flex flex-column">
        <p class="card-text">Rövid.</p>
        <a href="#" class="btn btn-primary mt-auto">Tovább</a>
      </div>
    </div>
  </div>
  <div class="col">
    <div class="card h-100">
      <div class="card-body">
        <p class="card-text">Szintén rövid.</p>
        <a href="#" class="btn btn-primary">Tovább</a>
      </div>
    </div>
  </div>
  <!-- még két kártya, hosszabb szöveggel -->
</div>
```

## Kapott oldal

A táblázat nem csíkos, a jelvény nem látszik, az üzenet pedig sima szöveg. A kód a 4-es Bootstraphez készült, és elírás is van benne. Három helyen kell hozzányúlni.

```html
<table class="table-striped">
  <tr>
    <th>Nyitott gépek <span class="badge badge-success">5</span></th>
  </tr>
</table>
<div class="alert warning">Kedden zárva.</div>
```

## Gyakorló feladatok

### 17/1. Szünet Büfé ★★☆

**Kapott fájlok:** [`files/17-1-menu`](files/17-1-menu): [`texts.txt`](files/17-1-menu/texts.txt), [`images`](files/17-1-menu/images) mappa

![Étlap hat kártyával, három oszlopban: étel képe, neve, címkék és ára](img/t17-1.png)

1. Hat kártya: telefonon egy, `sm`-től két, `lg`-től három oszlopban, soronként egyforma magasan.
2. Az árak a kártyák alján, egy vonalban vannak, akármilyen hosszú a leírás.
3. A „vegetáriánus” zöld, a „csípős” piros címke a név mellett.
4. Az allergiás figyelmeztetés `alert`.

### 17/2. Kiadó lakás ★★★

**Kapott fájlok:** [`files/17-2-flat`](files/17-2-flat): [`texts.txt`](files/17-2-flat/texts.txt), [`images`](files/17-2-flat/images) mappa

![Lakáshirdetés: bal oldalt nagy kép és adattábla, jobb oldalt árkártya, lista és sárga figyelmeztetés](img/t17-2.png)

Olyan, mint egy vizsgafeladat: sok apró elem, egyetlen oldalon.

1. `lg` mérettől 8 + 4 oszlop, alatta minden egymás alatt.
2. Az adattábla csíkozott, szegélyezett, a címe felül van, és keskeny képernyőn magában görgethető.
3. Az ár fejléces kártyában, az „alkuképes” sárga címke. A gomb levelet nyit, és teljes szélességű.
4. A lista első eleme kiemelt (`active`).
5. A négyzetméter kettese felső index.
6. Mérd az időt! Negyven perc alatt jó, harminc alatt nagyon jó.

## Összefoglalás

- `card`, benne `card-img-top`, `card-body`, `card-title`, `card-text`; `h-100`: egyforma magasak.
- `row-cols-…` a soron: hány kártya fér egymás mellé.
- `table`, `list-group`, `badge`, `alert`: alaposztály, és mellé a változata.
- Ami még van: keresd meg a dokumentációban, ha kell.

> **Vizsgaszemmel**
>
> - Kártyánál kép, cím, szöveg, gomb gyakran külön-külön pont. Egyik se maradjon ki.
> - A megadott Bootstrap-osztályt akkor is írd be, ha szerinted nélküle is jó: a javító a kódot nézi.
