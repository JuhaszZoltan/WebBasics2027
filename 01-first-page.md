# 1. Az első weboldal

| | |
|---|---|
| **Témakör** | elem, címke, attribútum; a HTML-fájl váza; címsorok, bekezdések, kiemelés |
| **Előfeltétel** | 0. fejezet: működő VS Code, egy megnyitott mappa |
| **Törzsfeladatok** | 1.1–1.4. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch01`](samples/ch01) |

Innentől egyetlen webhely épül fejezetről fejezetre: a **Pixelpincéé**. Ez egy kitalált játékterem egy pincében, öt régi játékgéppel. Először a szövegét írod meg.

![A kezdőlap az 1. fejezet végén: címsorok és bekezdések, formázás nélkül](img/ch01.png)

Nem szép, de jól olvasható, és minden megvan rajta, ami a tartalomhoz kell. A külseje a 7. fejezettől változik.

## 1.1. A váz

**Cél:** érted a HTML-fájl minden sorát, amelyet az Emmet beírt.

1. A `web` mappában hozz létre egy `pixelpince` nevű mappát, és nyisd meg a VS Code-ban.
2. Hozz létre benne egy `index.html` fájlt, írj bele egy `!` jelet, és nyomd meg a **Tab**ot.
3. Írd át a nyelvet `hu`-ra, a címet pedig arra, hogy `Pixelpince – retró játékterem`.

```html
<!DOCTYPE html>
<html lang="hu">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pixelpince – retró játékterem</title>
</head>
<body>
```

> **Új elem: elem, címke, attribútum**
>
> ```html
> <p lang="en">Insert coin</p>
> ```
>
> - A `<p …>` a **nyitó címke** (opening tag), a `</p>` a **záró címke** (closing tag). A zárót a perjel különbözteti meg.
> - A kettő és ami köztük van, együtt egy **elem** (element): itt egy bekezdés.
> - A `lang="en"` egy **attribútum** (attribute): az elem egyik tulajdonsága, `név="érték"` alakban, mindig a nyitó címkében. Itt azt mondja meg, hogy a szöveg angol.
>
> Van olyan elem, amelynek nincs tartalma, ezért záró címkéje sem: ilyen a `<meta>`, a `<br>` és az `<img>`. Ezek az **üres elemek** (void element). Bővebben: [Basic HTML syntax](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Basic_HTML_syntax) (MDN).

A váz sorai:

| Sor | Mire való? |
|---|---|
| `<!DOCTYPE html>` | „Ez mai HTML.” Nem elem, hanem jelzés a böngészőnek. Ha hiányzik, a böngésző régi oldalnak hiszi, és más szabályokkal rajzol. |
| `<html lang="hu">` | Minden más ezen belül van. A `lang` a szöveg nyelve: ebből tudja a képernyőolvasó, hogyan ejtse ki a szavakat. |
| `<head>` | Adatok az oldalról. Ami itt van, az **nem látszik** az oldalon. |
| `<meta charset="UTF-8">` | A karakterkódolás. Nélküle az ő és az ű betűk helyén zagyvaság jelenhet meg. |
| `<meta name="viewport" …>` | Telefonon az oldal a kijelző szélességéhez igazodik. A 14. fejezetben fontos lesz, addig hagyd ott. |
| `<title>` | A böngészőfül felirata, és ezt mutatja a kereső is. |
| `<body>` | Itt van minden, ami **látszik**. |

> **Jó tudni: behúzás**
>
> A böngészőnek mindegy, hol kezdődik egy sor, neked viszont nem: ha a belső elem két szóközzel beljebb kezdődik, azonnal látod, mi miben van. A VS Code ezt megcsinálja helyetted: **Shift+Alt+F** (*Format Document*).

## 1.2. Címsorok és bekezdések

**Cél:** az oldal teljes szövege címsorokkal tagolva.

A `<body>` és a `</body>` közé írd ezt:

```html
<h1>Pixelpince</h1>
<p>Retró játékterem a <strong>Kőhíd utca 12.</strong> alatti pincében.
  Egy zseton, egy joystick, és <em>megint</em> tizenkét éves vagy.</p>

<h2>Mi vár odalent?</h2>
<p>Öt felújított játékgép, egy hűtő tele málnaszörppel,
  és egy tábla, amelyen a heti rekordok állnak.</p>

<h3>Egy zseton, egy játék</h3>
<p>A zsetont a pultnál kapod. Ha kiesel, jön a következő.</p>
```

> **Új elem: `h1`–`h6` és `p`**
>
> - A `h1` a legfelső szintű **címsor** (heading), a `h6` a legalsó. Oldalanként egy `h1` legyen, és szintet ne ugorj át: `h2` után `h3` jön, nem `h4`.
> - A címsor szintjét a **szerepe** dönti el, nem a mérete. Ha kisebb betűt szeretnél, azt a CSS-ben adod meg.
> - A `p` egy bekezdés (paragraph).

Két dolgot figyelj meg a böngészőben:

- A forrásban a bekezdés közepén sortörés van, az oldalon mégsem. A böngésző az egymás utáni szóközöket és sortöréseket **egyetlen szóköznek** veszi.
- Az elemek között magától van egy kis távolság. Ez a böngésző saját alapstílusa.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod az oldalt. | Négyféle méretű szöveg látszik: `h1`, `h2`, `h3` és a bekezdések. |
| A forrásban tíz szóközt teszel két szó közé. | Az oldalon semmi nem változik. |
| A szavak közé ötször **Enter**t ütsz. | Az oldalon most sem változik semmi. |
| A böngésző ablakát keskenyebbre húzod. | A szöveg új sorokba törik, semmi nem lóg ki. |

## 1.3. Kiemelés, sortörés, megjegyzés

**Cél:** a fontos rész kiemelve, és egy sortörés ott, ahol tényleg kell.

Két elem már benne volt az előző részben:

```html
<p>Retró játékterem a <strong>Kőhíd utca 12.</strong> alatti pincében.
  Egy zseton, egy joystick, és <em>megint</em> tizenkét éves vagy.</p>
```

> **Új elem: `strong`, `em`, `br`**
>
> - A `strong` azt jelenti: **ez fontos**. A böngésző félkövéren mutatja.
> - Az `em` (emphasis) hangsúlyt jelöl: *ezt* a szót nyomnád meg, ha felolvasnád. A böngésző dőlten mutatja.
> - A `br` sortörés. Akkor használd, ha a sortörés a tartalom része: versben, postacímben. Bekezdések közé új `<p>` való, nem két `<br>`.

> **Új elem: megjegyzés**
>
> ```html
> <!-- Ezt csak az látja, aki a forrást olvassa. -->
> ```
>
> A **megjegyzés** (comment) nem jelenik meg az oldalon. A VS Code-ban az *Edit → Toggle Block Comment* menüpont a kijelölt részt megjegyzéssé alakítja, még egyszer kiválasztva vissza. Titkot ne írj bele: a forrást bárki megnézheti.

Írd meg az oldal végét:

```html
<h3>Szombati bajnokság</h3>
<p>Minden szombaton 18 órakor kisorsoljuk a hét gépét.<br>
  Aki a legtöbb pontot éri el rajta, egy hétig ingyen játszik.</p>
```

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnézed a „Szombati bajnokság” részt. | A második mondat új sorban kezdődik. |
| Törlöd a `<br>`-t. | A két mondat egymás után áll. Tedd vissza! |
| A `</em>` helyett `<em>`-et írsz. | Az oldal hátralévő szövege is dőlt lesz: a böngésző nem tudja, hol a vége. |

## 1.4. Különleges karakterek

Mi van, ha azt akarod kiírni, hogy `<h1>`? Ha egyszerűen beírod, a böngésző elemnek hiszi.

> **Új elem: karakterhivatkozás**
>
> | Ezt írod | Ez látszik | Mikor kell? |
> |---|---|---|
> | `&lt;` | < | mindig, ha a szövegben kisebb jel van |
> | `&gt;` | > | ajánlott a `&lt;` párjaként |
> | `&amp;` | & | ha a szövegben & jel van |
> | `&copy;` | © | kényelmes, de a © közvetlenül is beírható |
> | `&nbsp;` | szóköz | **nem törhető szóköz**: a két szó nem kerülhet külön sorba, például `10&nbsp;óra` |
>
> A neve angolul character reference vagy entity. Az ékezetes betűket nem kell így írni, azokat az UTF-8 megoldja.

> **Jó tudni: további szövegelemek**
>
> | Elem | Mire való? |
> |---|---|
> | `<hr>` | témaváltás, vízszintes vonallal |
> | `<blockquote>` | hosszabb idézet |
> | `<code>`, `<pre>` | kód; a `pre` megtartja a sortöréseket |
> | `<small>` | apró betűs megjegyzés |
> | `<sup>`, `<sub>` | felső és alsó index: m², H₂O |

**Ellenőrizd:** írj a `</body>` elé egy új bekezdést: `<p>Rock &amp; roll, 5 &lt; 10</p>`. Az oldalon ez jelenik meg: Rock & roll, 5 < 10. Ha láttad, töröld ki.

## Mit látsz?

Döntsd el futtatás nélkül, mi jelenik meg, aztán ellenőrizd.

1. ```html
   <p>Egy
   kettő


   három</p>
   ```

2. ```html
   <p>Belépés <strong>csak <em>zsetonnal</em></strong>.</p>
   ```

3. ```html
   <h2>Hírek</h2>
   <!-- <p>Ma zárva.</p> -->
   <p>Holnap nyitva.</p>
   ```

4. Mi látszik, ha a `<title>` elemet a `<body>`-ba írod?

## Kapott oldal

Ezt az oldalt valaki más írta. Olvasd el, és válaszolj: melyik elem hibás, melyik fölösleges, és melyik van rossz helyen? Javítsd ki!

```html
<!DOCTYPE html>
<html>
<head>
  <title>Szörpbár<title>
</head>
<body>
  <h3>Szörpbár</h3>
  <h1>Málna, bodza, meggy</h1>
  <p>Egy pohár 400 Ft.<br><br>
  A pohár visszaváltható.</p>
</body>
</html>
```

*Segítség:* öt javítanivaló van. Az egyik miatt az egész oldal üres: kezdd azzal.

## Gyakorló feladatok

### 1/1. Elveszett macska ★☆☆

Bodza tegnapelőtt nem jött haza. Készíts róla hirdetést!

**Kapott fájl:** [`files/01-1-lost-cat`](files/01-1-lost-cat): [`texts.txt`](files/01-1-lost-cat/texts.txt)

![A hirdetés: nagy címsor, alatta három kisebb címsor bekezdésekkel, legalul apró betűs sor](img/t01-1.png)

1. Teljes HTML-váz, magyar nyelvvel, UTF-8 kódolással. A böngésző címsorába kerülő szöveg a szövegfájl elején van.
2. Egyetlen egyes szintű címsor, alatta három kettes.
3. A „fehér” fontos, a „nem” hangsúlyos. Két különböző elem!
4. A „Ha dorombol, ő az.” ugyanabban a bekezdésben, de új sorban.
5. Az `&` jel szabályosan, kóddal.
6. Az utolsó mondat előtt elválasztó vonal, maga a mondat apró betűs.
7. Tegyél a kódba megjegyzést arról, miért nincs telefonszám az oldalon.

### 1/2. Hetes ★★☆

Kockajáték, de a szabályai egyetlen kupacban hevernek. Adj nekik szerkezetet!

**Kapott fájl:** [`files/01-2-dice-game`](files/01-2-dice-game): [`texts.txt`](files/01-2-dice-game/texts.txt)

![A játékszabály három szintű címsorokkal](img/t01-2.png)

1. Három címsorszint kell, kihagyás nélkül. A „Dobás” és az „Értékelés” az „Egy kör” része.
2. A `<` és a `>` a szövegben kóddal szerepeljen. Szóközzel a `<` után a böngésző még kitalálja, mit akarsz. Írd át próbaképp a „< 7”-et arra, hogy `<hét`: mi tűnik el, és meddig?
3. Az „Értékelés” alatt a három szabály egy bekezdés, három sorban.
4. A fontos részeket te választod, de háromnál több ne legyen.

**Ráadás:** játsszatok le egy menetet, és ha hiányzik egy szabály, írd bele.

### 1/3. Négy sor ★☆☆

Írj egy négysoros verset a mai napodról, vagy másolj be egy régit (Petőfi versei már szabadon felhasználhatók).

1. A vers egyetlen bekezdés, soronként `<br>`-rel. Miért nem négy bekezdés?
2. A cím `h1`, a szerző neve a vers alatt, külön bekezdésben.
3. Töröld ki a `<br>`-eket, de hagyd meg a sortöréseket a kódban. Mi történik?

**A saját oldaladon:** készíts egy bemutatkozó oldalt magadról: név a `h1`-ben, három `h2` alatt egy-egy bekezdés (mit tanulsz, mit szeretsz, mire vagy büszke). Ezt fejezetről fejezetre bővíted majd.

## Összefoglalás

- Egy elem nyitó címkéből, tartalomból és záró címkéből áll; a tulajdonságait attribútumok adják meg.
- A `<head>` az oldalról szól, a `<body>` maga az oldal.
- A címsor szintje a szerepét jelöli, nem a méretét.
- A böngésző a sortöréseket és a fölös szóközöket egy szóköznek veszi.

> **Vizsgaszemmel**
>
> - A váz könnyű pont: `lang="hu"`, `charset`, kitöltött `<title>`. A kért böngészőcímet betűre pontosan írd be.
> - Ha a feladat „kiemelést” kér, a `strong` és az `em` a biztos választás. A `<b>` és az `<i>` csak a kinézetről szól.
> - A megadott szöveget másold, ne gépeld: egy elütés is hiba.
