# 18. Ismerkedés a JavaScripttel

| | |
|---|---|
| **Témakör** | a JavaScript szerepe, beágyazás, külső fájl, konzol, első program |
| **Előfeltétel** | 17. fejezet; ha már programoztál valamilyen nyelven, előny |
| **Törzsfeladatok** | 18.1–18.4. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch18`](samples/ch18) |

A HTML és a CSS leírja az oldalt, de nem **csinál** semmit. Ha egy gombnyomásra történnie kell valaminek, ahhoz program kell. A böngészők programozási nyelve a **JavaScript**.

Ez a fejezet kóstoló: látod, hogyan kerül az oldalra, és írsz egy működő kis programot. Részletesen a folytatásban, a [JavaScript-jegyzetben](https://github.com/JuhaszZoltan/JavaScriptBasics2027) tanulod.

## 18.1. Hello, Pixelpince!

**Cél:** az oldal üdvözli a látogatót.

Új mappa: `token-counter`. Benne egy `hello.html`:

```html
<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>JavaScript-próba</title>
</head>
<body>
  <h1>JavaScript-próba</h1>
  <script>
    alert("Hello, Pixelpince!");
  </script>
</body>
</html>
```

> **Új elem: `script` és `alert`**
>
> - A `<script>` elemen belül JavaScript áll. A böngésző a sorokat egymás után hajtja végre.
> - Az `alert("…")` felugró ablakot nyit. A szöveg idézőjelben van, az utasítás végén pontosvessző.
>
> Az `alert` próbához jó, valódi oldalon idegesítő: amíg nem kattintasz, az oldal áll.

**Ellenőrizd:** az oldal megnyitásakor felugrik az ablak, az **OK** után látszik a címsor is.

**Hol van máshol JavaScript?** Ugyanez a nyelv fut a szerveren (Node.js), asztali programokban (a VS Code is ilyen) és telefonos alkalmazásokban is. A böngészőben cserébe korlátozott: nem fér hozzá a látogató fájljaihoz, és más oldalak adataihoz sem.

> **Háttér: tíz nap és egy félrevezető név**
>
> 1995 tavaszán a Netscape felvett egy programozót, Brendan Eichet, hogy a böngészőjükbe tegyen egy egyszerű programnyelvet. Az első változatot májusban, tíz nap alatt írta meg, Mocha néven.
>
> Az év végére JavaScript lett belőle. A név üzleti döntés volt: a Java akkoriban a legdivatosabb nyelv volt, és a két cég, a Netscape és a Sun együttműködött. A két nyelvnek azon kívül, hogy mindkettőben van kapcsos zárójel, nem sok köze van egymáshoz. 1997-ben a nyelvből szabvány lett, ECMAScript néven; a mai változatok ezért kapnak olyan neveket, mint ES2025. (Forrás: Allen Wirfs-Brock és Brendan Eich: [JavaScript: The First 20 Years](https://zenodo.org/record/4960086).)

## 18.2. Külső fájl

**Cél:** a program külön fájlban, ahogy a CSS is.

Hozz létre egy `index.html` fájlt a Bootstrap-vázzal. A `<head>` végére:

```html
<script src="script.js" defer></script>
```

A `<body>` tartalma:

```html
<main class="container py-4">
  <h1>Zsetonszámoló</h1>
  <p class="lead">Hány játékra futja?</p>

  <p class="fs-3">
    <button type="button" id="minus" class="btn btn-outline-primary">−</button>
    <strong id="count">1</strong> zseton
    <button type="button" id="plus" class="btn btn-outline-primary">+</button>
  </p>
  <p>Fizetendő: <strong id="price">200</strong> Ft</p>

  <button type="button" id="theme" class="btn btn-dark">Sötét mód</button>
</main>
```

És egy `script.js` fájl, egyelőre egyetlen sorral:

```js
console.log("A zsetonszámoló elindult.");
```

> **Új elem: `src`, `defer`, `console.log`**
>
> - A `src` megmondja, melyik fájlban van a program. Ilyenkor a `<script>` és a `</script>` közé nem írsz semmit, de a záró címke akkor is kell.
> - A `defer` azt jelenti: „csak akkor futtasd, ha az oldal már beolvasva”. Enélkül a program olyan elemet keresne, amely még nincs ott.
> - A `console.log(…)` a böngésző **konzoljába** ír. A látogató nem látja, te igen: **F12**, *Console* fül.

**Ellenőrizd:** a konzolban megjelenik: „A zsetonszámoló elindult.”

> **Jó tudni: a konzolba írni is lehet**
>
> Gépeld be a konzolba, hogy `2 + 3`, és nyomj **Enter**t. Az eredmény azonnal ott van. Ez a leggyorsabb hely egy ötlet kipróbálásához.

## 18.3. Zsetonszámoló

**Cél:** a + és − gombbal állítható a darabszám, és az ár magától követi.

![A zsetonszámoló öt zsetonnal: fizetendő 1000 Ft](img/ch18.png)

```js
const tokenPrice = 200;
let count = 1;

const countText = document.querySelector("#count");
const priceText = document.querySelector("#price");

function showCount() {
  countText.textContent = count;
  priceText.textContent = count * tokenPrice;
}

document.querySelector("#plus").addEventListener("click", function () {
  count = count + 1;
  showCount();
});

document.querySelector("#minus").addEventListener("click", function () {
  if (count > 1) {
    count = count - 1;
  }
  showCount();
});
```

> **Új elem: amit a programban látsz**
>
> | Kód | Mit jelent? |
> |---|---|
> | `const tokenPrice = 200;` | egy név egy értékhez, amely nem változik |
> | `let count = 1;` | egy név egy értékhez, amely változhat |
> | `document.querySelector("#count")` | megkeresi az oldalon az elemet, ugyanolyan szelektorral, mint a CSS |
> | `elem.textContent = …` | kicseréli az elem szövegét |
> | `function showCount() { … }` | egy névvel ellátott utasítássor; `showCount()` futtatja le |
> | `elem.addEventListener("click", …)` | „ha rákattintanak, ezt csináld” |
> | `if (count > 1) { … }` | csak akkor hajtja végre, ha a feltétel igaz |

**Működés:**

1. Az oldal betöltésekor a program megjegyzi az árat és a darabszámot, és megkeresi a két szövegrészt.
2. A két gombhoz hozzáköt egy-egy függvényt. **Ezek még nem futnak le.**
3. Ha a + gombra kattintasz, a szám eggyel nő, és a `showCount()` kiírja az új darabszámot és árat.
4. A − gomb egynél nem megy lejjebb.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Négyszer a + gombra kattintasz. | 5 zseton, 1000 Ft. |
| Tízszer a − gombra. | 1 zseton, 200 Ft: tovább nem csökken. |
| A `defer` szót törlöd. | A konzolban piros hiba: `Cannot read properties of null`. A program előbb futott le, mint hogy a gombok létrejöttek volna. |
| A `tokenPrice` nevet a `showCount` függvényben elrontod, és kattintasz egyet. | `… is not defined`, mellette a fájl neve és a sor száma. |

## 18.4. Sötét mód

```js
document.querySelector("#theme").addEventListener("click", function () {
  document.documentElement.setAttribute("data-bs-theme", "dark");
});
```

Egyetlen attribútumot ír a `<html>` elemre, a színeket a Bootstrap cseréli le. A JavaScript gyakran csak ennyit csinál: átbillent egy kapcsolót, a többi a CSS dolga.

**Továbbfejlesztési lehetőségek:**

- A gomb másodszorra kapcsoljon vissza világosra.
- Tíz zsetontól az ár darabonként 180 Ft legyen.
- Adj hozzá „+10” gombot.

## Mit ír ki?

Mi jelenik meg a konzolban, és milyen sorrendben?

```js
let tokens = 3;
console.log("tokens");
console.log(tokens);
tokens = tokens - 1;
console.log(tokens * 200);
```

Miért más az első két sor?

## Gyakorló feladatok

Mindhárom feladathoz kész HTML-t kapsz: csak a `script.js` hiányzik mellőle.

### 18/1. Ne nyomd meg! ★☆☆

**Kapott fájl:** [`files/18-1-counter`](files/18-1-counter): [`index.html`](files/18-1-counter/index.html)

![Piros gomb, fölötte a „10 kattintás” felirat, alatta a „Megmondtam.” üzenet](img/t18-1.png)

1. Minden kattintás eggyel növeli a számot.
2. Tíz kattintásnál megjelenik alatta: „Megmondtam.” (A feltétel `count > 9` is lehet. A „pontosan tíz” jele a három egyenlőségjel: `count === 10`.)
3. Húsznál jelenjen meg valami más. Te döntöd el, mi.

### 18/2. Csocsóbajnokság ★★☆

**Kapott fájl:** [`files/18-2-scoreboard`](files/18-2-scoreboard): [`index.html`](files/18-2-scoreboard/index.html)

![Pontozótábla: kék 3, piros 1, mindkettő alatt Gól! gomb, legalul Új meccs](img/t18-2.png)

1. Két számláló, két gomb, két nagy szám.
2. A kiírás egyetlen `show` nevű függvényben van, és mindhárom gomb ezt hívja.
3. Az „Új meccs” mindkettőt nullázza.
4. **Ráadás:** tíz gólnál írja ki a konzolba, ki nyert.

### 18/3. Elárulom a végét ★★☆

**Kapott fájl:** [`files/18-3-spoiler`](files/18-3-spoiler): [`index.html`](files/18-3-spoiler/index.html)

![Filmkritika, alatta sárga dobozban a megoldás, a gomb felirata: Inkább elfelejtem](img/t18-3.png)

A film végét tartalmazó bekezdésen a `hidden` attribútum van, ezért nem látszik. JavaScriptből ez egy igaz-hamis érték: `spoiler.hidden = false;` megmutatja.

1. A gombra kattintva megjelenik a szöveg, és a gomb felirata „Inkább elfelejtem” lesz.
2. Újabb kattintásra elrejti, és a felirat is visszavált. Az `if (spoiler.hidden) { … } else { … }` szerkezettel oldd meg: az `else` ága akkor fut le, ha a feltétel nem igaz.
3. Hogyan olvasná el a film végét valaki a gomb nélkül? (Segít a **Ctrl+U**.)

## Összefoglalás

- JavaScript: ami az oldalon **történik**.
- Külön fájlba kerül: `<script src="script.js" defer></script>`.
- `console.log` és **F12**: innen tudod meg, mi zajlik.
- Megkeresed az elemet, eseményt kötsz hozzá, és megváltoztatod az oldalt. Ez a három lépés ismétlődik mindenhol.

> **Vizsgaszemmel**
>
> - Az alapvizsga weboldalas része HTML-ről és CSS-ről szól, JavaScriptet jellemzően nem kell írni hozzá. A Bootstrap mozgó elemeihez viszont be kell kötnöd a kész fájlt.
