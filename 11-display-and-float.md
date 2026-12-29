# 11. Megjelenítés és lebegtetés

| | |
|---|---|
| **Témakör** | `display`, `float`, `clear`, clearfix |
| **Előfeltétel** | 9–10. fejezet: dobozmodell, szegély |
| **Törzsfeladatok** | 11.1–11.2. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch11`](samples/ch11) |

A dobozok eddig egymás alatt sorakoztak. Most kimozdítod őket a helyükről: a menü vízszintes lesz, a hír képét körbefolyja a szöveg.

![A kezdőlap hírei: a kép a szöveg bal oldalán, a menü egy sorban](img/ch11.png)

## 11.1. Blokk és sorközi

> **Új elem: `display`**
>
> | Érték | Új sorban kezdődik? | Van szélessége, magassága? | Ilyen alapból |
> |---|---|---|---|
> | `block` | igen, és kitölti a sort | igen | `div`, `p`, `h1`, `section`, `ul` |
> | `inline` | nem | **nem**: a `width` és a `height` hatástalan | `a`, `span`, `strong`, `em` |
> | `inline-block` | nem | igen | |
> | `none` | nem is látszik, és helyet sem foglal | | `head`, `script` |
>
> Bármelyik elemét átállíthatod. Ez csak a megjelenés: a `span` akkor is `span` marad.

**Cél:** vízszintes menü, amelynek a linkjeire kényelmes kattintani.

```css
nav li {
  display: inline-block;
}

nav a {
  display: block;
  padding: 0.5rem 0.75rem;
}
```

A `nav a` szabály a 8. fejezet óta megvan: ezt a két sort **írd hozzá**, a többi sora maradjon.

A listaelemek egymás mellé kerülnek (`inline-block`), a linkek pedig kitöltik őket (`block`), ezért nemcsak a betűre, hanem a körülötte lévő helyre is lehet kattintani.

> **Jó tudni: `display: none` és `visibility: hidden`**
>
> Az első úgy eltünteti az elemet, mintha ott sem lenne. A második láthatatlanná teszi, de a helye üresen megmarad.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az egeret a menüpont széle fölé viszed. | A mutató kézzé változik, pedig nem a betűn vagy. |
| A `display: block` sort törlöd a `nav a` szabályból. | A menüpontok egymáshoz közelebb kerülnek, a függőleges térköz alig hat. |

## 11.2. Lebegtetés

**Cél:** a flipper képe a hír szövege mellett.

A kezdőlapon az első hír elejére kerül egy kép:

```html
<article>
  <img src="images/machine-pinball.jpg" alt="Kék flipperasztal" width="160" height="120" class="thumb">
  <h3>Megérkezett a Holdfény</h3>
```

```css
.thumb {
  float: left;
  margin: 0 1rem 0.5rem 0;
  border-radius: 8px;
}
```

> **Új elem: `float`**
>
> A `float: left` kiemeli az elemet a sorból, a bal szélre tolja, a szöveg pedig **körbefolyja**, mint az újságban. Van `right`, és `none` az alapérték. A lebegő elemnek adj margót a szöveg felőli oldalon.

Most húzd szélesre az ablakot. Ha a szöveg rövidebb, mint a kép, a **következő** hír is a kép mellé csúszik. A lebegő elem ugyanis nem számít bele a szülője magasságába.

> **Új elem: `clear` és a clearfix**
>
> - `clear: left`, `right` vagy `both`: „én már a lebegő elem **alatt** kezdődöm”.
> - A szülő dolga is lehet, hogy körbezárja a lebegő gyerekeit. A mai megoldás egyetlen sor: `display: flow-root`.
> - A régi megoldás neve **clearfix**. Meglévő kódokban és könyvekben gyakran látod:
>
> ```css
> .clearfix::after {
>   content: "";
>   display: block;
>   clear: both;
> }
> ```
>
> Ez egy láthatatlan elemet tesz a szülő végére, amely minden lebegő alá kerül.

```css
article {
  display: flow-root;
  margin-bottom: 1rem;
}
```

> **Tipikus hiba: lista és táblázat a lebegő kép mellett**
>
> - A lista behúzása a balra lebegtetett kép **alá** kerül, a jelek a képhez tapadnak. A `list-style-position: inside` a szöveg elejére teszi őket.
> - A `width: 100%` széles táblázat nem fér el a kép mellett, ezért alá csúszik. Adj neki akkora szélességet, amennyi a kép mellett marad: 40%-os kép mellé például 55%-ot.

> **Jó tudni: a `float` ma**
>
> 2017 körülig az egész oldalt `float`-tal rakták össze: a menü balra, a tartalom jobbra lebegett. Ma erre a Flexbox és a Grid való (13. fejezet). A `float` maradjon arra, amire kitalálták: kép, amelyet körbefolyik a szöveg. A vizsgakövetelményben továbbra is szerepel, ezért tudd használni.

## Mit látsz?

Rajzold le, mi hol lesz, aztán próbáld ki.

```html
<style>
  .box {
    float: left;
    width: 80px;
    height: 80px;
    background-color: tomato;
  }

  .next {
    clear: left;
  }
</style>
<div class="box"></div>
<p>első</p>
<p class="next">második</p>
```

Hol van az „első” és hol a „második” szöveg? Mi változik, ha a `clear` sort törlöd? És ha a `div` helyén `span` áll?

## Gyakorló feladatok

### 11/1. Lexikon: a sün ★★☆

**Kapott fájlok:** [`files/11-1-encyclopedia`](files/11-1-encyclopedia): [`texts.txt`](files/11-1-encyclopedia/texts.txt), [`images`](files/11-1-encyclopedia/images) mappa

![Lexikonoldal: az első szakasznál balra, a másodiknál jobbra úsztatott sünös kép](img/t11-1.png)

1. A két kép 240 képpont széles, az egyik balra, a másik jobbra úszik. A szöveg nem ér hozzájuk.
2. Az első és a második szakasz szövege rövidebb a képnél is lehet: a következő szakasz akkor is a kép **alatt** kezdődjön.
3. A bal és a jobb oldali képhez egy-egy osztály tartozik, a közös tulajdonságok nem ismétlődnek.
4. Vedd ki a 2. pont megoldását, és húzd szélesre az ablakot. Mi történik?

### 11/2. Címkefelhő ★☆☆

**Kapott fájl:** [`files/11-2-tag-cloud`](files/11-2-tag-cloud): [`texts.txt`](files/11-2-tag-cloud/texts.txt)

![Lekerekített címkék egymás mellett, középre rendezve, hármuk nagyobb és sötétebb](img/t11-2.png)

1. A címkék listában vannak, de egymás mellett jelennek meg, és sorvégen maguktól új sorba kerülnek.
2. A felső és az alsó belső margójuk is érvényesül. Melyik megjelenítési mód kell ehhez?
3. A három népszerű címke `big` osztályt kap: nagyobb betű, sötét háttér.
4. Az egér alatt mindegyik piros, a nagyok is.

## Összefoglalás

- `block`: külön sor, `inline`: sorban, méret nélkül, `inline-block`: sorban, mérettel, `none`: nincs.
- `float`: a szöveg körbefolyja; a szülőre `display: flow-root`.
- `clear: both`: az elem a lebegők alatt kezdődik.

> **Vizsgaszemmel**
>
> - A „lebegtesd balra” `float: left`. A lebegtetés utáni elem gyakran felcsúszik: ha furcsa helyen látsz valamit, a `clear: both` vagy a `flow-root` a megoldás.
