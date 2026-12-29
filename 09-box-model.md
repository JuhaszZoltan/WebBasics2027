# 9. A dobozmodell

| | |
|---|---|
| **Témakör** | szélesség, belső és külső térköz, alaphelyzet, középre igazítás |
| **Előfeltétel** | 8. fejezet |
| **Törzsfeladatok** | 9.1–9.4. |
| **Becsült idő** | 90 perc |
| **Mintakód** | [`samples/ch09`](samples/ch09) |

Minden elem egy doboz. Ha ezt megérted, a CSS nagy része a helyére kerül. Ebben a fejezetben a dobozok mérete és távolsága a téma, a következőben a keretük és a hátterük.

![A kezdőlap: a tartalom középen, fehér dobozokban, térközökkel](img/ch09.png)

## 9.1. Négy réteg

![A dobozmodell rétegei kívülről befelé: margin, border, padding, content](img/box-model.svg)

> **Új elem: a doboz részei**
>
> - **content**: a tartalom, a szöveg vagy a kép.
> - **padding**: belső térköz, a tartalom és a szegély között. A háttérszín ide is kiterjed.
> - **border**: a szegély.
> - **margin**: külső térköz, a szomszédoktól való távolság. Mindig átlátszó.
>
> Oldalanként is megadhatók (`margin-top`, `margin-right`, `margin-bottom`, `margin-left`), és röviden is:
>
> | Írásmód | Jelentése |
> |---|---|
> | `padding: 1rem` | mind a négy oldal |
> | `padding: 1rem 2rem` | fent-lent 1, jobb-bal 2 |
> | `padding: 1rem 2rem 0` | fent 1, jobb-bal 2, lent 0 |
> | `padding: 1px 2px 3px 4px` | az óramutató járása szerint: fent, jobb, lent, bal |

**Mikor melyik?** Ha a háttérszínnel együtt szeretnéd növelni a helyet, `padding`. Ha a szomszédot szeretnéd odébb tolni, `margin`.

A DevToolsban az *Elements* fülön, a stílusok alján (vagy a *Computed* fülön) minden elem doboza ki van rajzolva, a valódi méretekkel. Ha valami nem ott van, ahol várod, itt nézd meg először.

## 9.2. Tiszta lap

**Cél:** a böngésző saját térközei eltűnnek, és te határozod meg őket.

A `style.css` elejére:

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}

* {
  margin: 0;
  padding: 0;
}
```

> **Új elem: `box-sizing`**
>
> Alapesetben a `width` csak a **tartalom** szélessége, a térköz és a szegély hozzáadódik. A `border-box` beállítással a `width` a **teljes** doboz, szegéllyel együtt.
>
> ![Ugyanaz a 290 képpontos szélesség kétféleképpen: content-box esetén a doboz 350, border-box esetén 290 képpont széles](img/box-sizing.svg)
>
> A képen mindkét doboz szabálya: `width: 290px; padding: 24px; border: 6px solid`. Számold utána: 290 + 2 × 24 + 2 × 6 = 350.
>
> A második könnyebb: ha két 50%-os doboz kell egymás mellé, tényleg elférnek. Ezért kezdődik ma szinte minden stíluslap ezzel a szabállyal. (A `*::before` és `*::after` a 11. fejezet clearfixénél kerül elő, addig csak másold.)

> **Új elem: CSS reset**
>
> A böngésző a címsoroknak, listáknak, bekezdéseknek magától ad margót, és böngészőnként nem is pontosan ugyanakkorát. A **reset** ezeket nullázza, hogy mindenhol ugyanonnan indulj.
>
> Az ára: innentől **mindennek neked** kell térközt adnod. A listák jele például eltűnik, ha nem adod vissza a bal oldali helyet.

```css
p,
ul,
ol,
table,
figure,
main > h1 {
  margin-bottom: 1rem;
}

h2,
h3 {
  margin-bottom: 0.5rem;
}

ul,
ol {
  padding-left: 1.5rem;
}
```

> **Háttér: két böngésző, két vonalzó**
>
> A kilencvenes évek végén a böngészők nem értettek egyet abban, mit jelent a szélesség. A szabvány szerint csak a tartalmat. Az Internet Explorer korai változatai viszont a teljes dobozt mérték. Ugyanaz az oldal ezért az egyik böngészőben szétcsúszott, a másikban nem, és a fejlesztők trükkökkel küldtek más számokat a kettőnek.
>
> Végül a szabvány nyert, és a Microsoft is átállt. Csakhogy a legtöbben úgy érezték, a „rossz” megoldás volt a kényelmesebb. Ezért került a CSS3-ba a `box-sizing`: azóta mindenki maga választhat, és szinte mindenki a régi Internet Explorer módszerét választja. (Forrás: [css-tricks.com](https://css-tricks.com/box-sizing/).)

## 9.3. Szélesség, középre helyezés

**Cél:** a tartalom nagy képernyőn sem lesz másfél méter széles.

```css
main {
  width: 90%;
  max-width: 960px;
  margin: 0 auto;
}
```

> **Új elem: `width`, `max-width`, `margin: auto`**
>
> - A `width: 90%` a szülő szélességének kilenctizede.
> - A `max-width: 960px` fölé akkor sem megy, ha a hely engedné. Van `min-width`, és függőlegesen `height`, `min-height`, `max-height` is.
> - A `margin: 0 auto` **középre teszi** a dobozt: a böngésző a megmaradt helyet kétfelé osztja. Csak akkor működik, ha a doboz keskenyebb a szülőjénél.
>
> **Magasságot szöveges doboznak ne adj.** Ha a szöveg hosszabb lesz, kilóg. Ha mindenképp kell egy legkisebb méret, `min-height`.

> **Új elem: `calc()`**
>
> Eltérő egységekkel is számolhatsz: `width: calc(100% - 200px)`. A műveleti jel két oldalán **kötelező** a szóköz.

## 9.4. Fehér dobozok

**Cél:** a szakaszok elválnak egymástól, és a szövegnek helye van a dobozban.

```css
section {
  background-color: white;
  margin: 1.5rem 0;
  padding: 1.5rem;
}
```

A `margin` a dobozokat távolítja el egymástól, a `padding` a szöveget tolja beljebb a fehér háttér szélétől. A fejléc sötét sáv lesz, ezért a benne lévő szöveg színét is át kell állítani:

```css
header {
  color: white;
  background-color: #1b1b3a;
  padding: 1rem;
  text-align: center;
}

header h1,
header a {
  color: #ffd166;
}
```

A menü lista, tehát a 9.2. rész neki is adott alsó margót és behúzást. Itt nem kellenek:

```css
nav ul {
  list-style: none;
  margin: 0;
  padding: 0;
}
```

```css
nav a:hover {
  color: white;
  text-decoration: underline;
}
```

A figyelmeztetés belső margót kap. A benne lévő utolsó bekezdés alsó margója ehhez hozzáadódna, azt vedd le:

```css
.notice {
  background-color: #ffe8a3;
  padding: 1rem;
}

.notice p:last-child {
  margin-bottom: 0;
}
```

> **Új elem: `:last-child`**
>
> Álosztály, mint a `:hover`: az az elem, amelyik a szülőjében az **utolsó**. A párja a `:first-child`.

Végül három apróság:

- a táblázat kitölti a dobozát: a `table` szabálya `width: 100%`;
- a `footer` belső margója `1.5rem`;
- a `.score` belső margója `0.1em 0.4em`. Az `em` a saját betűméretéhez igazodik.

A teljes stíluslap: [`samples/ch09/style.css`](samples/ch09/style.css).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Szélesre húzod az ablakot. | A tartalom középen marad, 960 képpontnál nem szélesebb. |
| A `section` `padding` sorát törlöd. | A szöveg a fehér doboz széléhez tapad. |
| A `section` `margin` sorát törlöd. | A fehér dobozok összeérnek. |
| A DevToolsban rámutatsz egy szakaszra. | Más szín jelzi a belső és a külső margót. |

## Mekkora a doboz?

```css
.ticket {
  width: 200px;
  padding: 20px;
  border: 5px solid black;
  margin: 10px;
}
```

1. Milyen széles a látható doboz `content-box` esetén? És `border-box` esetén?
2. Mennyi hely marad ilyenkor a szövegnek?
3. Mennyi helyet foglal vízszintesen, a margóval együtt?

## Gyakorló feladatok

### 9/1. A nap mondása ★★☆

**Kapott fájl:** [`files/09-1-quote`](files/09-1-quote): [`texts.txt`](files/09-1-quote/texts.txt)

![Fehér kártya halványkék háttéren, benne világos dobozban az idézet](img/t09-1.png)

1. Kezdd resettel: margó és belső margó nulla, a szélesség a szegélyt is tartalmazza.
2. A kártya a képernyő 90%-a, de legfeljebb 480 képpont. Vízszintesen középen van, fölötte 60 képpont hely.
3. A kártya belső margója 40 képpont, az idézeté fent és lent 16, oldalt 24.
4. A szerző neve jobbra igazítva, 16 képponttal az idézet alatt.
5. Számold ki: hány képpont széles hely marad az idézet szövegének egy nagy képernyőn? A DevTools *Computed* fülén ellenőrizheted.

### 9/2. Sávdiagram ★★☆

Diagram, rajzprogram nélkül: minden sáv egy doboz.

**Kapott fájl:** [`files/09-2-bar-chart`](files/09-2-bar-chart): [`texts.txt`](files/09-2-bar-chart/texts.txt)

![Négy vízszintes sáv, hosszuk 50, 25, 19 és 6 százalék](img/t09-2.png)

1. Minden sáv `div`, közös `bar` osztállyal és egy sajáttal.
2. A közös tulajdonságokat egyszer írd le: belső margó, távolság a következőtől, és hogy a felirat ne törjön meg.
3. A szélességek százalékban, pontosan a felirat szerint.
4. Miért lóg ki a két utolsó felirat a sávból, és mi történne, ha a szöveg fehér lenne?

**Ráadás:** kérdezd meg a saját osztályodat, és rajzold meg az igazi adatokat.

## Összefoglalás

- Kívülről befelé: `margin`, `border`, `padding`, tartalom.
- `* { margin: 0; padding: 0; }` és `box-sizing: border-box`: innen indulj.
- Középre: szélesség + `margin: 0 auto`.
- Magasságot szöveges doboznak ne adj, legfeljebb `min-height`-et.

> **Vizsgaszemmel**
>
> - A „belső margó” a `padding`, a „külső margó” a `margin`. A feladatok így, magyarul kérik.
> - Az `auto` margó a középre igazítás leggyakrabban kért módja. Ha nem működik, nézd meg, van-e a doboznak szélessége.
