# 10. Szegély, árnyék, háttérkép

| | |
|---|---|
| **Témakör** | szegély, lekerekítés, árnyék, táblázatvonalak, háttérkép, túlcsordulás |
| **Előfeltétel** | 9. fejezet: dobozmodell |
| **Törzsfeladatok** | 10.1–10.3. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch10`](samples/ch10) |

A dobozok a helyükön vannak, most kapnak keretet és hátteret.

![A kezdőlap sötét fejléccel, fehér, lekerekített, árnyékos dobozokkal](img/ch10.png)

## 10.1. Szegély, lekerekítés, árnyék

**Cél:** minden szakasz külön „kártya”.

A `section` szabálya három sorral bővül:

```css
section {
  background-color: white;
  margin: 1.5rem 0;
  padding: 1.5rem;
  border: 1px solid #ead9b0;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgb(27 27 58 / 15%);
}
```

> **Új elem: `border`, `border-radius`, `box-shadow`**
>
> - `border: vastagság stílus szín`. A stílus lehet `solid` (folytonos), `dashed` (szaggatott), `dotted` (pontozott), `double`, `none`. Külön is megadhatók: `border-width`, `border-style`, `border-color`, és oldalanként: `border-left`.
> - `border-radius`: a sarkok lekerekítése. `50%` egy négyzetből kört csinál.
> - `box-shadow: vízszintes függőleges elmosás szín`. Halványan szép.

A figyelmeztetés csak bal oldalt kap vastag csíkot:

```css
.notice {
  background-color: #ffe8a3;
  padding: 1rem;
  border-left: 6px solid #ff6b35;
}
```

A fejléc pedig alul:

```css
header {
  color: white;
  background-color: #1b1b3a;
  padding: 1rem;
  border-bottom: 6px solid #ff6b35;
  text-align: center;
}
```

A `.score` is lehet lekerekített: `border-radius: 4px`.

## 10.2. Táblázat vonalakkal

```css
table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  padding: 0.5rem 0.75rem;
  border: 1px solid #c9b98f;
  text-align: left;
}

th {
  background-color: #ffe8a3;
}
```

![A nyitvatartás és az árak táblázata sárga fejléccel, vékony vonalakkal](img/ch10-table.png)

> **Új elem: `border-collapse`**
>
> Alapesetben minden cellának külön szegélye van, köztük réssel. A `collapse` a szomszédos szegélyeket egybeolvasztja.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Törlöd a `border-collapse` sort. | Dupla vonalak jelennek meg. |
| A `td` `padding` értékét nullára állítod. | A szöveg a vonalakhoz tapad. |
| A `section` `border-radius` értéke `50%`. | A dobozból ellipszis lesz, a szöveg kilóg belőle. |

## 10.3. Háttérkép és túlcsordulás

**Cél:** apró pixelminta a lábléc hátterében.

```css
footer {
  background-image: url("images/pixels.png");
  padding: 1.5rem;
  font-size: 0.875rem;
  text-align: center;
}
```

> **Új elem: a háttér tulajdonságai**
>
> | Tulajdonság | Mit csinál? |
> |---|---|
> | `background-color` | háttérszín |
> | `background-image: url("…")` | háttérkép; az út a **CSS-fájl** helyétől számít |
> | `background-repeat` | `repeat` (alap: csempeként ismétli), `no-repeat`, `repeat-x`, `repeat-y` |
> | `background-position` | `center`, `top right`, `20px 50%` |
> | `background-size` | `cover`: teljesen kitölti, a kép széle lemaradhat; `contain`: a teljes kép látszik |
> | `background` | mind egyben: `background: #1b1b3a url("images/cellar.jpg") no-repeat center / cover` |
>
> Ha a képre szöveg kerül, adj meg háttérszínt is: ha a kép nem töltődik be, a szöveg akkor is olvasható.

> **Új elem: `overflow`**
>
> Mi legyen azzal, ami nem fér bele a dobozba?
>
> | Érték | Hatás |
> |---|---|
> | `visible` | kilóg (ez az alap) |
> | `hidden` | levágja |
> | `scroll` | mindig van görgetősáv |
> | `auto` | csak akkor, ha kell |
>
> Hasznos például széles táblázatnál, telefonon: a táblázatot egy `div`-be teszed, a `div` pedig `overflow-x: auto` szabályt kap.

> **Jó tudni: összeolvadó margók**
>
> Ha két bekezdés egymás alatt van, az elsőnek 30, a másodiknak 20 képpont a margója, a távolság nem 50, hanem 30 képpont: a függőleges margók közül a **nagyobb** érvényesül (margin collapsing). Ez nem hiba. Zavar? Adj csak alsó margót, ahogy a Pixelpince stíluslapja is.

## Kapott stíluslap

A lábléc háttérképe nem jelenik meg, a kártya sarka szögletes, és a táblázat vonalai duplák. Három sort kell javítani. A stíluslap a `css` mappában van, a képek az `images` mappában.

```css
footer {
  background-image: url("images/pixels.png");
}

.card {
  border: 1px solid gray;
  border-radius: 12;
}

table {
  border: 1px solid gray;
  border-spacing: collapse;
}

td {
  border: 1px solid gray;
}
```

## Gyakorló feladatok

### 10/1. Névjegykártya ★☆☆

**Kapott fájlok:** [`files/10-1-business-card`](files/10-1-business-card): [`texts.txt`](files/10-1-business-card/texts.txt), [`images`](files/10-1-business-card/images) mappa

![Névjegykártya kerek arcképpel, bal oldalán vastag narancssárga csíkkal](img/t10-1.png)

1. A kártya 320 képpont széles, középen áll, 12 képpont sugarú lekerekítéssel és halvány árnyékkal.
2. Szegély csak a bal oldalán van: 8 képpontos, `#e76f51`.
3. A kép kerek, és ugyanilyen színű, 4 képpontos keretet kap.
4. A `div` osztályneve `card`, a kép és a bekezdések stílusát ezen keresztül éred el.

### 10/2. Polaroid ★★☆

**Kapott fájlok:** [`files/10-2-polaroid`](files/10-2-polaroid): [`texts.txt`](files/10-2-polaroid/texts.txt), [`images`](files/10-2-polaroid/images) mappa

![Polaroid fénykép: fehér keret, alul szélesebb sáv felirattal](img/t10-2.png)

1. A fénykép `figure`, 360 képpont széles, felirattal. A keret nem szegély, hanem belső margó.
2. A kép pontosan kitölti a belső szélességet, nem lóg ki.
3. Alul a fehér sáv szélesebb, mint oldalt.
4. Az árnyék lefelé esik, és elmosódott.

**Ráadás:** a `transform: rotate(-3deg);` megdönti. Ilyet a vizsga nem kér, de jól néz ki.

### 10/3. Csillagles ★★☆

**Kapott fájlok:** [`files/10-3-poster`](files/10-3-poster): [`texts.txt`](files/10-3-poster/texts.txt), [`images`](files/10-3-poster/images) mappa

![Csillagos égbolt a háttérben fehér felirattal, alatta csíkozás nélküli, szegélyezett táblázat](img/t10-3.png)

1. A plakát háttere a kép: kitölti a dobozt, középre igazítva, ismétlés nélkül.
2. A doboz legalább 320 képpont magas. A szöveg fehér.
3. Gondolj arra, hogy a kép nem töltődik be: mivel marad olvasható a felirat?
4. A táblázat szegélyei egy vonallá olvadnak össze, a fejléc sötét, a szöveg balra igazított.

## Összefoglalás

- `border`: vastagság, stílus, szín; `border-radius`: lekerekítés; `box-shadow`: árnyék.
- Táblázatra `border-collapse: collapse`, a cellákra a szegély.
- A háttérkép útja a CSS-fájltól számít; `cover` kitölti a dobozt.
- `overflow`: mi legyen azzal, ami nem fér bele.

> **Vizsgaszemmel**
>
> - A szegély három adatát (vastagság, stílus, szín) a feladat jellemzően egy mondatban adja meg. Ha a stílust kihagyod, nincs szegély.
> - Ha a CSS-ed egy `css` mappában van, a képhez vissza kell lépned: `url("../images/pixels.png")`.
