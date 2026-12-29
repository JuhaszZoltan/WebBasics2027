# C függelék: válaszok és megoldások

A „Mit látsz?” és a „Kapott …” részek válaszai, végül a három vizsgafeladatsor megoldása. A gyakorló feladatokhoz nincs megoldás: azoknál több jó út is van, a böngésző és a validátor megmondja, jó-e a tiéd.

## C.1. HTML és Git (1–6. fejezet)

**1. fejezet, Mit látsz?** 1) Egyetlen sor: „Egy kettő három”. 2) A „csak zsetonnal” félkövér, benne a „zsetonnal” dőlt is. 3) A címsor és a „Holnap nyitva.”; a megjegyzés nem látszik. 4) Az oldalon semmi: a `title` tartalmát a böngésző nem rajzolja ki, de a fülre kiírja. A validátor hibának veszi.

**1. fejezet, Kapott oldal.** A `<title>` nincs lezárva (`</title>` helyett `<title>` áll), ezért minden a cím része lesz, és az oldal üres. A `Szörpbár` legyen a `h1`, a kínálat bekezdés vagy lista, nem fordítva. A `<br><br>` helyett új `<p>` kell. Hiányzik a `lang="hu"` és a `<meta charset="UTF-8">`.

**2. fejezet, Mit látsz?** A b): a `pages` mappából egyet fel kell lépni. A d) a `\` miatt hibás.

**3. fejezet, Mit látsz?** Három sor, három oszlop. A „Gép” két sor magas, a „Rekord” két oszlop széles. **Kapott oldal:** a számokat kézzel írták a bekezdésekbe. Helyesen: `<ol>`, benne három `<li>`, számok nélkül.

**4. fejezet, Mit látsz?** A `strong` szülője az első `p`. Az `h3` testvére a két `p`, közös szülőjük az `article`. **Kapott oldal:** `header`, `nav`, `main`, `article`, `footer`. Egyik `div` sem kötelező, hogy maradjon.

**5. fejezet, Kapott oldal.** 1) A `caption` nem a táblázat első eleme. 2) A csellónál hiányzik egy cella. 3) A `href="contact.html` után lemaradt az idézőjel. 4) A `h1` után `h4` következik. 5) A `#rules` sehova nem mutat: ilyen azonosító nincs az oldalon. Az utolsót a validátor nem jelzi.

**6. fejezet, Mit ír ki?** Az `index.html` változása benne van, a `rules.html` nincs: a `-a` csak a már követett fájlokra hat. A `git status` *untracked* fájlként mutatja. Előbb `git add .` kell.

## C.2. CSS és Bootstrap (7–18. fejezet)

**7. fejezet, Mi lesz a színe?** első: barna; második: sötétkék (az osztály erősebb két elemnél); harmadik: barna (a sötétkéket csak örökölné, a `main p` viszont közvetlenül rá vonatkozik); negyedik: szürke. **Kapott stíluslap:** a színkód csak ötjegyű; a `notice` elől hiányzik a pont; `colour` helyett `color`; a sor végéről lemaradt a pontosvessző; a megjegyzés HTML-féle, ezért a `footer` szabálya is elvész.

**8. fejezet, Mekkora?** 20, 40 és 12,8 képpont. A `2em` a `section` 20 képpontjának kétszerese, a `0.8rem` viszont a gyökér 16 képpontjából számol.

**9. fejezet, Mekkora a doboz?** 1) 250, illetve 200 képpont. 2) 200, illetve 150 képpont. 3) 270, illetve 220 képpont.

**10. fejezet, Kapott stíluslap.** A háttérkép útja `../images/pixels.png`: a `css` mappából előbb ki kell lépni. A `border-radius: 12` mértékegység nélkül érvénytelen, `12px` kell. A `border-spacing` helyett `border-collapse: collapse`.

**11. fejezet, Mit látsz?** Az „első” a piros négyzet jobb oldalán, fönt van, a „második” a négyzet alatt. A `clear` nélkül a „második” is a négyzet mellé kerül, az „első” alá. Ha `div` helyett `span` áll ott, semmi nem változik: a lebegő elem blokk lesz, ezért a szélessége és a magassága is érvényes.

**12. fejezet, Mit látsz?** Az `a` a bal felső, a `b` a jobb alsó sarokban van. A `c` a szokásos helyéről (közvetlenül az `a` alól) 40 képponttal jobbra és feljebb csúszik, ezért részben eltakarja az `a`-t: a pozicionált elem a nem pozicionált fölé kerül.

**13. fejezet, Mit látsz?** 1) Egy sorban: bal szél, közép, jobb szél. 2) Egymás alatt, a jobb szélen. 3) Két oszlop: az első sorban kettő, a másodikban bal oldalt egy.

**14. fejezet, Mi lesz az eredmény?** 500: fekete, 600 és 800: kék, 1000: piros. Felcserélve 1000 képpontnál is kék: mindkét feltétel igaz, és az utolsó szabály győz.

**15. fejezet, Mit látsz?** 400: egymás alatt A, B, C. 800: A és B egymás mellett, C alattuk teljes szélességben. 1300: egy sorban, negyed, negyed, fél. **Kapott kód:** hiányzik a `row`, és `colmd-6` helyett `col-md-6` kell.

**16. fejezet, Mit látsz?** Nagy, teljes szélességű, teli piros gomb, és a felirata sem olvasható, mert az is piros. A `btn-outline-danger` átírja a betű színét, a `btn-danger` háttere viszont megmarad. A két színosztály közül csak az egyik kell. **Kapott oldal:**

```html
<nav class="navbar navbar-expand-lg bg-light">
  <div class="container">
    <a class="navbar-brand" href="#">Sakk-klub</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nav" aria-label="Menü">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="nav">
      <ul class="navbar-nav ms-auto">
        <li class="nav-item"><a class="nav-link" href="#">Tagok</a></li>
        <li class="nav-item"><a class="btn btn-primary" href="#">Belépek</a></li>
      </ul>
    </div>
  </div>
</nav>
```

A `navbar-light` az 5-ösben fölösleges: a világos az alap.

**17. fejezet, Mit látsz?** 500 képponton egy, 800-on kettő, 1300-on négy kártya van egy sorban. Mindegyik kártya egyforma magas (`h-100`), de a gomb csak az elsőben kerül az aljára: a másodikból hiányzik a `d-flex flex-column` és az `mt-auto`. **Kapott oldal:** a táblázaton a `table` osztály is kell a `table-striped` mellé; `badge-success` helyett `text-bg-success`; `warning` helyett `alert-warning`.

**18. fejezet, Mit ír ki?**

```text
tokens
3
400
```

Az első sorban idézőjel van: maga a `tokens` szó jelenik meg. A másodikban nincs: a változó értéke.

## C.3. A vizsgafeladatsorok megoldása

A teljes, megjegyzésekkel ellátott megoldások a letölthető mintakódok között vannak. A táblázatok megmutatják, melyik elvárást melyik fájl melyik sorában keresd: ott egy megjegyzés áll, alatta a hozzá tartozó kód.

Ez egy lehetséges megoldás. Ha a tiéd másképp éri el ugyanazt, és a kért nevek egyeznek, az is teljes értékű.

### „A” feladatsor

[`samples/exam-a/index.html`](samples/exam-a/index.html), [`samples/exam-a/css/style.css`](samples/exam-a/css/style.css)

| # | A megoldás sora | # | A megoldás sora |
|---|---|---|---|
| 2 | [`index.html` 3.](samples/exam-a/index.html#L3) | 16 | [`index.html` 106.](samples/exam-a/index.html#L106) |
| 3 | [`index.html` 8.](samples/exam-a/index.html#L8) | 18 | [`style.css` 3.](samples/exam-a/css/style.css#L3) |
| 4 | [`index.html` 14.](samples/exam-a/index.html#L14) | 19 | [`style.css` 10.](samples/exam-a/css/style.css#L10) |
| 5 | [`index.html` 18.](samples/exam-a/index.html#L18) | 20 | [`style.css` 19.](samples/exam-a/css/style.css#L19) |
| 6 | [`index.html` 26.](samples/exam-a/index.html#L26) | 21 | [`style.css` 32.](samples/exam-a/css/style.css#L32) |
| 7 | [`index.html` 28.](samples/exam-a/index.html#L28) | 22 | [`style.css` 43.](samples/exam-a/css/style.css#L43) |
| 8 | [`index.html` 35.](samples/exam-a/index.html#L35) | 23 | [`style.css` 48.](samples/exam-a/css/style.css#L48), [`style.css` 57.](samples/exam-a/css/style.css#L57) |
| 9 | [`index.html` 37.](samples/exam-a/index.html#L37) | 24 | [`style.css` 65.](samples/exam-a/css/style.css#L65) |
| 10 | [`index.html` 37.](samples/exam-a/index.html#L37) | 25 | [`style.css` 72.](samples/exam-a/css/style.css#L72) |
| 11 | [`index.html` 43.](samples/exam-a/index.html#L43) | 26 | [`style.css` 82.](samples/exam-a/css/style.css#L82) |
| 12 | [`index.html` 66.](samples/exam-a/index.html#L66) | 27 | [`style.css` 92.](samples/exam-a/css/style.css#L92) |
| 13 | [`index.html` 86.](samples/exam-a/index.html#L86) | 28 | [`style.css` 114.](samples/exam-a/css/style.css#L114) |
| 14 | [`index.html` 91.](samples/exam-a/index.html#L91) | 29 | [`style.css` 133.](samples/exam-a/css/style.css#L133) |
| 15 | [`index.html` 99.](samples/exam-a/index.html#L99) |  |  |

A 17. elvárásra (hibátlan HTML) nem mutat sor: azt az ellenőrző dönti el.

### „B” feladatsor

[`samples/exam-b/index.html`](samples/exam-b/index.html), [`samples/exam-b/css/style.css`](samples/exam-b/css/style.css)

| # | A megoldás sora | # | A megoldás sora |
|---|---|---|---|
| 2 | [`index.html` 3.](samples/exam-b/index.html#L3) | 16 | [`index.html` 94.](samples/exam-b/index.html#L94) |
| 3 | [`index.html` 8.](samples/exam-b/index.html#L8) | 17 | [`index.html` 111.](samples/exam-b/index.html#L111) |
| 4 | [`index.html` 12.](samples/exam-b/index.html#L12) | 18 | [`index.html` 82.](samples/exam-b/index.html#L82) |
| 5 | [`index.html` 18.](samples/exam-b/index.html#L18) | 19 | [`index.html` 122.](samples/exam-b/index.html#L122) |
| 6 | [`index.html` 20.](samples/exam-b/index.html#L20) | 21 | [`style.css` 3.](samples/exam-b/css/style.css#L3) |
| 7 | [`index.html` 26.](samples/exam-b/index.html#L26) | 22 | [`style.css` 12.](samples/exam-b/css/style.css#L12) |
| 8 | [`index.html` 32.](samples/exam-b/index.html#L32) | 23 | [`style.css` 21.](samples/exam-b/css/style.css#L21) |
| 9 | [`index.html` 32.](samples/exam-b/index.html#L32) | 24 | [`style.css` 21.](samples/exam-b/css/style.css#L21) |
| 10 | [`index.html` 39.](samples/exam-b/index.html#L39) | 25 | [`style.css` 30.](samples/exam-b/css/style.css#L30) |
| 11 | [`index.html` 41.](samples/exam-b/index.html#L41) | 26 | [`style.css` 40.](samples/exam-b/css/style.css#L40) |
| 12 | [`index.html` 41.](samples/exam-b/index.html#L41) | 27 | [`style.css` 47.](samples/exam-b/css/style.css#L47) |
| 13 | [`index.html` 46.](samples/exam-b/index.html#L46) | 28 | [`style.css` 52.](samples/exam-b/css/style.css#L52) |
| 14 | [`index.html` 49.](samples/exam-b/index.html#L49) | 29 | [`style.css` 57.](samples/exam-b/css/style.css#L57) |
| 15 | [`index.html` 84.](samples/exam-b/index.html#L84) |  |  |

1. elvárás: a fájlok neve és helye; 20.: az ellenőrző dönti el. 22.: a `nav a` kevés volna: a Bootstrap `.nav-link` osztálya erősebb nála, a link kék maradna. 15.: a táblázat címe a táblázat alatt jelenik meg, a Bootstrap így állítja be.

### „C” feladatsor

[`samples/exam-c/index.html`](samples/exam-c/index.html), [`samples/exam-c/css/style.css`](samples/exam-c/css/style.css)

| # | A megoldás sora | # | A megoldás sora |
|---|---|---|---|
| 2 | [`index.html` 3.](samples/exam-c/index.html#L3) | 16 | [`style.css` 17.](samples/exam-c/css/style.css#L17), [`style.css` 121.](samples/exam-c/css/style.css#L121) |
| 3 | [`index.html` 13.](samples/exam-c/index.html#L13) | 17 | [`style.css` 30.](samples/exam-c/css/style.css#L30) |
| 4 | [`index.html` 23.](samples/exam-c/index.html#L23) | 18 | [`style.css` 38.](samples/exam-c/css/style.css#L38) |
| 5 | [`index.html` 29.](samples/exam-c/index.html#L29) | 19 | [`style.css` 43.](samples/exam-c/css/style.css#L43) |
| 6 | [`index.html` 31.](samples/exam-c/index.html#L31) | 20 | [`style.css` 58.](samples/exam-c/css/style.css#L58) |
| 7 | [`index.html` 34.](samples/exam-c/index.html#L34) | 21 | [`style.css` 83.](samples/exam-c/css/style.css#L83), [`style.css` 160.](samples/exam-c/css/style.css#L160) |
| 8 | [`index.html` 36.](samples/exam-c/index.html#L36) | 22 | [`style.css` 78.](samples/exam-c/css/style.css#L78) |
| 9 | [`index.html` 49.](samples/exam-c/index.html#L49) | 23 | [`style.css` 100.](samples/exam-c/css/style.css#L100) |
| 10 | [`index.html` 73.](samples/exam-c/index.html#L73) | 24 | [`style.css` 107.](samples/exam-c/css/style.css#L107) |
| 11 | [`index.html` 82.](samples/exam-c/index.html#L82) | 25 | [`style.css` 133.](samples/exam-c/css/style.css#L133) |
| 12 | [`index.html` 92.](samples/exam-c/index.html#L92) | 26 | [`style.css` 133.](samples/exam-c/css/style.css#L133), [`style.css` 147.](samples/exam-c/css/style.css#L147) |
| 14 | [`style.css` 3.](samples/exam-c/css/style.css#L3) | 27 | [`style.css` 58.](samples/exam-c/css/style.css#L58) |
| 15 | [`style.css` 10.](samples/exam-c/css/style.css#L10) | 28 | [`style.css` 133.](samples/exam-c/css/style.css#L133), [`style.css` 165.](samples/exam-c/css/style.css#L165) |

1. elvárás: a fájlok neve és helye; 13.: az ellenőrző dönti el. 21.: az 55%-os táblázat elfér a 40%-os kép mellett, a teljes szélességű alá kerülne. 22.: az `inside` azért kell, hogy a körök ne csússzanak a lebegő kép alá.
