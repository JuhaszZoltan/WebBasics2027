# A függelék: követelmények és fejezetek

Ez a rész annak szól, aki tudni szeretné, melyik hivatalos követelmény hol van a jegyzetben. A **KKK** a szoftverfejlesztő és -tesztelő szakma képzési és kimeneti követelménye: ez köti a vizsgát. A **PTT** a programtanterv: ajánlás, mit és hány órában érdemes tanítani.

## A.1. Az alapvizsga weboldalas feladata (KKK 7.3.2 A)

| Követelmény | Fejezet |
|---|---|
| `!DOCTYPE`, `html`, `head`, `body`, `meta` | 1 |
| `header`, `nav`, `main`, `section`, `footer` | 4 |
| `p`, `title`, `h1`–`h6`, `strong`, `em` | 1 |
| `img`, `a`, `link`, `figure`, `figcaption` | 2 |
| `div`, `span` | 4 |
| `href`, `target`, `src`, `alt` | 2 |
| `lang`, `charset` | 1 |
| `style` | 7 |
| `ul`, `ol`, `li`, `table`, `tr`, `td`, `th`, `caption` | 3 |
| soron belüli, belső, külső CSS | 7 |
| univerzális, elem-, azonosító-, osztályszelektor | 7 |
| `color`, `opacity` | 7 |
| `font*`, `line-height`, `text-align`, `text-decoration`, `text-transform`, `letter-spacing`, `list-style*`, `cursor`, `white-space`, `vertical-align` | 8 |
| `background*`, `border*`, `box-shadow`, `box-sizing`, `margin*`, `padding*`, `overflow`, `width*`, `height*` | 9–10 |
| `display`, `float`, `position`, `top`, `bottom`, `left`, `right`, `z-index` | 11–12 |
| `rgb()`, `rgba()` | 7 |
| `url()`, `calc()` | 9–10 |
| `em`, `rem`, `%`, `vw`, `vh` | 8 |
| médialekérdezés, töréspont, viewport | 14 |
| Bootstrap: tipográfia, konténer, rács, szöveg, kép | 15 |
| Bootstrap: lista, táblázat, elkülönítés, panel, gomb | 16–17 |
| HTML-ellenőrző használata | 5 |
| drótváz alapján, elváráslista szerint | 19 |
| csoportmunka-eszközök, Git, projektmenedzsment (írásbeli) | 6 |

## A.2. Programtanterv az alapvizsgáig (PTT 3.4.1.6.2–6)

| Témakör | Óra | Fejezet |
|---|---|---|
| Webszerkesztési alapok | 14 | 0–3 |
| Hibakeresés, verziókezelő és csoportmunka-eszközök | 10 | 5–6 |
| Weboldalak formázása | 14 | 4, 7–12 |
| Reszponzív weboldalak | 12 | 14–17 |
| Ismerkedés a JavaScripttel | 4 | 18 |

A 13. fejezet (Flexbox, Grid) a tantervben az alapvizsga utáni részhez tartozik, a szakmában viszont ma ez az elrendezés alapeszköze. A tanterv többi, JavaScriptről szóló részét a [JavaScript-jegyzet](https://github.com/JuhaszZoltan/JavaScriptBasics2027) tartalmazza.

## A.3. Követelmény és mai gyakorlat

A követelmények szövege néhány helyen régebbi, mint a mai eszközök. A jegyzet mindkettőt megtanítja: a vizsgán az első oszlop kell, munkában a második.

| A követelményben | Ma | Miért? |
|---|---|---|
| Atom, Brackets szerkesztő | VS Code | mindkettő fejlesztését leállították |
| Plunker, JSBin | CodePen, JSFiddle | ugyanaz a cél, ezek az elterjedtebbek |
| `git checkout` | `git switch`, `git restore` | két külön feladat két külön parancsot kapott; a régi is működik |
| elrendezés `float`-tal, clearfix | Flexbox, Grid; ha mégis `float`, akkor `display: flow-root` | a `float` a szöveg körbefuttatására készült |
| `rgba()`, `hsla()` | `rgb()`, `hsl()` átlátszósággal is | a két alak egyenértékű lett |
| jumbotron | `p-5` és háttérszín | a Bootstrap 5-ből kikerült |
| panel | `card` | a Bootstrap 4 óta |
| `rel`, `viewport` a CSS-jellemzők között | HTML-attribútum, illetve a `meta` elem értéke | a felsorolásban tévedésből szerepelnek a CSS-nél |
| `textjustify` | `text-align: justify` | ezzel lehet sorkizárt szöveget kérni |
| `alert()` | üzenet az oldalon, próbához `console.log` | az `alert` megállítja az oldalt |
