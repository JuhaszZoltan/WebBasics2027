# 3. Listák és táblázatok

| | |
|---|---|
| **Témakör** | felsorolás, számozott lista, egymásba ágyazás, táblázat, összevont cella |
| **Előfeltétel** | 2. fejezet: két oldal, köztük linkek |
| **Törzsfeladatok** | 3.1–3.4. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch03`](samples/ch03) |

Elkészül a harmadik oldal: a **Látogatás**, a nyitvatartással, az árakkal és a tudnivalókkal.

![A Látogatás oldal listákkal és két táblázattal](img/ch03.png)

A táblázatoknak még nincs szegélyük. Ez nem hiba: a vonal is kinézet, azt a 10. fejezetben, CSS-sel rajzolod meg.

## 3.1. Felsorolás

**Cél:** lista arról, mit hozzon magával a látogató.

Hozd létre a `visit.html` fájlt a szokásos vázzal, `Látogatás – Pixelpince` címmel, a böngészőfül ikonjával és egy `<h1>Látogatás</h1>` címsorral. Alá írd:

```html
<h2>Mit hozz magaddal?</h2>
<ul>
  <li>jókedvet</li>
  <li>egy barátot, mert két játékgépünk kétszemélyes:
    <ul>
      <li>Neon Rali</li>
      <li>Űrkapitány</li>
    </ul>
  </li>
  <li>pulóvert: a pince nyáron is hűvös</li>
</ul>

<h2>Így juthatsz játékhoz</h2>
```

(Az utolsó sor már a következő részhez tartozik.)

> **Új elem: `ul` és `li`**
>
> - `ul` (unordered list): felsorolás, ahol a sorrend mindegy. Pont kerül az elemek elé.
> - `li` (list item): a lista egy eleme. Az `ul`-en belül közvetlenül **csak `li` lehet**.
> - Egymásba ágyazás: a belső lista teljes egészében a külső lista egyik `li` elemén **belül** van, a szövege után.
>
> Az Emmettel gyorsabb: `ul>li*3`, majd **Tab**.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az oldalt. | Három pont, a második alatt beljebb kettő, más alakú jellel. |
| A belső `<ul>`-t a `</li>` **után** teszed. | A böngésző ugyanazt mutatja, a kód mégis hibás. Az 5. fejezetben megtudod, ki szól érte. Tedd vissza! |

## 3.2. Számozott lista

**Cél:** lépések, ahol számít a sorrend.

```html
<h2>Így juthatsz játékhoz</h2>
<ol>
  <li>Válts zsetont a pultnál.</li>
  <li>Állj be a kiválasztott gép sorába.</li>
  <li>Játssz, amíg ki nem esel.</li>
</ol>
```

> **Új elem: `ol`**
>
> Az `ol` (ordered list) számozott lista. A számokat a böngésző írja, te ne: ha beszúrsz egy új elemet, a többi magától átszámozódik. A `start="5"` attribútummal öttől indul, a `type="A"` betűkkel számoz.

**Mikor melyik?** Ha felcserélhetsz két sort úgy, hogy az értelme ugyanaz marad, `ul`. Ha nem, `ol`.

> **Jó tudni: leíró lista**
>
> Fogalom és magyarázat párokhoz a `dl` való: benne `dt` a kifejezés, `dd` a leírása.
>
> ```html
> <dl>
>   <dt>Zseton</dt>
>   <dd>Fémérme, egy játékra elég.</dd>
> </dl>
> ```

## 3.3. Lista a menüben

A linkjeid eddig egy bekezdésben sorakoztak. A menü valójában lista: oldalak felsorolása. Az új oldalra is kell menü, a másik kettőn pedig a bekezdés helyére kerül:

```html
<ul>
  <li><a href="index.html">Kezdőlap</a></li>
  <li><a href="machines.html">Gépek</a></li>
  <li><a href="visit.html">Látogatás</a></li>
</ul>
```

Egyelőre függőleges és pontok vannak előtte. A 11. és a 13. fejezetben lesz belőle igazi menüsor, a HTML-hez akkor már nem nyúlsz.

## 3.4. Táblázat

**Cél:** nyitvatartás táblázatban, a `<h2>Nyitvatartás és árak</h2>` címsor alatt.

```html
<table>
  <caption>Nyitvatartás</caption>
  <tr>
    <th>Nap</th>
    <th>Nyitás</th>
    <th>Zárás</th>
  </tr>
  <tr>
    <td>Szerda–péntek</td>
    <td>15:00</td>
    <td>21:00</td>
  </tr>
```

> **Új elem: `table`, `tr`, `td`, `th`, `caption`**
>
> A táblázatot (table) **soronként** írod, nem oszloponként.
>
> - `tr` (table row): egy sor.
> - `td` (table data): egy cella adattal.
> - `th` (table header): fejléccella. Félkövér és középre zárt, és a képernyőolvasó tudja, hogy ez az oszlop neve.
> - `caption`: a táblázat címe. Mindig a `<table>` **első** eleme.
>
> Minden sorban ugyanannyi cella legyen. Emmettel: `table>tr*4>td*3`. Bővebben: [HTML table basics](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_table_basics) (MDN).

Folytasd a táblázatot szombattal (10:00–23:00) és vasárnappal (10:00–19:00), és zárd le: `</table>`. Kedden és hétfőn a Pixelpince zárva van.

Az ártáblázatban van egy új dolog: a zseton hétköznap és hétvégén ugyanannyiba kerül, ezért a két cella össze van vonva.

```html
<table>
  <caption>Árak</caption>
  <thead>
    <tr>
      <th>Jegy</th>
      <th>Hétköznap</th>
      <th>Hétvége</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1 zseton</td>
      <td colspan="2">200 Ft</td>
    </tr>
    <tr>
      <td>10 zseton</td>
      <td colspan="2">1800 Ft</td>
    </tr>
    <tr>
      <td>Napijegy</td>
      <td>3500 Ft</td>
      <td>4500 Ft</td>
    </tr>
  </tbody>
</table>
```

> **Új elem: `colspan`, `rowspan`, `thead`, `tbody`**
>
> - A `colspan="2"` azt mondja: ez a cella **két oszlop** széles. Abban a sorban így eggyel kevesebb `td` kell.
> - A `rowspan="2"` lefelé von össze: a cella két sor magas, és a következő sorból marad ki egy `td`.
> - A `thead` a fejlécsorokat, a `tbody` az adatsorokat fogja össze. Az oldalon nem látszik, de a CSS-ben külön lehet majd hivatkozni rájuk. Ha kihagyod, a böngésző a `tbody`-t odaképzeli.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed az Árak táblázatot. | A 200 Ft két oszlop alatt, a napijegynél két külön ár áll. |
| Törlöd a `colspan="2"` attribútumot. | A 200 Ft a „Hétköznap” alá húzódik, a „Hétvége” alatt üres a hely. |
| Két `td`-t írsz a `colspan`-es sorba. | A sor kilóg jobbra: négyoszlopos lett. Javítsd vissza! |

> **Jó tudni: mire nem való a táblázat?**
>
> A táblázat **adatokhoz** való. A kétezres évek elején az egész oldalt táblázatokból rakták össze: egy cella volt a menü, egy a tartalom. Ma erre a CSS való (13. fejezet). Ha egy táblázatnak nem tudsz fejlécet adni, valószínűleg nem is táblázat.

**Továbbfejlesztési lehetőségek:**

- Tedd be a hétfő–keddet is, egyetlen összevont cellával: „zárva”.
- Készíts táblázatot a gépekről: név, megjelenés éve, hány személyes. Az első oszlop cellái is `th`-k legyenek.

## Mit látsz?

Hány sora és hány oszlopa van ennek a táblázatnak? Rajzold le, aztán ellenőrizd.

```html
<table>
  <tr>
    <th rowspan="2">Gép</th>
    <th colspan="2">Rekord</th>
  </tr>
  <tr>
    <th>Pont</th>
    <th>Név</th>
  </tr>
  <tr>
    <td>Labi 8</td>
    <td>31 400</td>
    <td>Zsófi</td>
  </tr>
</table>
```

## Kapott oldal

Ez a lista a böngészőben jól néz ki. Mi a baj vele, és hogyan lenne helyes?

```html
<p>1. Vedd ki a zsetont.</p>
<p>2. Dobd be a nyílásba.</p>
<p>3. Nyomd meg a START gombot.</p>
```

## Gyakorló feladatok

### 3/1. Tábori csomaglista ★☆☆

**Kapott fájl:** [`files/03-1-packing-list`](files/03-1-packing-list): [`texts.txt`](files/03-1-packing-list/texts.txt)

![Egymásba ágyazott, pontozott lista, alatta számozott lista](img/t03-1.png)

1. Az első lista kétszintű. A belső lista a külső lista **elemén belül** van.
2. A második sorrendje számít, tehát számozott.
3. Vigyázz: a rossz helyre tett belső lista a böngészőben jól látszik, mégis hiba. Az 5. fejezettől ezt egy ellenőrző program is megmondja.

### 3/2. A 7-es busz ★★☆

**Kapott fájlok:** [`files/03-2-bus-timetable`](files/03-2-bus-timetable): [`texts.txt`](files/03-2-bus-timetable/texts.txt), [`style.css`](files/03-2-bus-timetable/style.css)

![Menetrend: óránként a munkanapi, szombati és vasárnapi indulások percei](img/t03-2.png)

A kapott stíluslap csak vonalakat rajzol a cellák köré. A `<head>`-be kell hozzá ez a sor, a magyarázata a 7. fejezetben van:

```html
<link rel="stylesheet" href="style.css">
```

1. A táblázatnak címe van (`caption`), a fejlécsor és az első oszlop fejléccella.
2. A „nem jár” három soron át tart.
3. A 23 órás sorban egyetlen cella foglalja el a maradék három oszlopot.
4. Rajzold le előbb papírra, és számold meg, hány cella kerül az egyes sorokba.

### 3/3. Órarend ★★★

**Kapott fájlok:** [`files/03-3-school-timetable`](files/03-3-school-timetable): [`texts.txt`](files/03-3-school-timetable/texts.txt), [`style.css`](files/03-3-school-timetable/style.css) (vonalak a cellák köré, a 3/2. feladatban leírt sorral kötöd be)

![Órarend három napra, két duplaórával és egy közös ebéddel](img/t03-3.png)

1. A webszerkesztés és a programozás duplaóra, de **nem ugyanabban a sorban** kezdődik.
2. A közös ebéd mindhárom nap alatt végigér.
3. Hány `td` van a 2. és hány a 4. óra sorában? Írd megjegyzésbe a kódba.

**Ráadás:** készítsd el a saját órarendedet, mind az öt nappal.

**A saját oldaladon:** legyen rajta egy számozott és egy sima lista, valamint a heti órarended vagy edzésterved táblázatban.

## Összefoglalás

- `ul`: ahol a sorrend mindegy, `ol`: ahol nem. Közvetlenül csak `li` lehet bennük.
- Táblázat: `table` → `caption`, majd `tr` soronként, benne `th` vagy `td`.
- `colspan`: szélesebb cella, `rowspan`: magasabb cella. Amennyivel nagyobb, annyi `td` marad el.

> **Vizsgaszemmel**
>
> - A táblázat jellemzően több értékelési elem: megvan-e a `caption`, `th`-k vannak-e a fejlécben, jó-e az összevonás. Haladj soronként, és minden sor után számold meg a cellákat.
> - A listák szövegét megkapod: másold be, jelöld ki a sorokat, és a VS Code *Emmet: Wrap with Abbreviation* parancsával (**F1**, majd írd be a nevét) egyszerre tehetsz köréjük `ul>li*` szerkezetet.
> - A beágyazott listánál a belső lista a külső `li`-n belül legyen: ez a leggyakoribb validálási hiba.
