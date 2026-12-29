# 6. Git, GitHub és csapatmunka

| | |
|---|---|
| **Témakör** | verziókezelés, helyi és távoli tároló, ágak, ütközés; közzététel; projektmunka |
| **Előfeltétel** | 5. fejezet: három hibátlan oldal |
| **Törzsfeladatok** | 6.1–6.6. |
| **Becsült idő** | 2 × 90 perc |

Biztosan láttál már ilyen mappát: `weblap.zip`, `weblap_uj.zip`, `weblap_vegleges.zip`, `weblap_vegleges2.zip`. A **Git** ezt a problémát oldja meg: egyetlen mappád van, és bármelyik korábbi állapotához vissza tudsz menni. A fejezet végére a Pixelpince mindenki számára elérhető lesz a neten.

A képernyőképes, lépésenkénti útmutató külön jegyzetben van: [GitHub-útmutató kezdőknek](https://github.com/JuhaszZoltan/GitHubGuide2026). Itt a lényeget és a webes részt találod.

## 6.1. Mit csinál a Git?

![A munkamappából a git add az előkészítő területre, a git commit a helyi tárolóba, a git push a GitHubra viszi a változást](img/git.svg)

> **Új elem: a Git szótára**
>
> - **tároló** (repository, röviden repó): a mappád a teljes előtörténetével együtt.
> - **commit**: egy mentett állapot, üzenettel, dátummal, szerzővel. Mint egy mentési pont a játékban.
> - **előkészítő terület** (staging area): ide teszed, ami a következő commitba kerül.
> - **ág** (branch): a commitok egy külön vonala. A fő ág neve `main`.
> - **távoli tároló** (remote): ugyanaz a repó egy szerveren, például a **GitHubon**.
>
> A Git a **te gépeden** futó program. A GitHub egy **weboldal**, amely Git-tárolókat őriz. Az egyik a másik nélkül is használható.

> **Háttér: tíz nap alatt**
>
> A Gitet a Linux megalkotója, Linus Torvalds írta. A Linux fejlesztői addig egy másik programot, a BitKeepert használták, 2005 tavaszán azonban elvesztették az ingyenes használat lehetőségét. Torvalds nem talált olyat, amely elég gyors lett volna több ezer ember közös munkájához, ezért félretette a Linuxot, és írt egyet.
>
> Az első változat nagyjából tíz nap alatt készült el, az első commit dátuma 2005. április 7. A program ekkor már saját magát tárolta. (Forrás: [interjú Linus Torvaldsszal](https://www.linuxfoundation.org/blog/blog/10-years-of-git-an-interview-with-git-creator-linus-torvalds), Linux Foundation.)

## 6.2. Telepítés és az első commit

**Cél:** a Pixelpince mappája tároló lesz.

1. Töltsd le a Gitet a [git-scm.com](https://git-scm.com/) oldalról. A telepítő sok kérdést tesz fel, mindegyiknél jó az alapválasz.
2. A VS Code-ban nyisd meg a `pixelpince` mappát, majd a *Terminal → New Terminal* menüponttal a terminált. Ide gépeled a parancsokat.
3. Mutatkozz be a Gitnek. Ezt gépenként egyszer kell megtenni:

```text
git config --global user.name "Kiss Anna"
git config --global user.email "anna@email.example"
```

> **Jó tudni: az e-mail-címed látszani fog**
>
> A név és a cím minden commitba bekerül, és nyilvános repóban bárki elolvashatja. A GitHub ad helyette egy olyan címet, amely nem árulja el a valódit: *Settings → Emails → Keep my email addresses private*.

4. Hozd létre a tárolót, és nézd meg az állapotát:

```text
> git init -b main
Initialized empty Git repository in …/pixelpince/.git/

> git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        images/
        index.html
        machines.html
        visit.html

nothing added to commit but untracked files present (use "git add" to track)
```

A `>` után az áll, amit te írsz be, alatta a Git válasza. Az *untracked* azt jelenti: „látom, de még nem figyelem”. Azt is megmondja, mi a következő lépés.

5. Tedd be mindet az előkészítő területre, és készítsd el az első commitot:

```text
git add .
git commit -m "Három oldal: kezdőlap, gépek, látogatás"
```

6. Módosíts valamit: a `visit.html`-ben legyen 1700 Ft a tíz zseton. Aztán:

```text
> git status
On branch main
Changes not staged for commit:
        modified:   visit.html

> git diff
-            <td colspan="2">1800 Ft</td>
+            <td colspan="2">1700 Ft</td>

> git commit -am "Olcsóbb a tíz zseton"
[main 1bccda9] Olcsóbb a tíz zseton
 1 file changed, 1 insertion(+), 1 deletion(-)

> git log --oneline
1bccda9 Olcsóbb a tíz zseton
e3367d3 Három oldal: kezdőlap, gépek, látogatás
```

(A válaszokat a lényegre rövidítettem.)

> **Új elem: a mindennapi parancsok**
>
> | Parancs | Mit csinál? |
> |---|---|
> | `git init` | tárolót készít a mappából |
> | `git status` | hol tartok? Semmit nem ront el, írd be bármikor. |
> | `git add .` | minden változást előkészít; a pont helyén fájlnév is állhat |
> | `git commit -m "…"` | menti az előkészített állapotot |
> | `git commit -am "…"` | `add` és `commit` egyben, de **új fájlokra nem** |
> | `git diff` | mi változott a legutóbbi commit óta |
> | `git log --oneline` | az eddigi commitok, soronként egy |
> | `git restore visit.html` | visszaállítja a fájlt a legutóbb előkészített vagy commitolt állapotára. Ami azóta változott, elvész, **akkor is, ha elmentetted**. |

> **Jó tudni: a jó commitüzenet**
>
> Azt írja le, **mi** változott, röviden: „Olcsóbb a tíz zseton”. Az „asdf”, „javítás2” és „utolsó” egy hónap múlva semmit nem mond.

## 6.3. Ágak

**Cél:** kipróbálsz egy változtatást úgy, hogy a kész oldal közben érintetlen marad.

A főnök szerint a bajnokság talán 19 órakor kezdődik majd. Még nem biztos, ezért külön ágon írod át:

```text
> git switch -c cup-date
Switched to a new branch 'cup-date'
```

Az `index.html`-ben a 18 órát írd át 19-re, mentsd el, majd:

```text
> git commit -am "A bajnokság 19 órakor kezdődik"
[cup-date 71d3ee5] A bajnokság 19 órakor kezdődik

> git switch main
Switched to branch 'main'
```

Nézz rá az `index.html`-re: megint 18 óra áll benne. A másik ágon a 19 óra megvan. A főnök rábólint, tehát beolvasztod:

```text
> git merge cup-date
Updating 1bccda9..71d3ee5
Fast-forward
 index.html | 2 +-

> git branch -d cup-date
Deleted branch cup-date (was 71d3ee5).
```

> **Új elem: ágkezelő parancsok**
>
> | Parancs | Mit csinál? | Régebbi alakja |
> |---|---|---|
> | `git branch` | felsorolja az ágakat | |
> | `git switch -c név` | új ágat nyit, és átlép rá | `git checkout -b név` |
> | `git switch név` | átlép egy meglévő ágra | `git checkout név` |
> | `git merge név` | a megadott ágat beolvasztja abba, **amelyiken állsz** | |
>
> A `checkout` ma is működik, és sok leírásban, vizsgakérdésben ezzel találkozol. A `switch` újabb és egyértelműbb.

### Ütközés

Ha két ágon **ugyanazt a sort** írták át, a Git nem tudja, melyik a jó. Ez az **ütközés** (merge conflict). Idézz elő egyet! Az új ágon legyen 20 óra a bajnokság kezdete, a `main` ágon pedig 17:

```text
git switch -c late-start
```

Írd át az `index.html`-t 20 órára, mentsd el, majd:

```text
git commit -am "A bajnokság 20 órakor kezdődik"
git switch main
```

Most itt is írd át ugyanazt a sort, 17 órára, mentsd el, és próbáld beolvasztani a másik ágat:

```text
> git commit -am "A bajnokság 17 órakor kezdődik"
[main 9ed4918] A bajnokság 17 órakor kezdődik

> git merge late-start
Auto-merging index.html
CONFLICT (content): Merge conflict in index.html
Automatic merge failed; fix conflicts and then commit the result.
```

A fájlba beírja mindkét változatot:

```text
<<<<<<< HEAD
      <p>Minden szombaton 17 órakor kisorsoljuk a hét gépét.
=======
      <p>Minden szombaton 20 órakor kisorsoljuk a hét gépét.
>>>>>>> late-start
```

Fent az áll, ami a mostani ágadon van, lent, ami a másikon. **Te döntesz:** hagyd meg a jót, töröld a másikat és a három jelölősort, mentsd el, majd `git add .` és `git commit -m "…"`. Egy harmadik változatot is írhatsz: itt legyen megint 18 óra, a következő fejezetekben ez áll. A VS Code gombokat is kínál hozzá a sorok fölött. Az ütközés nem hiba, hanem kérdés.

## 6.4. Fel a GitHubra

**Cél:** a tárolód a GitHubon is megvan, és egy másik gépen folytatni tudod.

1. A [github.com](https://github.com/) oldalon regisztrálj, majd jobb fent a **+** jelnél válaszd a *New repository* pontot. A neve legyen `pixelpince`, a láthatósága **Public**. Mást ne jelölj be: a repónak üresnek kell lennie.
2. A GitHub megmutatja a repó címét. A terminálban kösd össze a kettőt, és töltsd fel:

```text
git remote add origin https://github.com/felhasznalonev/pixelpince.git
git push -u origin main
```

Az első alkalommal a böngészőben be kell jelentkezned.

3. A következő feltöltésekhez már elég ennyi: `git push`.

| Parancs | Irány | Mikor? |
|---|---|---|
| `git push` | gépről a GitHubra | ha befejeztél egy részt |
| `git pull` | GitHubról a gépre | mielőtt dolgozni kezdesz |
| `git clone cím` | GitHubról a gépre, először | másik gépen, vagy más repójánál |

> **Tipikus hiba: jelszó a repóban**
>
> A nyilvános repó tényleg nyilvános, az előtörténetével együtt. Ha egyszer feltöltöttél egy jelszót, hiába törlöd a következő commitban, a régiben ott marad. Amit nem akarsz feltölteni, annak a nevét írd egy `.gitignore` nevű fájlba, soronként egyet.

## 6.5. Az oldalad a neten: GitHub Pages

**Cél:** a Pixelpince címe elküldhető bárkinek.

1. A repó oldalán nyisd meg a *Settings* fület, majd bal oldalt, a *Code, planning, and automation* csoportban a *Pages* pontot.
2. A *Build and deployment* résznél a *Source* legyen **Deploy from a branch**.
3. Alatta válaszd a `main` ágat és a `/ (root)` mappát, majd **Save**.
4. Várj egy-két percet, és frissítsd az oldalt. Megjelenik a cím: `https://felhasznalonev.github.io/pixelpince/`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Megnyitod a címet a telefonodon. | Ugyanaz az oldal látszik, mint a gépeden. |
| Átírsz egy mondatot, `commit`, `push`. | Egy-két perc múlva a neten is az új szöveg van. |
| Egy kép a gépeden látszik, a neten nem. | Nézd meg a kis- és nagybetűket: a GitHub szerverének a `Logo.png` és a `logo.png` két külön fájl. |

> **Tipikus hiba: kép másik weboldalról**
>
> Amíg az oldal csak a gépeden van, senkit nem zavar, honnan van a kép. Ha közzéteszed, már számít: idegen képet csak akkor használhatsz, ha a licence engedi.

## 6.6. Dolgozni együtt

Egy weboldalt ritkán készít egyetlen ember. A kód közös helye a GitHub; a beszélgetésnek és a feladatoknak is kell egy.

| Mire? | Eszközök | Mit érdemes tudni róla? |
|---|---|---|
| beszélgetés | Slack, Microsoft Teams, Webex, Discord | **csatornákra** (channel) oszlik, témánként; a válasz szálba (thread) kerül; fájl és kódrészlet is küldhető |
| feladatok | Trello, GitHub Projects | kártyák oszlopokban: *Teendő*, *Folyamatban*, *Kész*. A neve **kanbantábla**. |
| kód | Git és GitHub | a változtatás **pull request**ben érkezik: valaki átnézi, mielőtt a `main`-be kerül |

Egy **projekt** olyan munka, amelynek van célja, eleje, vége, és korlátozott az ideje, pénze. A lépései:

1. **Kezdeményezés:** mi a cél, kinek készül, mikorra, miből?
2. **Tervezés:** feladatokra bontás, sorrend, felelősök, határidők.
3. **Végrehajtás:** elkészítik, ami a tervben van.
4. **Követés és ellenőrzés:** jól haladunk? Azt kapjuk, amit akartunk? Ha nem, módosul a terv.
5. **Dokumentálás:** végig, nem a végén: döntések, használati útmutató.
6. **Zárás:** átadás, és annak megbeszélése, mit csinálnánk másképp.

> **Jó tudni: vízesés és agilis**
>
> A **vízesésmodellben** (waterfall) a lépések egyszer, egymás után jönnek: a megrendelő a végén látja először a kész terméket. Az **agilis** (agile) módszereknél, például a Scrumban, a csapat néhány hetes szakaszokban dolgozik, és minden szakasz végén mutat valami működőt. Weboldalnál többnyire az utóbbi való, mert a megrendelő gyakran akkor tudja meg, mit szeretne, amikor meglátja, mit nem.

## Mit ír ki?

Az `index.html`-ben átírtál egy szót, és elmentetted. Létrehoztál egy új fájlt is: `rules.html`. Ezután ezt a parancsot adod ki:

```text
git commit -am "Házirend"
```

Benne van a commitban az `index.html` változása? És a `rules.html`? Hogyan ellenőriznéd?

## Gyakorló feladatok

### 6/1. Három commit ★☆☆

1. Vedd elő az egyik eddigi feladatod mappáját, és készíts belőle tárolót.
2. Az első commit a mostani állapot. Utána változtass valamit kétszer, és mindkét változás külön commit legyen, beszédes üzenettel.
3. Írd át az oldal címét, mentsd el, nézd meg a `git diff`-et, majd állítsd vissza `git restore`-ral.
4. A `git log --oneline` kimenete pontosan három sor.

### 6/2. Csinálj ütközést! ★★☆

A legjobb ütközés az, amelyet te rendezel, és semmi nem múlik rajta.

1. Egy új tárolóban legyen egy `index.html`, benne egy bekezdés: „A legjobb pizza a sajtos.” Ez az első commit.
2. Nyiss egy `pineapple` ágat, írd át a mondatot ananászosra, commit.
3. Lépj vissza a `main`-re, írd át ugyanezt a mondatot gombásra, commit.
4. Olvaszd be a `pineapple` ágat. Mit ír a Git, és mi került a fájlba?
5. Döntsd el a vitát, és fejezd be az összeolvasztást.
6. Mit mutat a `git log --oneline --graph`?

Ketten is játszható, egy közös GitHub-repóval: mindketten a saját gépeteken írjátok át ugyanazt a sort, aztán a második `push` előtt jön a meglepetés.

### 6/3. Kanbantábla ★☆☆

Hárman osztálykirándulást szerveztek, és weboldalt is készítetek hozzá.

1. Készíts táblát a Trellóban, a GitHub Projectsben vagy papíron, három oszloppal: *Teendő*, *Folyamatban*, *Kész*.
2. Írj legalább nyolc kártyát. Mindegyiknek legyen felelőse és határideje.
3. Jelöld, melyik kártya a projekt melyik lépéséhez tartozik: tervezés, végrehajtás vagy ellenőrzés.
4. Melyik kártya nem kezdhető el, amíg egy másik nincs kész?

**A saját oldaladon:** tedd fel a GitHubra, és kapcsold be rajta a Pagest. Gondold végig előtte, mit szeretnél magadról nyilvánosan megosztani.

## Összefoglalás

- `add` → `commit` → `push`: a változás útja a gépedről a GitHubra. Visszafelé `pull`.
- Ág: kipróbálsz valamit, a `main` közben ép marad. `switch -c`, majd `merge`.
- A GitHub Pages a repód HTML-fájljait weboldalként mutatja.
- A projekt lépései: kezdeményezés, tervezés, végrehajtás, követés és ellenőrzés, dokumentálás, zárás.

> **Vizsgaszemmel**
>
> - Az alapvizsga írásbeli tesztjében egy-egy kérdés jellemzően a csoportmunka-eszközökről és a projektmenedzsmentről szól. Tudd, mi a különbség a Git és a GitHub, a `commit` és a `push`, a `clone` és a `pull` között.
