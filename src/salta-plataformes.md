# Salta plataformes amb la RETRO Arcade · Manual de l'alumne

Dec 14, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** porta la granota d'una punta a l'altra del món saltant per les plataformes. Recull les monedes blaves (cada una val 1 punt) i no caiguis a la lava, que et treu una vida i et torna a l'inici. Quan arribes al **cofre**, passes al nivell següent. Hi ha **3 nivells** i tens **3 vides**. És un joc inspirat en els clàssics jocs de plataformes.

&#91;image: Captura del joc Salta plataformes: la granota, les plataformes de gespa, monedes i lava\]

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Corre i salta (gravetat i salts) i Bombes al laberint (mapa de rajoles i parets). |
| **Què aprendràs** | Dibuixar mons més grans que la pantalla, fer que la càmera segueixi el personatge, animar un sprite mentre camina i passar de nivell canviant de mapa. |

## Abans de començar

Faràs aquest joc en 8 passos. Prova'l cada vegada que el manual t'ho digui.

**Tres idees noves**

- **Un món més gran que la pantalla.** El mapa de cada nivell fa **30 caselles d'ample i 8 d'alt**. A la pantalla només n'hi caben 10 d'ample, així que la càmera seguirà la granota mentre camina.
- **Parets per trepitjar.** Com a Bombes al laberint, les rajoles poden ser **parets**. Aquí la gespa serà paret: la granota s'hi aguanta a sobre i no la travessa. La lava, les monedes i el cofre **no** són parets.
- **Una animació.** Mentre camina, la granota canviarà entre dues imatges cada 150 mil·lisegons. Quan deixes anar la creu, l'animació s'atura.

**Recorda com salta un sprite.** Com a Corre i salta, la **ay** (acceleració cap avall) fa de gravetat, i una **vy** negativa fa que el sprite pugi. Només deixarem saltar la granota quan toca a terra.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Salta plataformes`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `granota` i `nivell`.

Al simulador: **fletxes** = creu, **espai** = botó A.

## Pas 1. Dibuixa el primer nivell

El món del joc és un **mapa de rajoles** (tilemap). El dibuixaràs a la pestanya **Assets**.

1. A dalt, prem **Assets**. Prem el quadre verd **+** i tria **Tilemap**.
2. A baix a l'esquerra hi ha la mida del mapa. Canvia-la a **30** d'ample i **8** d'alt.
3. A baix, al quadre del nom, escriu `nivell1`.
4. A l'esquerra, prem **Gallery** i busca aquestes rajoles al desplegable de categories:
   - **Gespa**: a **Forest**, la gespa verda amb floretes grogues.
   - **Moneda** (quadre blau) i **cofre**: a **Dungeon**.
   - **Lava** (vermella i groga): a **Miscellaneous** o a **Dungeon**.
5. Amb el **llapis**, dibuixa el nivell com a la imatge de sota. El terra va a la fila de baix de tot. Deixa lliure la casella on començarà la granota: la **segona columna**, a la **penúltima fila**.
6. Ara les parets. Tria l'eina de **parets** (el botó amb un cub, al costat del quadre de la rajola) i pinta per sobre de **tota la gespa**. Activa **Show walls**, a dalt a la dreta, per veure on n'has posat.
7. Prem **Done**.

&#91;image: Editor de mapes de rajoles amb el nivell 1, la mida 30 per 8 i el nom nivell1\]

&#91;image: Nivell 1 amb Show walls activat: la gespa marcada com a paret\]

&#91;image: Nivell 1 acabat: gespa, dues basses de lava, monedes i el cofre al final\]

No posis parets damunt de la lava, les monedes ni el cofre: si no, la granota no els podrà tocar.

## Pas 2. La granota

Torna a **Blocks**. Dins d'`on start`, posa:

1. **Scene** › `set background color to` i tria el **blau cel**.
2. **Variables** › `set granota to` i, al forat, **Sprites** › `sprite [ ] of kind Player`. Clica el quadre gris i dibuixa una granota verda de **16 × 16** caselles.
3. **Controller** › `move granota with buttons`. Clica el ⊕ i posa **vx 80** i **vy 0**: la granota només caminarà cap als costats.
4. **Sprites** › `set granota x to 0`. Al desplegable, canvia **x** per **ay (acceleration y)** i posa **350**. Aquesta és la gravetat.
5. **Scene** › `camera follow sprite granota`.
6. **Scene** › `set tilemap to`. Clica el quadre gris, ves a **My Assets** i tria `nivell1`.
7. **Scene** › `place granota on top of`. Al forat, posa **Scene** › `tilemap col 0 row 0` i canvia-ho a **col 1** i **row 6**. Les columnes i les files es compten des de 0.

El bloc `on start` acabat el veuràs al pas 6, quan hi afegeixis els nivells.

**Prova-ho:** la granota ha de caure fins a la gespa i quedar-s'hi a sobre. Camina amb les fletxes: la càmera la segueix.

## Pas 3. Salta!

Posa **Controller** › `on A button pressed`. A dins:

1. **Logic** › `if … then`.
2. A la condició, **Scene** › `is granota hitting wall left` i canvia **left** per **bottom**. Vol dir: «la granota toca una paret per sota», és a dir, està a terra.
3. Dins de l'`if`, **Sprites** › `set granota vy (velocity y) to -200`.

&#91;image: Bloc on A button pressed que fa saltar la granota si toca a terra\]

**Prova-ho:** prem l'espai per saltar. Si tornes a prémer-lo enlaire, no ha de fer un segon salt.

## Pas 4. Camina amb animació

Faràs dues **funcions**: una per fer caminar la granota i una altra per aturar-la.

1. Ves a **Advanced** › **Functions** › **Make a Function…**, posa-li el nom `caminar` i prem **Done**. Fes-ne una altra que es digui `aturar`.
2. Dins de `caminar`, posa **Animation** › `animate granota frames … interval (ms) 150 loop ON`. Clica **frames** i dibuixa **dues** imatges de la granota amb les potes en posicions diferents. Truc: dibuixa la primera, prem el botó de duplicar el fotograma i canvia només les potes.
3. Dins d'`aturar`, posa **Animation** › `stop all animations on granota` i, a sota, **Sprites** › `set granota image to`. Hi has de dibuixar la granota quieta, igual que a `on start`.

&#91;image: Funcions caminar i aturar\]

4. Ara posa quatre blocs **Controller** › `on … button pressed`:
   - `on left button pressed` i `on right button pressed`: a dins, **Functions** › `call caminar`.
   - `on left button released` i `on right button released` (canvia **pressed** per **released**): a dins, `call aturar`.

&#91;image: Els quatre blocs de la creu: prémer camina i deixar anar atura\]

**Prova-ho:** quan camines, la granota mou les potes. Quan deixes anar la fletxa, es queda quieta.

## Pas 5. Monedes, lava i tornar a l'inici

1. Fes una funció nova que es digui `tornarAlPrincipi`. Arrossega-hi el bloc `place granota on top of tilemap col 1 row 6` que tenies a `on start`. A sota, afegeix `set granota vy (velocity y) to 0`, perquè no arribi caient de pressa.
2. A `on start`, al lloc on hi havia el bloc `place`, posa `call tornarAlPrincipi`. Afegeix-hi també **Info** › `set score to 0` i `set life to 3`.

&#91;image: Funció tornarAlPrincipi\]

3. Posa **Scene** › `on sprite of kind Player overlaps [ ] at location` i tria la rajola de la **moneda**. A dins:
   - **Scene** › `set [ ] at [ ]`. Tria la rajola **transparent** (la de quadres) i arrossega el `location` del bloc de dalt fins al segon forat. Així la moneda desapareix.
   - **Info** › `change score by 1`.

&#91;image: Bloc que recull la moneda i suma un punt\]

4. Posa un altre `on sprite of kind Player overlaps [ ] at location`, ara amb la rajola de la **lava**. A dins:
   - **Info** › `change life by -1`.
   - `call tornarAlPrincipi`.

&#91;image: Bloc de la lava: treu una vida i torna a l'inici\]

No cal programar el final de la partida: quan les vides arriben a 0, MakeCode fa sol el `game over`.

**Prova-ho:** agafa una moneda: ha de desaparèixer i sumar 1 punt. Salta a la lava: perds un cor i tornes a l'inici.

## Pas 6. Tres nivells

1. A **Assets**, selecciona `nivell1` i prem **Duplicate** dues vegades. Canvia el nom de les còpies a `nivell2` i `nivell3` i redibuixa-les com a les imatges. Així ja tenen la mida bona i les parets de la gespa. Recorda posar paret a la gespa nova i treure-la d'on posis lava.

&#91;image: Nivell 2: més plataformes i tres basses de lava\]

&#91;image: Nivell 3: basses de lava llargues que cal saltar per les plataformes\]

2. Fes una funció nova que es digui `carregarNivell`. A dins:
   - **Logic** › `if … then`. Prem el ⊕ de baix dues vegades per tenir un **else if** i un **else**.
   - A la primera condició, `nivell = 1`: posa-hi `set tilemap to nivell1`.
   - A l'**else if**, `nivell = 2`: `set tilemap to nivell2`.
   - A l'**else**: `set tilemap to nivell3`.
   - Després de l'`if`, a fora, `call tornarAlPrincipi`.

&#91;image: Funció carregarNivell que tria el mapa segons el nivell\]

3. A `on start`, treu `set tilemap to nivell1` i `call tornarAlPrincipi`. Al final, posa `set nivell to 1` i `call carregarNivell`. Ha de quedar així:

&#91;image: Bloc on start complet\]

**Prova-ho:** el joc ha de començar igual, al nivell 1. Per comprovar els altres nivells, canvia un moment `set nivell to 1` per 2 o per 3. Després torna-ho a deixar a 1.

## Pas 7. El cofre

Posa un altre `on sprite of kind Player overlaps [ ] at location` amb la rajola del **cofre**. A dins:

1. **Logic** › `if … then … else` (prem el ⊕ una vegada). A la condició, `nivell = 3`.
2. Dins de l'`if`: **Game** › `game over` i canvia-ho a **WIN**. Era l'últim nivell!
3. Dins de l'**else**: **Variables** › `change nivell by 1` i `call carregarNivell`.

&#91;image: Bloc del cofre: passa de nivell o guanya al nivell 3\]

**Prova-ho:** arriba al cofre del nivell 1: has de passar al nivell 2 i començar a l'esquerra. Al cofre del nivell 3 has de veure «You win!».

## Pas 8. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| La granota cau i desapareix per sota | La gespa no és paret. Torna al mapa, tria l'eina de parets i pinta-la. |
| La granota no cau, es queda enlaire | Falta `set granota ay (acceleration y) to 350` a `on start`. |
| La granota puja i baixa amb les fletxes | A `move granota with buttons`, **vy** ha de ser 0. |
| La granota no salta | Al bloc del salt, ha de dir **bottom**, no left. La **vy** ha de ser **-200**, amb el signe menys. |
| La granota salta enlaire sense parar | Falta l'`if is granota hitting wall bottom`: el `set vy` ha d'anar a dins. |
| La càmera no es mou | Falta `camera follow sprite granota` a `on start`. |
| La granota no mou les potes | Has dibuixat la mateixa imatge dues vegades a **frames**, o falta `call caminar` als blocs de prémer. |
| La granota s'atura però continua movent les potes | Falten els blocs `released` amb `call aturar`. |
| Les monedes no desapareixen | A `set [ ] at location`, ha d'haver-hi la rajola transparent i el `location` del bloc de dalt. |
| La lava no fa res | Has posat paret a sobre de la lava. Treu-la: la granota s'ha d'enfonsar una mica per tocar-la. |
| Al cofre no passa res | El cofre no pot ser paret. Revisa també que el bloc tingui la rajola del cofre. |
| Al nivell 2 apareixes en un lloc estrany | La casella de la segona columna, penúltima fila, ha d'estar buida a tots els nivells. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| So de moneda | **Music** › `play sound … in background` dins del bloc de la moneda. |
| Un quart nivell | Dibuixa `nivell4`, afegeix un altre `else if` a `carregarNivell` i, al cofre, canvia el 3 per 4. |
| Contra rellotge | **Info** › `start countdown 60 (s)` a `on start`. Quan s'acaba el temps, la partida s'acaba. |
| Una vida extra | Una rajola nova, per exemple un cor, que fa `change life by 1` i desapareix com les monedes. |
| Un enemic que es passeja | Un sprite de tipus `Enemy` amb **vx 30** que canvia de sentit quan toca una paret, i un bloc `overlaps` que treu una vida. |
| Un fons dibuixat | **Scene** › `set background image to` i dibuixa un cel amb núvols. |
