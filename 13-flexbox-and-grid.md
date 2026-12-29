# 13. Flexbox és Grid

| | |
|---|---|
| **Témakör** | rugalmas sorok és rácsok; a mai oldalelrendezés eszközei |
| **Előfeltétel** | 12. fejezet |
| **Törzsfeladatok** | 13.1–13.4. |
| **Becsült idő** | 90–120 perc |
| **Mintakód** | [`samples/ch13`](samples/ch13) |

Dobozokat egymás mellé tenni sokáig trükkökkel lehetett. Ma két eszköz van rá, amelyet erre találtak ki. A tételes vizsgakövetelményben egyik sem szerepel, a szakma viszont ezt használja, és a Bootstrap rácsa is Flexboxból készül. Ha érted, mit csinál, a 15. fejezet könnyű lesz.

![A gépek oldala: egysoros fejléc, háromoszlopos képtár](img/ch13.png)

## 13.1. Flexbox: egy sor

**Cél:** a fejlécben balra a logó és a név, jobbra a menü.

```css
display: flex;
align-items: center;
gap: 1rem;
```

(Ez a `header` szabályába kerül, a `text-align: center` helyére.)

![A Flexbox főtengelye vízszintes, a kereszttengelye függőleges](img/flex.svg)

> **Új elem: `display: flex`**
>
> A **szülőnek** adod, és a közvetlen gyerekei egy sorba állnak.
>
> | A szülőn | Értékei | Mit csinál? |
> |---|---|---|
> | `flex-direction` | `row` (alap), `column` | sor vagy oszlop |
> | `justify-content` | `flex-start`, `center`, `flex-end`, `space-between`, `space-evenly` | elosztás a főtengelyen |
> | `align-items` | `stretch` (alap), `center`, `flex-start`, `flex-end` | igazítás a másik irányban |
> | `flex-wrap` | `nowrap` (alap), `wrap` | törhet-e új sorba |
> | `gap` | például `1rem` | távolság az elemek között |
>
> | A gyereken | Mit csinál? |
> |---|---|
> | `flex: 1` | osztozik a megmaradt helyen a többi ilyennel |
> | `margin-left: auto` | minden szabad helyet maga elé gyűjt, így jobbra tolódik |

A menü a jobb szélre kerül, a listaelemekhez pedig az `inline-block` már nem kell:

```css
nav {
  margin-left: auto;
}

nav ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
}
```

A fejléc alacsonyabb lett, ezért a `section` szabályában a `scroll-margin-top` is kisebb: `7rem`.

**Középre, mindkét irányban.** Ez régen fejtörő volt, ma három sor:

```css
.center {
  display: flex;
  justify-content: center;
  align-items: center;
}
```

## 13.2. Grid: sorok és oszlopok

**Cél:** a gépek háromoszlopos képtárban.

A `machines.html`-ben a képeket fogd össze egy `<div class="gallery">` elemmel, aztán:

```css
.gallery {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.5rem;
}

.gallery figure {
  margin: 0;
}

.gallery img {
  display: block;
  width: 100%;
  height: auto;
  border-radius: 8px;
}
```

> **Új elem: `display: grid`**
>
> - `grid-template-columns`: az oszlopok szélessége. A `200px 1fr` két oszlop: az első rögzített, a második kitölti a maradékot.
> - `fr` (fraction): a szabad hely egy része. Az `1fr 2fr` egyharmad és kétharmad.
> - `repeat(3, 1fr)`: ugyanaz, mint `1fr 1fr 1fr`.
> - `gap`: távolság a cellák között; `gap: 1rem 2rem` esetén sorok, oszlopok külön.
> - Egy elem több oszlopot vagy sort is elfoglalhat: `grid-column: span 2`, `grid-row: span 2`.
>
> A sorokat a böngésző magától adja hozzá, ahány kell.

> **Jó tudni: Flexbox vagy Grid?**
>
> Ha egy irányba rendezel (menü, gombsor, kép mellett szöveg), Flexbox. Ha sorok **és** oszlopok is számítanak (képtár, oldalváz), Grid. Egymásba is ágyazhatók: egy rács cellájában lehet flexes sor.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a gépek oldalát. | Felül három, alul két kép, egyforma szélesek. |
| A `repeat(3, 1fr)` helyére `2fr 1fr 1fr`-t írsz. | Az első oszlop kétszer akkora. |
| A DevToolsban a `div class="gallery"` melletti *grid* jelre kattintasz. | A böngésző kirajzolja a rács vonalait. |
| Keskenyre húzod az ablakot. | A képek aprók lesznek. Ezt a következő fejezetben oldod meg. |

## 13.3. Oldalváz ráccsal

A teljes oldalt is felépítheted így. Tartalom és oldalsáv, a lábléc alattuk:

```css
.page {
  display: grid;
  grid-template-columns: 1fr 260px;
  grid-template-areas:
    "header header"
    "main   aside"
    "footer footer";
  gap: 1rem;
}

.page > header {
  grid-area: header;
}

.page > main {
  grid-area: main;
}

.page > aside {
  grid-area: aside;
}

.page > footer {
  grid-area: footer;
}
```

A `grid-template-areas` szinte lerajzolja az oldalt. Ha a menü a másik oldalra kerül, két szót cserélsz fel.

## 13.4. Gyakorlás játékkal

Két ingyenes, magyarul is elérhető játék, ha szeretnéd a kezedbe venni a tulajdonságokat: a [Flexbox Froggy](https://flexboxfroggy.com/#hu) és a [Grid Garden](https://cssgridgarden.com/#hu).

## Mit látsz?

Hol lesznek a dobozok? Rajzold le mind a hármat ugyanahhoz a HTML-hez: egy `div`, benne három kis doboz.

1. `display: flex; justify-content: space-between;`
2. `display: flex; flex-direction: column; align-items: flex-end;`
3. `display: grid; grid-template-columns: 1fr 1fr; gap: 10px;`

## Gyakorló feladatok

### 13/1. Bérletek ★★☆

**Kapott fájl:** [`files/13-1-pricing`](files/13-1-pricing): [`texts.txt`](files/13-1-pricing/texts.txt)

![Három egyforma magas árkártya egymás mellett, a gombok egy vonalban a kártyák alján](img/t13-1.png)

1. A három kártya egymás mellett, egyforma széles, köztük 24 képpont.
2. A leírások különböző hosszúak, a gombok mégis egy vonalban vannak. A kártya maga is legyen flex tároló, `flex-direction: column;` iránnyal, a gomb pedig kapjon `margin-top: auto;` értéket: ez elfogyasztja a maradék helyet.
3. A középső kártya piros keretes, és a gombja is piros. A keret 3 képpont, és a gombot is feljebb tolná ennyivel: adj a többi kártyának is ugyanilyen vastag, fehér keretet.
4. A Bootstrap kártyáinál ugyanez a trükk két osztály lesz (17. fejezet).

### 13/2. Fotófal ★★☆

**Kapott fájlok:** [`files/13-2-photo-wall`](files/13-2-photo-wall): [`texts.txt`](files/13-2-photo-wall/texts.txt), [`images`](files/13-2-photo-wall/images) mappa

![Fotófal: egy nagy kép két sor és két oszlop méretben, mellette két kicsi, alattuk egy kicsi és egy széles](img/t13-2.png)

1. A fal háromoszlopos rács, 12 képpontos közökkel. Minden sora 160 képpont magas: `grid-auto-rows: 160px;`
2. Az első kép két oszlopot és két sort foglal, az utolsó két oszlopot.
3. A képek kitöltik a cellájukat, és nem nyúlnak meg: `width: 100%; height: 100%; object-fit: cover;`. A `cover` ugyanaz, mint a háttérképeknél.
4. Vedd ki az `object-fit` sort. Melyik kép torzul a legjobban?

### 13/3. Csevegés ★★☆

**Kapott fájl:** [`files/13-3-chat`](files/13-3-chat): [`texts.txt`](files/13-3-chat/texts.txt)

![Csevegőbuborékok: a kapott üzenetek balra fehérek, a sajátok jobbra zöldek](img/t13-3.png)

1. Az üzenetek egymás alatt, köztük 8 képpont. A tároló flex, oszlopirányban.
2. Az `align-self: flex-start;` a tároló bal széléhez, a `flex-end` a jobbhoz igazít **egyetlen** elemet. Így a buborék csak olyan széles, mint a szövege.
3. Egy buborék legfeljebb a tároló 75%-a.
4. Vedd ki az `align-self` sorokat. Mi történik, és miért?

## Összefoglalás

- A `display: flex` és a `display: grid` a szülőre kerül, és a közvetlen gyerekeket rendezi.
- Flexbox: `justify-content` a sor irányában, `align-items` rá merőlegesen, `gap` a távolság.
- Grid: `grid-template-columns`, `fr`, `repeat()`.

> **Vizsgaszemmel**
>
> - Ha a feladat nem köti meg, mivel teszel két dobozt egymás mellé, a Flexbox gyorsabb és biztosabb, mint a `float`.
> - Ha viszont azt kéri, hogy „lebegtesd balra”, `float`-ot vár. Olvasd el figyelmesen.
