# 19. Felkészülés az alapvizsgára

| | |
|---|---|
| **Témakör** | a weboldalas vizsgarész: menet, időbeosztás, ellenőrzőlista, három teljes feladatsor |
| **Előfeltétel** | 1–17. fejezet |
| **Törzsfeladatok** | 19.1–19.7. |
| **Becsült idő** | 3 × 90 perc |

Ebben a fejezetben nincs új elem. Egy feladatsort együtt oldunk meg, kettőt egyedül.

## 19.1. Mit kérnek?

Az ágazati alapvizsga gyakorlati részében három terület van: weboldal kódolása, programozás és hálózatok. A weboldal **40 pontot** ér. Az egész gyakorlati vizsga 180 perc, ebből a weboldalra a követelmény 60 percet ajánl.

| Mit kapsz? | Mit kérnek? |
|---|---|
| drótvázat: hova mi kerül | egyszerű, reszponzív weblapot |
| a szövegeket külön fájlban | szemantikus elemekkel felépített HTML-t |
| a képeket | csatolt CSS-fájlt, a megadott formázással |
| részletes listát az elvárásokról | hibátlan validálást |

A listán legalább 25 tétel van, mindegyik legfeljebb 2 pont. Ez jó hír: **ha valami nem megy, menj tovább**. Egy elakadás egy-két pontba kerül, a beleveszett húsz perc tízbe.

A követelmények pontos szövegét a szakma **képzési és kimeneti követelménye** (KKK) tartalmazza, az aktuálisat a [szakképzés hivatalos oldalán](https://szakkepzes.ikk.hu/) találod. Az A függelék megmutatja, melyik követelmény melyik fejezetben van.

## 19.2. Időbeosztás

| Perc | Mit csinálj? |
|---|---|
| 0–&#8288;5 | Olvasd végig a teljes feladatot. A drótvázra írd rá, melyik doboz melyik elem. |
| 5–&#8288;10 | Mappa, fájlok a kért néven, váz, `lang`, `<title>`, stíluslap bekötve. Írj egy feltűnő háttérszínt a `body`-ra: ha megjelenik, jó a kapcsolat. |
| 10–&#8288;30 | A teljes HTML, felülről lefelé, CSS nélkül. |
| 30–&#8288;33 | **Első validálás.** Most a legolcsóbb javítani. |
| 33–&#8288;50 | CSS a lista sorrendjében. |
| 50–&#8288;55 | Reszponzív rész, kipróbálva keskenyen és szélesen. |
| 55–&#8288;60 | Második validálás, és a lista végigpipálása. |

## 19.3. Ellenőrzőlista

- ☐ A fájlok neve és helye pontosan az, amit kértek.
- ☐ `<!DOCTYPE html>`, `lang="hu"`, `charset`, `viewport`, `<title>`.
- ☐ Nincs `C:\`, nincs `file:///` egyetlen útvonalban sem.
- ☐ Minden képnek van `alt`-ja.
- ☐ A kért `id` és `class` nevek betűre egyeznek, egy `id` csak egyszer szerepel.
- ☐ Egy `h1`, utána sorban a szintek.
- ☐ Ami új lapon nyílik, ott `target="_blank"`.
- ☐ A táblázat minden sorában jó a cellaszám, van `caption` és `th`.
- ☐ A CSS külön fájlban van, soron belüli stílus nincs.
- ☐ Keskeny ablakban nincs vízszintes görgetősáv.
- ☐ A validátor nem jelez hibát.
- ☐ Elmentettél mindent.

## 19.4. „A” feladatsor: Szikla és Kréta (vezetett megoldás)

A forrásfájlok a letölthető **WebBasicsFiles2027** [`exam-a`](files/exam-a) mappájában vannak: [`texts.txt`](files/exam-a/texts.txt) és az [`images`](files/exam-a/images) mappa.

![Az A feladatsor drótváza: bal oldalt a 768 képpontnál szélesebb, jobb oldalt a telefonos elrendezés](img/wireframe-a.svg)

> Készítsen weboldalt egy mászóteremnek a drótváz és az alábbi leírás alapján! A szövegeket a `texts.txt` fájlból másolja!

| # | Elvárás | Pont |
|---|---|---|
| 1 | A főmappában `index.html`, a `css` mappában `style.css` van, a képek az `images` mappában. | 1 |
| 2 | Az oldal nyelve magyar, kódolása UTF-8, a viewport be van állítva. | 2 |
| 3 | A böngésző címsorában „Szikla és Kréta mászóterem” olvasható, a stíluslap csatolva van. | 1 |
| 4 | A fejlécben (`header`) `logo` osztályú bekezdésben a terem neve, alatta navigációs elemben felsorolás, három hivatkozással. | 2 |
| 5 | A „Falak” és az „Árak” az oldal megfelelő szakaszára ugrik, a „Mi az a falmászás?” a Wikipédia *Falmászás* szócikkét nyitja meg új lapon. | 2 |
| 6 | A tartalom `main` elemben van, benne két szakasz: `walls` és `prices` azonosítóval. | 1 |
| 7 | A `main` elején `banner` azonosítójú `div`, benne egyes szintű címsor és bekezdés. | 1 |
| 8 | A szakaszok címe kettes, a kártyáké és a „Mit hozz magaddal?” hármas szintű címsor. | 1 |
| 9 | A három fal `cards` osztályú `div`-ben, `figure` elemekben szerepel: kép, `figcaption`, abban cím és leírás. | 2 |
| 10 | Minden képnek van értelmes helyettesítő szövege. | 1 |
| 11 | A „Kötél nem kell hozzá.” hangsúlyos (`em`), a „Csak biztosítóval használható.” fontos (`strong`). | 1 |
| 12 | A táblázatnak van címe és fejlécsora, az adatok helyesek. | 2 |
| 13 | A cipőbérlés ára két oszlopot átfogó, összevont cellában van. | 1 |
| 14 | A „Mit hozz magaddal?” alatt háromelemű felsorolás. | 1 |
| 15 | A figyelmeztetés `warning` osztályú `div`-ben, a „Beakadhat.” szó `important` osztályú `span`-ban. | 1 |
| 16 | A láblécben (`footer`) a szerzői jogi jel és a megadott szöveg. | 1 |
| 17 | A HTML-kód az ellenőrző szerint hibátlan. | 2 |
| 18 | Univerzális szelektorral minden külső és belső margó 0, a méretezés `border-box`. | 1 |
| 19 | Az oldal betűszíne #22333b, háttere #f5efe6, betűtípusa Verdana, tartalékkal, 16 képpontos, a sormagasság 1,5. | 2 |
| 20 | A fejléc háttere #22333b, a `logo` osztály színe #ffca3a, 24 képpontos, félkövér. | 1 |
| 21 | A menüben nincs felsorolásjel, a linkek fehérek, aláhúzás nélkül, nagybetűvel. | 2 |
| 22 | A menü linkjei #ffca3a színűek, ha fölöttük van az egér. | 1 |
| 23 | A `banner` háttérképe a `climbing-hero.jpg`, teljesen kitölti a dobozt, középre igazítva; a szövege középen áll, fehér, 80%-ban fedő sötét háttéren. | 2 |
| 24 | A szakaszok szélessége 90%, de legfeljebb 1000 képpont, vízszintesen középen. | 1 |
| 25 | A kártyák háttere fehér, szegélyük 1 képpontos #c6ac8f, 10 képpontra lekerekítve, árnyékkal. | 2 |
| 26 | A kártyák képei kitöltik a kártya szélességét. | 1 |
| 27 | A táblázat teljes szélességű, szomszédos szegélyei összevonva, a fejléccellák háttere #ffca3a. | 1 |
| 28 | A figyelmeztetés háttere áttetsző piros, bal oldalán 5 képpontos #ff595e szegély. | 1 |
| 29 | 768 képponttól a három kártya egymás mellett, egyforma szélesen, alatta egymás alatt áll. | 2 |
| | **Összesen** | **40** |

### Hogyan fogj hozzá?

**1. A drótváz lefordítása.** Írd rá a dobozokra: „név” → `p.logo`, „menü” → `nav`, „fejléckép” → `div#banner`, három oszlop → `div.cards`, benne `figure`. A táblázat és a lista egy szakaszban van.

**2. A HTML.** Haladj a lista 2–16. sorain. A fejléc:

```html
<header>
  <p class="logo">Szikla és Kréta</p>
  <nav>
    <ul>
      <li><a href="#walls">Falak</a></li>
      <li><a href="#prices">Árak</a></li>
      <li><a href="https://hu.wikipedia.org/wiki/Falmászás" target="_blank">Mi az a falmászás?</a></li>
    </ul>
  </nav>
</header>
```

A kártyák közül az elsőt írd meg, ellenőrizd, és csak utána másold le kétszer. Ha a másolás után veszel észre hibát, három helyen kell javítanod.

```html
<figure>
  <img src="images/bouldering.jpg" alt="Mászó egy alacsony falon, alatta kék szőnyeg">
  <figcaption>
    <h3>Boulder</h3>
    <p>Négy és fél méter magas fal, vastag szőnyeggel. <em>Kötél nem kell hozzá.</em></p>
  </figcaption>
</figure>
```

A táblázatnál a 13. sor a kényes: a `colspan="2"` mellett eggyel kevesebb cella kell.

```html
<td>Cipőbérlés</td>
<td colspan="2">900 Ft</td>
```

**3. Validálás.** Most, mielőtt egyetlen sor CSS-t írnál.

**4. A CSS.** Szó szerint fordítsd le a mondatokat. A 23. sor a leghosszabb, bontsd részekre:

| A mondat része | A CSS |
|---|---|
| háttérképe a `climbing-hero.jpg` | `background-image: url("../images/climbing-hero.jpg")` |
| teljesen kitölti | `background-size: cover` |
| középre igazítva | `background-position: center` |
| a szövege középen áll | `text-align: center` |
| fehér, 80%-ban fedő sötét háttéren | `color: white`, `background-color: rgba(34, 51, 59, 0.8)` |

Az első három sor a `#banner` szabályába kerül. A szín és az áttetsző háttér viszont a benne lévő **szövegre**: ha a `#banner`-re tennéd, a háttérkép eltakarná.

```css
#banner h1,
#banner p {
  color: white;
  background-color: rgba(34, 51, 59, 0.8);
  padding: 10px;
}
```

A képhez `../` kell, mert a stíluslap a `css` mappában van.

**5. A reszponzív rész.** Az alap a telefon: a kártyák maguktól egymás alatt vannak, ehhez nem kell semmit írni. A többi:

```css
@media (min-width: 768px) {
  header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  nav ul {
    display: flex;
    gap: 20px;
  }

  .cards {
    display: flex;
    gap: 20px;
  }

  .cards figure {
    flex: 1;
  }
}
```

A teljes, megjegyzésekkel ellátott megoldás: [`samples/exam-a/index.html`](samples/exam-a/index.html) és [`samples/exam-a/css/style.css`](samples/exam-a/css/style.css). A megjegyzések az elvárások számával kezdődnek, a C függelék táblázata pedig megadja, melyik sorban keresd őket.

![A kész oldal 1100 képpont szélesen](img/exam-a.png)

A kép néhány helyen többet mutat a kértnél: a lábléc sötét, a dobozoknak belső margójuk van, a „Beakadhat.” félkövér. Ezekért nem jár pont, és a hiányuk miatt sem vész el.

## 19.5. „B” feladatsor: Szárnysuhanás Lepkeház (Bootstrap)

Mappa: [`exam-b`](files/exam-b), benne [`texts.txt`](files/exam-b/texts.txt) és az [`images`](files/exam-b/images) mappa. Időkeret: 60 perc.

![A B feladatsor drótváza: menü, fejléckép, bevezető, három kártya, táblázat és lista, lábléc](img/wireframe-b.svg)

> Készítsen weboldalt egy lepkeháznak Bootstrap használatával, a drótváz és az alábbi leírás alapján! A szövegeket a `texts.txt` fájlból másolja!

| # | Elvárás | Pont |
|---|---|---|
| 1 | A főmappában `index.html`, a `css` mappában `style.css` van. | 1 |
| 2 | Az oldal nyelve magyar, kódolása UTF-8, a viewport be van állítva. | 2 |
| 3 | A böngésző címsorában „Szárnysuhanás Lepkeház” olvasható, a Bootstrap be van kötve. | 1 |
| 4 | A saját stíluslap a Bootstrap után van csatolva. | 1 |
| 5 | A fejlécben navigációs elem, benne felsorolás `nav` és `justify-content-center` osztállyal, a hivatkozásokon `nav-link` osztály. | 2 |
| 6 | Az első két menüpont a `species`, illetve a `visit` azonosítójú szakaszra ugrik, a „Lepkelexikon” a Wikipédia *Lepkék* szócikkét nyitja meg új lapon. | 1 |
| 7 | A menü alatt `banner` azonosítójú `div`, benne egyes szintű címsor. | 1 |
| 8 | A `main` elem `container` osztályú, a bevezető bekezdés `lead` osztályú és középre zárt. | 1 |
| 9 | A „négyszáz élő lepke” kiemelten fontos. | 1 |
| 10 | A `species` szakasz kártyái telefonon egymás alatt, 768 képponttól kettesével, 992-től hármasával állnak. | 2 |
| 11 | A kártyák `card`, `card-body`, `card-title` és `card-text` osztállyal készültek, hármas szintű címsorral. | 2 |
| 12 | A kártyák képe `card-img-top` osztályú, helyettesítő szöveggel. | 2 |
| 13 | A latin nevek hangsúlyosak, halványabb színnel (`text-body-secondary`). | 1 |
| 14 | A „Bővebben” zöld gomb (`btn-success`), új lapon nyílik. | 1 |
| 15 | A nyitvatartás csíkos táblázat, `Nyitvatartás` címmel, fejlécsorral. | 2 |
| 16 | Hétfőn a „zárva” két oszlopot átfogó cellában van. | 1 |
| 17 | A házirend számozott lista. | 1 |
| 18 | A táblázat és a házirend 992 képponttól egymás mellett, fele-fele arányban. | 2 |
| 19 | A lábléc sötét hátterű, fehér betűs, középre zárt, Bootstrap-osztályokkal; a cím `address` osztályú `span`-ban. | 1 |
| 20 | A HTML-kód az ellenőrző szerint hibátlan. | 2 |
| 21 | Az oldal háttere #f1f8f4, a menüé #1b4332. | 1 |
| 22 | A menü linkjei fehérek, az egér alatt #ffb703 színűek. | 1 |
| 23 | A `banner` háttérképe a `butterfly-hero.jpg`, kitölti a dobozt, nem ismétlődik. | 2 |
| 24 | A `banner` legalább az ablak magasságának 40%-a, a címsor mindkét irányban középen áll benne. | 2 |
| 25 | A főcím fehér, nagybetűs, 3 képponttal ritkított, 70%-ban fedő sötétzöld háttéren. | 2 |
| 26 | A kettes szintű címsorok színe #2d6a4f, alul 3 képpontos #ffb703 szegély. | 1 |
| 27 | A kártyák szegélye 2 képpontos, #52b788 színű. | 1 |
| 28 | Az `address` osztályú szöveg nem törhet két sorba. | 1 |
| 29 | A főcím mérete 1.5rem, 992 képponttól 4rem. | 1 |
| | **Összesen** | **40** |

![A kész oldal 1100 képpont szélesen](img/exam-b.png)

## 19.6. „C” feladatsor: Kartonhajó-futam (saját CSS)

Mappa: [`exam-c`](files/exam-c), benne [`texts.txt`](files/exam-c/texts.txt) és az [`images`](files/exam-c/images) mappa. Időkeret: 60 perc. Ez a legnehezebb: lebegtetés, pozicionálás és rács is van benne.

![A C feladatsor drótváza: két szakasz lebegtetett képpel, három díj egymás mellett](img/wireframe-c.svg)

> Készítsen weboldalt egy kartonhajó-versenynek a drótváz és az alábbi leírás alapján! Keretrendszert ne használjon! A szövegeket a `texts.txt` fájlból másolja!

| # | Elvárás | Pont |
|---|---|---|
| 1 | A főmappában `index.html`, a `css` mappában `style.css` van, a stíluslap csatolva. | 1 |
| 2 | Az oldal nyelve magyar, kódolása UTF-8, a viewport be van állítva, a cím „Kartonhajó-futam”. | 2 |
| 3 | A fejlécben `logo` azonosítójú bekezdés és navigációs elem, három hivatkozással az oldal szakaszaira. | 2 |
| 4 | A `main` elején `hero` azonosítójú `div`, benne egyes szintű címsor és bekezdés. | 1 |
| 5 | Három szakasz van: `build`, `race`, `awards` azonosítóval, kettes szintű címsorral. | 2 |
| 6 | Az Építés szakasz képe `left`, a Futamé `right` osztályú; mindkettőnek van helyettesítő szövege. | 1 |
| 7 | A „két óra alatt” fontos, a „Fa, fém és műanyag flakon nem.” hangsúlyos. | 1 |
| 8 | Az anyagok háromelemű felsorolásban. | 1 |
| 9 | A nap menete táblázatban, címmel, fejlécsorral. | 2 |
| 10 | Az első két díj `award` osztályú `div`, hármas szintű címsorral. | 1 |
| 11 | A harmadik díj `award` és `special` osztályú `figure`, képpel és aláírással, benne `label` osztályú `span`. | 2 |
| 12 | A láblécben e-mail-hivatkozás, valamint új lapon nyíló hivatkozás. | 2 |
| 13 | A HTML-kód az ellenőrző szerint hibátlan. | 2 |
| 14 | Univerzális szelektorral a margók nullázva, a méretezés `border-box`. | 1 |
| 15 | Az oldal betűszíne #023047, háttere #eaf6fb, betűtípusa Tahoma, tartalékkal, 1,6-os sormagassággal. | 1 |
| 16 | A fejléc és a lábléc háttere #023047, a lábléc szövege fehér, a linkjei és a logó #ffd166 színűek; a logó félkövér. | 1 |
| 17 | A menü linkjei fehérek, aláhúzás nélkül, `inline-block` megjelenéssel, belső margóval. | 1 |
| 18 | Az egér alatt a menüpont háttere #219ebc. | 1 |
| 19 | A `hero` háttérképe a `boat-hero.jpg`, kitölti a dobozt; a doboz legalább az ablak magasságának fele. | 2 |
| 20 | A szakaszok fehérek, lekerekítettek; a szélességük a szülőnél 2rem-mel kisebb (`calc`), legfeljebb 1100 képpont, középen. | 2 |
| 21 | A táblázat teljes szélességű, 768 képponttól 55%-os; a celláinak csak alul van szegélye, a szomszédos szegélyek összevonva. | 1 |
| 22 | A felsorolás jele kör (`circle`). | 1 |
| 23 | A díjak szegélye 2 képpontos, szaggatott, #c89b6a. | 1 |
| 24 | A `label` a `special` doboz jobb felső részén, a képre ráhelyezve jelenik meg, abszolút pozícióval. | 2 |
| 25 | 768 képponttól a logó balra, a menü jobbra kerül. | 1 |
| 26 | 768 képponttól a `left` kép balra, a `right` kép jobbra lebeg, 40% szélesen, a szöveg felé margóval. | 2 |
| 27 | A szakasz a lebegő képet is körbezárja, a következő szakasz nem csúszik mellé. | 1 |
| 28 | 768 képponttól a három díj egymás mellett van, fölöttük, teljes szélességben a címsor. | 2 |
| | **Összesen** | **40** |

![A kész oldal 1100 képpont szélesen](img/exam-c.png)

Itt is van ráadás, amely nem ér pontot: a piros címsorok és címke, a középre zárt szövegek.

## 19.7. Értékeld magad

1. Állíts be hatvan percet, és ne nézz a jegyzetbe. A dokumentáció (MDN, W3Schools, Bootstrap) megengedett.
2. A lista alapján pontozz. A kétpontos tételnél, ha csak a fele van meg, 1 pont jár. Csak azt fogadd el, ami **a kódban** is úgy van, ahogy kérték.
3. Ami kimaradt, ahhoz írd oda a fejezet számát, és aznap nézd át.
4. Hasonlítsd össze a munkádat a megoldással (C függelék). Más úton is lehet jó.
5. Egy hét múlva csináld meg ugyanazt újra. A második alkalom többet ér, mint az első.

A követelmény szerint a teljes gyakorlati vizsgán (a három részen együtt 120 pontból) legalább 40% kell. A gyakorlásnál ennél magasabbra célozz: otthon, nyugodtan elért 30 pontból lesz a vizsgán biztos 24.
