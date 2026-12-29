# 12. Pozíció

| | |
|---|---|
| **Témakör** | `position`, `top`, `right`, `bottom`, `left`, `z-index` |
| **Előfeltétel** | 11. fejezet |
| **Törzsfeladatok** | 12.1–12.3. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch12`](samples/ch12) |

Van, aminek nem a sorban van a helye: egy címke a kép sarkán, egy gomb a képernyő alján, egy fejléc, amely görgetéskor is fent marad.

![A kezdőlap görgetés után: a fejléc fent maradt, jobb alul a Fel gomb](img/ch12.png)

## 12.1. Pozíció

![A relative, absolute, fixed és sticky pozíció vázlata](img/position.svg)

> **Új elem: `position`**
>
> | Érték | Hova kerül? | Megmarad a helye? |
> |---|---|---|
> | `static` | a szokásos helyére (ez az alap) | igen |
> | `relative` | a szokásos helyéhez képest eltolva | igen |
> | `absolute` | a legközelebbi olyan őséhez képest, amelynek a pozíciója nem `static` | nem |
> | `fixed` | az ablakhoz képest; görgetéskor sem mozdul | nem |
> | `sticky` | görgetéskor a megadott távolságnál megtapad | igen |
>
> Az eltolást a `top`, `right`, `bottom`, `left` adja meg. A `static` elemre ezek nem hatnak.

**Cél:** „Új” címke a flipper képének sarkán.

```html
<figure class="new">
  <span class="badge">Új</span>
  <img src="images/machine-pinball.jpg" alt="Kék flipperasztal" width="400" height="300">
  <figcaption><strong>Holdfény</strong>: tartsd játékban a golyót, ameddig csak bírod!</figcaption>
</figure>
```

```css
.new {
  position: relative;
}

.badge {
  position: absolute;
  top: 12px;
  left: 12px;
  padding: 0.25rem 0.75rem;
  color: white;
  background-color: #ff6b35;
  font-weight: 700;
}
```

![A flipper képe, a bal felső sarkában narancssárga Új címke](img/ch12-badge.png)

A két szabály összetartozik: a szülő `relative` (eltolás nélkül), a gyerek `absolute`. A szülő azért kapta, hogy a címke **hozzá képest** számolja a 12 képpontot.

> **Tipikus hiba: elrepült a címke**
>
> Ha a szülőről lemarad a `position: relative`, a címke az egész oldal bal felső sarkába ugrik. Az `absolute` elem addig megy felfelé a fában, amíg nem talál pozicionált őst.

## 12.2. Ami mindig látszik

**Cél:** a fejléc görgetéskor is fent marad, a sarokban „Fel” gomb van.

A lábléc „Vissza az oldal tetejére” linkjét vedd ki, és a `</footer>` után tedd be mindhárom oldalon:

```html
<a href="#" class="to-top">Fel</a>
```

```css
.to-top {
  position: fixed;
  right: 1rem;
  bottom: 1rem;
  padding: 0.5rem 1rem;
  color: #1b1b3a;
  background-color: #ffd166;
  border-radius: 8px;
  text-decoration: none;
}
```

A fejléc pedig megtapad:

```css
position: sticky;
top: 0;
z-index: 10;
```

(Ez a három sor a `header` szabály végére kerül.)

> **Új elem: `z-index`**
>
> Ha két pozicionált elem fedi egymást, a nagyobb `z-index` van felül. A `static` elemekre nem hat. Elég, ha a számok között rés van: 10, 20, 30. A 999999 annak a jele, hogy valaki már nem tudta, mi történik.

Próbáld ki: kattints a „szombati bajnokságot” linkre. A címsor a fejléc **alá** kerül, nem látszik! A böngésző a szakasz tetejét az ablak tetejéhez igazítja, és nem tud a megtapadt fejlécről. Ezért a `section` szabályába kerül még egy sor:

```css
scroll-margin-top: 13rem;
```

Ennyi helyet hagy fölötte, amikor odaugrik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Lefelé görgetsz. | A fejléc fent marad, a tartalom alatta csúszik el. |
| A „Fel” gombra kattintasz. | Az oldal tetejére ugrasz. |
| A gépek oldalán az „Új” címkét görgeted a fejléc alá. | A fejléc eltakarja. Ha törlöd a `z-index`-et, a címke fölötte úszik el. |

## 12.3. Melyiket mikor?

| Mit szeretnél? | Mivel? |
|---|---|
| kép, amelyet körbefolyik a szöveg | `float` |
| címke, ikon egy doboz sarkában | `relative` szülő + `absolute` gyerek |
| gomb, amely mindig ugyanott van a képernyőn | `fixed` |
| megtapadó fejléc | `sticky` |
| két-három doboz egymás mellett | Flexbox vagy Grid, a következő fejezetben |

Az `absolute` ne legyen megszokás: ha az egész oldalt képpontra odaillesztett dobozokból rakod össze, az első telefonon szétesik.

## Mit látsz?

Rajzold le, hol lesz a három doboz, aztán próbáld ki.

```html
<style>
  .stage {
    position: relative;
    width: 300px;
    height: 200px;
    background-color: lightgray;
  }

  .a,
  .b,
  .c {
    width: 80px;
    height: 80px;
  }

  .a {
    background-color: tomato;
  }

  .b {
    background-color: gold;
    position: absolute;
    right: 0;
    bottom: 0;
  }

  .c {
    background-color: seagreen;
    position: relative;
    left: 40px;
    top: -40px;
  }
</style>
```

```html
<div class="stage">
  <div class="a"></div>
  <div class="b"></div>
  <div class="c"></div>
</div>
```

Melyik takarja el a másikat, az `a` vagy a `c`? Miért?

## Gyakorló feladatok

### 12/1. Leárazva ★★☆

**Kapott fájlok:** [`files/12-1-product`](files/12-1-product): [`texts.txt`](files/12-1-product/texts.txt), [`images`](files/12-1-product/images) mappa

![Termékkártya: a jobb felső sarkán kilógó piros kör „−30%” felirattal, a kép alján áttetsző sávban a termék neve](img/t12-1.png)

1. A kártya 300 képpont széles.
2. A kör 64 képpontos, és 16 képponttal kilóg a kártya sarkából, felfelé is, jobbra is.
3. A termék neve a **kép** alján ül, teljes szélességben, 75%-ban átlátszatlan sötét sávon. Ehhez a kép és a név közös dobozba kerül. Ha a sáv pár képponttal a kép alá lóg: a kép sorközi elem, a `display: block` segít.
4. A `top` helyett `bottom`-mal igazítsd. Miért jobb így, ha a kép magassága változik?
5. A kör akkor is legyen felül, ha eltűnt a kép mögött.

### 12/2. Regény folytatásokban ★★☆

**Kapott fájl:** [`files/12-2-reading`](files/12-2-reading): [`texts.txt`](files/12-2-reading/texts.txt)

![Görgetés közben fent marad a regény címe, lent a sütikről szóló sáv](img/t12-2.png)

1. A fejléc görgetéskor az ablak tetején marad.
2. A sütis sáv mindig az ablak alján van, teljes szélességben.
3. Az utolsó sor is elolvasható: a sáv nem takarhatja el. Mire kell ehhez helyet hagyni?
4. A fejezetcímek is tapadjanak meg, közvetlenül a fejléc **alatt**. A következő fejezet címe tolja ki az előzőt. Ehhez minden fejezet külön `section` legyen: a megtapadó elem csak addig marad fent, amíg a **szülője** látszik. Adj nekik háttérszínt is, különben a szöveg átlátszik mögöttük.

## Összefoglalás

- `relative` szülő és `absolute` gyerek: címke egy doboz sarkában.
- `fixed`: az ablakhoz képest, `sticky`: görgetéskor megtapad.
- `z-index`: csak pozicionált (és a flex-, rácselemek közti) sorrendet szabja meg.

> **Vizsgaszemmel**
>
> - A „rögzített” menü a `position: fixed`. Ilyenkor a tartalom alá csúszik: a `body`-nak a menü magasságával egyező felső térköz kell.
> - Ha egy feliratot „a képre ráhelyezve” kérnek, `relative` szülő és `absolute` gyerek a megoldás.
