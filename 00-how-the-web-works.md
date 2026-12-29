# 0. Mi történik, amikor megnyitsz egy weboldalt?

| | |
|---|---|
| **Témakör** | böngésző, szerver, webcím; a három nyelv: HTML, CSS, JavaScript; eszközök |
| **Előfeltétel** | nincs; elég, ha tudsz fájlt menteni és mappát létrehozni |
| **Törzsfeladatok** | 0.1–0.6. |
| **Becsült idő** | 60–90 perc |

Naponta több száz weboldalt nyitsz meg. Ebben a fejezetben megnézed, mi történik közben, aztán előkészíted a gépedet, hogy a következő fejezetben már a saját oldaladat írhasd.

## 0.1. Kérés és válasz

![A böngésző kérést küld a szervernek, a szerver fájlokat küld vissza](img/request.svg)

Amikor beírsz egy címet, és **Enter**t nyomsz, ez történik:

1. A **böngésző** (browser), például a Chrome, az Edge vagy a Firefox, megkeresi, melyik gép tartozik a címhez.
2. **Kérést** (request) küld ennek a gépnek: „add ide a kezdőlapot”.
3. A gépen egy program, a **webszerver** (web server) visszaküldi a **választ** (response): egy szöveges fájlt, amelyben az oldal tartalma van.
4. A böngésző elolvassa a fájlt. Ha abban képekre és más fájlokra talál utalást, azokat is elkéri, egyenként.
5. Végül kirajzolja az oldalt.

A böngésző tehát nem egy kész képet kap, hanem **utasításokat**, amelyek alapján az oldalt összerakja. Ebben a jegyzetben ezeket az utasításokat tanulod meg írni.

A saját gépeden szerver sem kell hozzá: a böngésző a merevlemezről is meg tud nyitni egy fájlt. Ebben a jegyzetben mindent így is ki tudsz próbálni.

> **Háttér: az első weboldal**
>
> A webet Tim Berners-Lee brit informatikus találta ki 1989-ben a svájci CERN kutatóközpontban. A gondja hétköznapi volt: a fizikusok gépei és programjai annyifélék voltak, hogy nehéz volt megtalálni egymás leírásait. Olyan rendszert javasolt, amelyben a dokumentumok hivatkoznak egymásra, és bármelyik gépről olvashatók.
>
> Az első webhely magáról a projektről szólt: elmagyarázta, mi az a World Wide Web, és hogyan készíthet bárki saját oldalt. Berners-Lee NeXT számítógépén futott. 1993. április 30-án a CERN közkinccsé tette a web szoftverét, ezért használhatja ma bárki engedély és díj nélkül. (Forrás: [CERN](https://home.cern/science/computing/birth-web/short-history-web).)

## 0.2. A webcím részei

A webcím neve **URL** (Uniform Resource Locator). Olvasd el egyszer lassan:

```text
https://www.pixelpince.example/gepek/index.html?szin=kek#kepek
```

| Rész | Neve | Mit jelent? |
|---|---|---|
| `https` | protokoll (protocol) | milyen szabályok szerint beszélget a böngésző és a szerver; a `https` titkosított, a `http` nem |
| `www.pixelpince.example` | tartománynév (domain name) | melyik gépet keressük |
| `/gepek/index.html` | útvonal (path) | melyik mappában melyik fájlt kérjük |
| `?szin=kek` | lekérdezés (query string) | további adatok a szervernek, `név=érték` párokban |
| `#kepek` | horgony (fragment) | az oldalon belül hova ugorjon a böngésző |

Az első három szinte minden címben ott van, az utolsó kettő csak néha. Ha a cím végén nincs fájlnév, a szerver általában az `index.html` nevű fájlt küldi. Ezért lesz a te kezdőlapod neve is `index.html`.

> **Jó tudni: az `.example` végződés**
>
> Az `.example` végű címek szándékosan nem léteznek: példákhoz tartják fenn őket. A Pixelpince, a jegyzet játékterme is kitalált hely.

## 0.3. Három nyelv, három feladat

Egy weboldalt háromféle fájlból raksz össze. Mindegyiknek megvan a maga dolga:

| Nyelv | Mire való? | Ha egy ház lenne |
|---|---|---|
| **HTML** (HyperText Markup Language) | mi van az oldalon, és mi micsoda: címsor, bekezdés, kép, táblázat | falak, ajtók, ablakok |
| **CSS** (Cascading Style Sheets) | hogyan néz ki: színek, betűk, elrendezés | festés, burkolat, bútorok helye |
| **JavaScript** | hogyan viselkedik: mi történjen egy kattintáskor | kapcsolók, csengő, redőny |

A HTML és a CSS leíró nyelv: azt írod le, minek hogyan kell lennie, lépések nélkül. A JavaScript programozási nyelv: ott már utasításokat adsz egymás után.

A jegyzet is ebben a sorrendben halad: az 1–6. fejezet a HTML-ről, a 7–14. a CSS-ről, a 15–17. a Bootstrapről szól, a 18. pedig bemutatja a JavaScriptet. A nyelvet részletesen a folytatás, a [JavaScript-jegyzet](https://github.com/JuhaszZoltan/JavaScriptBasics2027) tanítja.

## 0.4. Első próba a böngészőben

**Cél:** még semmit nem telepítesz, de már kipróbálod mind a három nyelvet.

**Működés:**

1. Nyisd meg a [codepen.io/pen](https://codepen.io/pen/) oldalt. Három szövegmezőt látsz: *HTML*, *CSS*, *JS*, alattuk vagy mellettük az eredmény.
2. A *HTML* mezőbe írd be:

   ```html
   <h1>Szia!</h1>
   <p>Ez az első oldalam.</p>
   ```

3. A *CSS* mezőbe írd be:

   ```css
   h1 {
     color: tomato;
   }
   ```

4. A *JS* mezőbe írd be:

   ```js
   alert("Működik!");
   ```

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Beírod a HTML-t. | Megjelenik egy nagy és egy kisebb sor. |
| Beírod a CSS-t. | A nagy sor piros lesz. |
| Beírod a JavaScriptet. | Felugrik egy ablak a „Működik!” szöveggel. |
| Átírod a `tomato` szót arra, hogy `seagreen`. | A nagy sor zöld lesz. |

> **Jó tudni: online szerkesztők**
>
> A CodePen és a hasonló oldalak ([JSBin](https://jsbin.com/), [JSFiddle](https://jsfiddle.net/)) gyors kipróbálásra valók: egy ötlethez nem kell fájlt létrehoznod. Van viszont hátrányuk: csak a `<body>` tartalmát írod meg, a többit elrejtik előled. Valódi oldalhoz, és a vizsgán is, saját fájlokra lesz szükséged.

## 0.5. A Visual Studio Code telepítése

**Cél:** legyen egy szerkesztőd, amely érti a HTML-t, és segít az írásában.

A HTML-fájl sima szöveg, akár a Jegyzettömbben is megírhatnád. A **Visual Studio Code** (röviden VS Code) viszont kiszínezi a kódot, befejezi, amit elkezdtél, és szól, ha valamit elrontottál. Ingyenes, és ezt használja a szakma nagy része is.

**Működés:**

1. Nyisd meg a [code.visualstudio.com](https://code.visualstudio.com/) oldalt, töltsd le a telepítőt, és indítsd el. Minden kérdésnél jó az alapválasz.
2. Az első indításkor a program bejelentkezést ajánlhat. Nem kell hozzá fiók: válaszd a **Continue without Signing In** lehetőséget.
3. A Windows alapból elrejti a fájlnevek végét, a **kiterjesztést** (extension). Webfejlesztéshez látnod kell: a Fájlkezelőben kapcsold be a *Megtekintés → Megjelenítés → Fájlnévkiterjesztések* pontot.

   ![A Fájlkezelő Megtekintés menüje, bekeretezve a Fájlnévkiterjesztések](img/explorer-extensions.png)

4. A *Dokumentumok* mappában hozz létre egy `web` nevű mappát, azon belül pedig egy `test` nevűt.
5. A VS Code-ban válaszd a *File → Open Folder…* menüpontot, és nyisd meg a `test` mappát. **Mindig a mappát nyisd meg, ne egyetlen fájlt.**
6. A program megkérdezi, megbízol-e a mappa szerzőjében. A saját mappádnál nyugodtan válaszd az igent (*Yes, I trust the authors*, vagy a képen látható **Trust** gomb).

   ![A Workspace Trust lap, bekeretezve a Trust gomb](img/vscode-trust.png)

> **Új elem: fájl- és mappanevek**
>
> A webes fájlok nevében **ne legyen ékezet, szóköz és nagybetű**: `price-list.html`, nem `Árlista új.html`. A szavakat kötőjel választja el. A te Windowsodon a másik is működne, de a webszerverek többsége megkülönbözteti a kis- és nagybetűt, és a szóköz meg az ékezet a címben hosszú kódokká alakul.

### Bővítmények

A VS Code-ot bővítményekkel (extension) teheted okosabbá. Bal oldalt a négy kis négyzetet ábrázoló ikonra kattintva nyílik meg a keresőjük (**Ctrl+Shift+X**). A jegyzethez ez a három hasznos:

| Bővítmény | Kiadó | Mit tud? |
|---|---|---|
| **Live Server** | Ritwick Dey | megnyitja az oldalt a böngészőben, és mentéskor magától frissíti |
| **Prettier - Code formatter** | Prettier | rendbe teszi a behúzásokat |
| **HTML CSS Support** | ecmel | a HTML írásakor felajánlja a CSS-ben megadott osztályneveket |

Az **Emmet** rövidítéseit nem kell telepíteni, a VS Code része. Mindjárt használod is.

> **Jó tudni: az automatikus mentés**
>
> A *File → Auto Save* pont bekapcsolásával a VS Code magától ment. Amíg nincs bekapcsolva, a **Ctrl+S** a te dolgod: a kezdők leggyakoribb hibája, hogy a böngészőben a régi változatot nézik, mert a fájlt nem mentették el. A nem mentett fájl neve mellett pötty látszik.

## 0.6. Az első saját fájl

**Cél:** egy HTML-fájl a saját gépeden, megnyitva a böngészőben.

**Működés:**

1. A VS Code-ban, a bal oldali fájllistában kattints a **New File…** ikonra, és add meg a nevet: `index.html`.
2. Az üres fájlba írj egyetlen felkiáltójelet: `!`, majd nyomd meg a **Tab** billentyűt. Az Emmet beír helyetted egy teljes HTML-vázat.
3. A vázban írd át a `lang="en"` részt arra, hogy `lang="hu"`, a `Document` szót arra, hogy `Próba`, és a `<body>` alá írj egy bekezdést. Ezt kapod (az Emmet `initial-scale=1.0`-t ír, a kettő ugyanaz):

```html
<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Próba</title>
</head>
<body>
  <p>Működik!</p>
</body>
</html>
```

4. Mentsd el (**Ctrl+S**).
5. Kattints a fájlra jobb gombbal, és válaszd az *Open with Live Server* pontot. Ha nem telepítetted a bővítményt, a Fájlkezelőben kattints duplán a fájlra: úgy is megnyílik.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az oldalt. | A „Működik!” szöveg látszik, a böngészőfülön a „Próba” felirat. |
| Megnézed a címsort. | Live Serverrel `127.0.0.1:5500/index.html`, dupla kattintásnál `file:///C:/…/index.html`. |
| Átírod a szöveget, és mentesz. | Live Serverrel azonnal az új szöveg látszik; nélküle előbb **F5**-tel frissítened kell. |

Hogy mit jelentenek a váz sorai, azt a következő fejezetből tudod meg.

> **Új elem: `127.0.0.1` és `localhost`**
>
> A Live Server egy kis webszerver a saját gépeden. A `127.0.0.1` cím mindig **ezt a gépet** jelenti, ugyanez a neve betűkkel: `localhost`. Az `5500` a kapu (port) száma: egy gépen több szerver is futhat, a port mondja meg, melyikhez szólsz. Ezt az oldalt rajtad kívül senki nem látja, bármilyen „webcímnek” tűnik is.

## Összefoglalás

- A böngésző kérést küld, a szerver fájlokat küld vissza, a böngésző ezekből rajzolja ki az oldalt.
- A HTML a tartalom, a CSS a kinézet, a JavaScript a viselkedés.
- Az URL részei: protokoll, tartománynév, útvonal, és néha lekérdezés, horgony.
- A VS Code-ban mindig mappát nyiss meg, mentés után nézd az eredményt.

## Gyakorló feladatok

Fejezetenként két-három önálló feladatot találsz. Nem a Pixelpincéről szólnak, és nem épülnek egymásra: bármelyiket kihagyhatod. A csillag a nehézség: ★☆☆ a fejezet anyagának egyenes alkalmazása, ★★★ fejtörő.

### 0/1. Cím szerint ★☆☆

Bontsd részeire ezt a két címet, a 0.2. táblázata szerint:

```text
https://www.menetrend.example/busz/7/index.html?nap=szombat#este
http://torta.example/receptek/
```

1. Melyik rész hiányzik a másodikból? Melyik fájlt küldi rá jellemzően a szerver?
2. Melyik cím forgalmát láthatja egy kíváncsi idegen a kávézó wifijén?
3. Írd át az elsőt úgy, hogy vasárnap reggelt mutassa.

### 0/2. Forrásnyomozás ★★☆

Nyisd meg az iskolád weboldalát (vagy bármelyiket, amelyet gyakran nézel), és nyomj **Ctrl+U**-t: a böngésző megmutatja a kapott HTML-t. Sokszor hosszú és ijesztő, de most csak keresned kell benne (**Ctrl+F**).

1. Mi áll a `<title>` és a `</title>` között? Hol látod ugyanezt a böngészőben?
2. Hány találatot ad az `<img`? És a `.css`?
3. Milyen nyelvű az oldal a `lang` szerint? Igaz ez?
4. Keress egy mondatot, amelyet az oldalon is látsz.

### 0/3. Három mező, három változtatás ★☆☆

Nyiss egy új lapot a CodePenen, és oldd meg:

1. A címsor a neved legyen, alatta két bekezdés: egy igaz állítás rólad és egy hazugság.
2. A címsor `seagreen`, a bekezdések `gray` színűek. (A bekezdés szelektora: `p`.)
3. A felugró ablak kérdezze meg: „Melyik a hazugság?”

Mutasd meg valakinek, és hagyd tippelni.
