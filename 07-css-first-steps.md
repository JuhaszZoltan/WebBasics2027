# 7. CSS: az első stíluslap

| | |
|---|---|
| **Témakör** | szabály, szelektor, tulajdonság; a CSS három helye; rangsor; színek |
| **Előfeltétel** | 4. fejezet: szemantikus oldalak, `id` és `class` |
| **Törzsfeladatok** | 7.1–7.6. |
| **Becsült idő** | 2 × 90 perc |
| **Mintakód** | [`samples/ch07`](samples/ch07) |

Eddig a böngésző döntött a kinézetről. Innentől te.

![A kezdőlap színekkel: krémszínű háttér, lila címsorok, narancsbarna linkek](img/ch07.png)

## 7.1. Egy szabály

**Cél:** a stíluslap megvan, be van kötve, és a háttér krémszínű.

1. Hozz létre egy `style.css` fájlt az `index.html` mellett.
2. Mindhárom HTML-oldal `<head>` részébe írd be, az ikon sora alá:

```html
<link rel="stylesheet" href="style.css">
```

3. A `style.css` fájlba pedig:

```css
/* A Pixelpince stíluslapja. A 7. fejezet végállapota: az első stíluslap */

body {
  color: #1b1b3a;
  background-color: #fff8e7;
}
```

> **Új elem: a CSS-szabály**
>
> ```css
> h1 {
>   color: purple;
> }
> ```
>
> - `h1`: a **szelektor** (selector), vagyis kire vonatkozik.
> - `color`: a **tulajdonság** (property), vagyis mit állítasz.
> - `purple`: az **érték** (value). A sor végén pontosvessző áll.
> - A kapcsos zárójelben akárhány sor lehet. Az egész együtt egy **szabály** (rule).
>
> A megjegyzés jele `/* … */`. A HTML-féle `<!-- -->` itt nem működik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod mindhárom oldalt. | Mindhárom háttere krémszínű: egyetlen fájl szabja meg mindet. |
| Lehagyod a `color` sor végéről a pontosvesszőt. | A **következő** sor is elromlik: a háttér fehér marad. |
| A `background-color` helyett `backround-color`-t írsz. | Nem történik semmi, hibaüzenet sincs. A CSS csendben átugorja, amit nem ért. |

## 7.2. A CSS három helye

Ugyanazt háromféleképpen is megadhatod:

| Neve | Hova írod? | Mikor jó? |
|---|---|---|
| **külső** (external) | külön `.css` fájlba, `<link>`-kel bekötve | szinte mindig: egy fájl, sok oldal |
| **belső** (internal) | a `<head>`-be, `<style>` és `</style>` közé | egyetlen oldalnál, gyors próbához |
| **soron belüli** (inline) | az elem `style` attribútumába | nagyon ritkán: egyetlen elemre hat, és nehéz felülírni |

```html
<style>
  h2 {
    color: teal;
  }
</style>
```

```html
<p style="color: teal; font-weight: bold">Ma zárva.</p>
```

A jegyzetben végig külső stíluslapot használunk. A másik kettőt ismerd fel, mert sok régi oldalon és a vizsgán is találkozhatsz velük.

## 7.3. Szelektorok

**Cél:** címsorok, linkek, a pontszám, a figyelmeztetés és a bajnokság külön színnel.

```css
h1,
h2 {
  color: #7b2d8b;
}

a {
  color: #b3401a;
}

a:hover {
  color: #7b2d8b;
}

.score {
  color: white;
  background-color: #1b1b3a;
}

.notice {
  background-color: #ffe8a3;
}

#cup {
  background-color: rgb(255 255 255 / 60%);
}
```

> **Új elem: az alapszelektorok**
>
> | Szelektor | Neve | Kire hat? |
> |---|---|---|
> | `*` | univerzális (universal) | minden elemre |
> | `h2` | elem (type) | minden `h2`-re |
> | `.notice` | osztály (class) | ahol `class="notice"` van |
> | `#cup` | azonosító (id) | az egyetlen `id="cup"` elemre |
> | `h1, h2` | csoport | mindkettőre: ugyanaz a szabály többre |
>
> A pontot és a kettőskeresztet a **CSS-ben** írod ki, a HTML-ben nem.

> **Új elem: összetett szelektorok**
>
> | Szelektor | Kire hat? |
> |---|---|
> | `nav a` | minden linkre, amely **bárhol** a `nav`-on belül van (leszármazott) |
> | `main > h1` | arra a `h1`-re, amelynek a `main` a **közvetlen** szülője (gyerek) |
> | `p.notice` | arra a `p`-re, amelyiknek `notice` osztálya van. Nincs szóköz! |
> | `.notice.big` | arra, amelyiknek **mindkét** osztálya megvan. Itt sincs szóköz. |
> | `a:hover` | a linkre, amíg fölötte van az egér |
>
> A `:hover` **álosztály** (pseudo-class): nem egy elemet jelöl, hanem az elem egy állapotát. Linkeknél ilyen még a `:link` (még nem járt ott a látogató), a `:visited` (már járt), a `:focus-visible` (billentyűzettel ide lépett) és az `:active` (épp kattint).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A linkek fölé viszed az egeret. | Lilára váltanak. |
| A „48 200 pont” szöveget nézed. | Fehér betű sötétkék háttéren. A szöveg többi része nem változott. |
| A `.score` elől törlöd a pontot. | A pontszám visszaváltozik: a böngésző `<score>` nevű elemet keres. |

## 7.4. Ki győz?

Mi történik, ha két szabály ugyanarra az elemre mást mond?

```css
p {
  color: blue;
}

.score {
  color: green;
}

#record {
  color: red;
}
```

```html
<p class="score" id="record">48 200 pont</p>
```

A szöveg **piros** lesz, bármilyen sorrendben írod a három szabályt.

> **Új elem: rangsor és sorrend**
>
> A böngésző sorban ezeket nézi:
>
> 1. **Fajsúly** (specificity): a pontosabb szelektor győz. Azonosító > osztály és álosztály > elem.
> 2. **Sorrend:** ha egyforma a fajsúly, az **utolsó** győz.
>
> A fajsúlyt három számmal szokás leírni: hány azonosító, hány osztály, hány elem van a szelektorban.
>
> | Szelektor | Azonosító, osztály, elem |
> |---|---|
> | `p` | 0, 0, 1 |
> | `nav a` | 0, 0, 2 |
> | `.score` | 0, 1, 0 |
> | `nav a:hover` | 0, 1, 2 |
> | `#cup p` | 1, 0, 1 |
>
> Balról jobbra hasonlítod össze: `.score` erősebb, mint akárhány elem együtt. A soron belüli stílus mindet megelőzi. Az érték után írt `!important` még azt is, de kerüld: ha egyszer elkezded, a következő javításhoz is az kell.
>
> Ettől **kaszkádolt** (cascading) a CSS: a szabályok egymásra rétegződnek. Bővebben: [Handling conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Handling_conflicts) (MDN).

> **Új elem: öröklődés**
>
> A `body`-nak adott betűszín minden bekezdésben, listában és cellában érvényes. A szöveghez tartozó tulajdonságok **öröklődnek** (inheritance): `color`, `font-family`, `line-height`, `text-align`. A dobozhoz tartozók nem: ha a `body` keretet kap, a bekezdések nem. A link azért marad más színű, mert a böngésző alapstílusa külön beállítja.

**A DevTools megmutatja, ki győzött.** Kattints jobb gombbal a pontszámra, *Vizsgálat*. A *Styles* fülön látszik minden szabály, amely az elemre hat, fölül a legerősebb. Amit felülírtak, az **át van húzva**.

## 7.5. Színek

Ugyanaz a sötétkék ötféleképpen:

| Írásmód | Példa | Mit jelent? |
|---|---|---|
| név | `navy`, `tomato`, `gold` | közel 150 név van; próbához jó |
| hexadecimális | `#1b1b3a` | piros, zöld, kék, kettő-kettő jegyen, 00-tól ff-ig. Az `#fff` a `#ffffff` rövidítése. |
| `rgb()` | `rgb(27, 27, 58)` | piros, zöld, kék, 0-tól 255-ig |
| `rgba()` | `rgba(27, 27, 58, 0.5)` | a negyedik szám az átlátszóság: 0 láthatatlan, 1 teljesen fedő |
| `hsl()` | `hsl(240, 36%, 17%)` | színárnyalat 0–360 fok, telítettség, világosság. Könnyű belőle sötétebbet vagy világosabbat csinálni. |

> **Jó tudni: vessző vagy szóköz?**
>
> A mai CSS-ben a vessző elhagyható, és az átlátszóság perjel után, százalékkal is megadható: `rgb(27 27 58 / 50%)`. A külön `rgba()` és `hsla()` név sem kell már, de mindkettő működik. A vizsgán és a régebbi kódokban a vesszős alakkal találkozol: mindkettőt olvasnod kell tudni.

> **Új elem: `opacity`**
>
> Az `opacity: 0.5` az **egész elemet** teszi félig átlátszóvá, a szövegével és a képeivel együtt. Ha csak a háttér legyen áttetsző, a háttérszínnek adj átlátszóságot.

**Válassz olvasható színpárt!** A világosszürke szöveg fehér alapon szép lehet, de napfényben, telefonon senki nem olvassa el. A betű és a háttér között legalább **4,5 : 1** arányú legyen a kontraszt. A DevToolsban a színminta négyzetére kattintva megnézheted az értékét.

> **Háttér: a lila, amelynek neve van**
>
> A CSS színneveinek többsége egy régi grafikus rendszerből, az X11-ből származik. Egy kivétel van. Eric Meyer, a CSS egyik legismertebb oktatója, 2014 júniusában elveszítette a lányát: Rebecca a hatodik születésnapján halt meg agydaganatban. A kedvenc színe a lila volt.
>
> A webes közösség azt javasolta, hogy a `#663399` kód kapja meg a nevét. A CSS-ért felelős munkacsoport néhány nap múlva elfogadta. A `rebeccapurple` azóta minden böngészőben működik. A név így, „purple”-lel a végén teljes: Rebecca azt kérte, hatéves korától már ne a becenevén szólítsák. (Forrás: [Eric Meyer blogja](https://meyerweb.com/eric/thoughts/2014/06/19/rebeccapurple/).)

## 7.6. A CSS ellenőrzése

A böngésző a hibás sort szó nélkül kihagyja, ezért a CSS-nek is van validátora: [jigsaw.w3.org/css-validator](https://jigsaw.w3.org/css-validator/). Ugyanúgy működik, mint a HTML-é: feltöltöd a fájlt, vagy bemásolod a szöveget.

A VS Code is segít: az ismeretlen tulajdonságot aláhúzza.

## Mi lesz a színe?

```css
main p {
  color: brown;
}

.notice {
  color: navy;
}

p {
  color: gray;
}
```

```html
<main>
  <p>első</p>
  <p class="notice">második</p>
  <div class="notice">
    <p>harmadik</p>
  </div>
</main>
<p>negyedik</p>
```

*Segítség:* a harmadiknál gondold végig, mi öröklődik, és mi vonatkozik közvetlenül az elemre.

## Kapott stíluslap

Öt hiba miatt nem az történik, amit az írója szeretett volna. Keresd meg őket!

```css
h1 {
  color: #7b2d8;
}

notice {
  background-color: gold;
}

nav a {
  colour: white
  background-color: black;
}

<!-- lábléc -->
footer {
  color: gray;
}
```

## Gyakorló feladatok

### 7/1. Időjárás-jelentés ★☆☆

A HTML kész, **nem írhatsz bele**. A stíluslap még hiányzik.

**Kapott fájl:** [`files/07-1-weather`](files/07-1-weather): [`index.html`](files/07-1-weather/index.html)

![A szombat sárga, a vasárnap kék dobozban, a viharjelzés piros háttéren fehér betűkkel](img/t07-1.png)

1. Nézd meg a `<head>`-ben, milyen néven várja az oldal a stíluslapot, és hozd létre.
2. A szöveg `#22333b`, az oldal háttere `#eaf4f4`, a főcím `#005f73`.
3. A napos nap háttere `#ffe8a3`, az esősé `#bcd4e6`.
4. A hőmérsékletek `#ae2012` színűek. A viharjelzés háttere ugyanez, a szövege fehér.
5. A linkek színe a főcímé, az egér alatt `#ee9b00`.
6. Hány szabályt írtál? Nyolcnál több nem kell.

### 7/2. Szelektorvadászat ★★☆

**Kapott fájl:** [`files/07-2-selectors`](files/07-2-selectors): [`index.html`](files/07-2-selectors/index.html)

![Állatmenhely oldala: lila címsorok, sárga háttér az új kutyák, rózsaszín az új macska mögött](img/t07-2.png)

Hét szabályt írj, mindegyiket **egyetlen** szelektorral vagy szelektorlistával. A HTML-hez nem nyúlhatsz.

1. Minden címsor lila.
2. Minden új lakó háttere sárga.
3. Az új macskáké viszont rózsaszín.
4. Aki új **és** félénk, annak a szövege piros.
5. A bekezdések szürkék, de csak a `main` elemen belül.
6. A fejléc linkjei zöldek, a láblécé marad kék.
7. Ugyanezek a linkek az egér alatt narancssárgák.

**Fejtörő:** cseréld meg a 2. és a 3. szabály sorrendjét. Miért nem változik semmi?

### 7/3. Színpaletta ★☆☆

Készíts oldalt öt bekezdéssel, mindegyik egy-egy színminta: a háttere a szín, a szövege a szín kódja.

1. Használj mindegyikből legalább egyet: színnév, `#` kód, `rgb()`, `hsl()`.
2. A sötét minták szövege fehér, a világosaké fekete.
3. Ellenőrizd a kontrasztot a fejlesztői eszközök színválasztójában: a sima szövegnél 4,5 a határ.
4. Az utolsó kettő ugyanaz a szín legyen, két különböző módon megadva.

**A saját oldaladon:** válassz három színt (például a [coolors.co](https://coolors.co/) oldalon): egy sötétet a szövegnek, egy világosat a háttérnek, egy élénket a kiemeléshez, és írd meg a stíluslapot.

## Összefoglalás

- Szabály: szelektor, majd `{ tulajdonság: érték; }`.
- Elem: `h1`, osztály: `.név`, azonosító: `#név`, bármi: `*`.
- Azonosító > osztály > elem. Egyforma fajsúlynál az utolsó győz.
- A szövegtulajdonságok öröklődnek, a dobozé nem.

> **Vizsgaszemmel**
>
> - A feladat jellemzően „csatolt stíluslapot” kér: az inline stílusért akkor sem jár pont, ha jól néz ki.
> - Ha semmi nem változik, először a `<link>`-et ellenőrizd: jó a fájlnév, megvan a `rel="stylesheet"`?
> - A színkódot másold. Az `#7b2d8b` egyetlen elhagyott jegytől érvénytelen, és a sor hatástalan.
