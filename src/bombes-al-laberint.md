# Bombes al laberint amb la RETRO Arcade · Manual de l'alumne

Dec 11, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** estàs atrapat en un laberint amb tres monstres. Posa bombes amb el botó **A** per obrir camí entre els totxos i atrapar els monstres amb l'explosió. Guanyes quan els has atrapat tots tres. Si un monstre et toca o et crema la teva pròpia bomba, perds. És un joc inspirat en el clàssic Bomberman.

&#91;image: Captura del joc Bombes al laberint: una explosió en creu i tres monstres\]

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Batalla aèria i Corre i salta. |
| **Què aprendràs** | Dibuixar un mapa de rajoles, fer servir parets, crear les teves pròpies funcions i fer que una bomba exploti en forma de creu. |

## Abans de començar

Faràs aquest joc en 7 passos. Prova'l cada vegada que el manual t'ho digui.

**Dues idees noves**

- **Mapa de rajoles (tilemap).** El laberint és una graella de quadrets de 16 × 16 punts, que s'anomenen **rajoles**. El nostre mapa té **11 columnes** i **9 files**. Les columnes i les files es compten des de 0: la casella de dalt a l'esquerra és la columna 0, fila 0.
- **Parets.** Algunes rajoles són **paret**: ningú les pot travessar. Al nostre joc, els murs grisos i els totxos són paret. Quan una bomba trenca un totxo, aquella casella deixa de ser paret.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Bombes al laberint`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `jugador`, `enemic`, `enemics`, `bomba`, `bombaPosada`, `foc`, `lloc`, `columna`, `fila`.

Al simulador: **fletxes** = creu, **espai** o **Z** = botó A.

## Pas 1. Dibuixa el laberint

1. Dins d'`on start`, posa **Scene** › `set tilemap to tilemap [ ]`.
2. Clica el quadre gris: s'obre l'**editor de mapes**.
3. Canvia la mida del mapa a **11 × 9** (a baix a l'esquerra de l'editor).
4. Necessites tres rajoles: un **mur** gris, un **totxo** i **terra**. Les pots triar de la galeria (**Gallery**) o dibuixar-les tu (**My Tiles** › botó per crear una rajola nova).
5. Pinta el mapa com el de la imatge de sota: tot el contorn i les columnes de dins de mur, uns quants totxos, i la resta de terra.
6. Tria l'eina de **parets** (la icona del mur) i pinta per sobre de tots els murs i tots els totxos. Les parets es veuen marcades en un altre color.
7. Prem **Done**.

Així ha de quedar el mapa. Els personatges no cal dibuixar-los al mapa: només indiquen on començaran el jugador (blau) i els tres monstres (lila).

&#91;image: Mapa del laberint d'11 columnes i 9 files\]

Rajoles que fem servir, d'esquerra a dreta: mur, totxo i terra.

&#91;image: Rajoles: mur, totxo i terra\]

**Prova-ho:** prem ▶. Has de veure el laberint al simulador.

## Pas 2. El jugador

Al final d'`on start`, posa:

1. **Sprites** › `set mySprite to sprite [ ] of kind Player`. Canvia la variable per `jugador` i dibuixa un personatge **petit**, d'unes 10 × 10 caselles, perquè passi bé pels passadissos.
2. **Scene** › `place mySprite on top of tilemap col 1 row 1`, amb `jugador`. Comença a la casella de dalt a l'esquerra.
3. **Controller** › `move jugador with buttons`. Clica el ⊕ i posa **vx 60** i **vy 60**.
4. **Scene** › `camera follow sprite jugador`. El mapa és una mica més gran que la pantalla i la càmera et seguirà.

**Prova-ho:** mou el jugador amb les fletxes. No ha de poder travessar els murs ni els totxos. Si els travessa, torna al pas 1 i marca'ls com a paret.

## Pas 3. Els monstres

Hi haurà tres monstres. En lloc de repetir els mateixos blocs tres vegades, faràs una **funció** que crea un monstre on li diguis.

1. **Advanced › Functions › Make a Function…**. Posa-li el nom `crearEnemic` i afegeix quatre paràmetres **Number**: `col`, `fila`, `vx` i `vy`.
2. Dins de la funció:
   - `set enemic to sprite [ ] of kind Enemy`. Dibuixa un monstre d'unes 12 × 12 caselles.
   - `place enemic on top of tilemap col (col) row (fila)`. Arrossega els paràmetres des de la capçalera de la funció.
   - `set enemic vx to (vx)` i `set enemic vy to (vy)`.
   - **Sprites** › `set enemic bounce on wall ON`: quan toca una paret, fa mitja volta.
3. Al final d'`on start`: `set enemics to 3` i tres blocs `call crearEnemic`:

| Monstre | col | fila | vx | vy | Com es mou |
| --- | --- | --- | --- | --- | --- |
| 1 | 7 | 1 | 30 | 0 | De costat a costat |
| 2 | 6 | 5 | -30 | 0 | De costat a costat |
| 3 | 9 | 7 | 0 | -30 | Amunt i avall |

**Prova-ho:** han d'aparèixer tres monstres que van i vénen sense travessar les parets. Si un et toca, de moment no passa res.

&#91;image: Funció crearEnemic\]

Així quedarà `on start` quan acabis el pas 6. Els blocs `bombaPosada` i `score` els afegiràs als passos 4 i 6.

&#91;image: Bloc on start complet\]

## Pas 4. Posa una bomba

Quan premis A, apareixerà una bomba on ets. Només pots tenir una bomba alhora.

1. A `on start`, afegeix `set bombaPosada to false` (**Logic** › `false`).
2. **Controller** › `on A button pressed`. A dins, **Logic** › `if not bombaPosada then`.
3. Dins de l'`if`:
   - `set bomba to sprite [ ] of kind …`. Dibuixa una bomba i, al tipus, tria **Add a new kind…** i escriu `Bomba`.
   - **Scene** › `place bomba on top of` **Scene** › `tilemap location of jugador`. La bomba es posa al centre de la casella on ets.
   - **Sprites** › `set bomba lifespan to 2000`: la bomba durarà 2 segons i després desapareixerà sola.
   - `set bombaPosada to true`.

**Prova-ho:** prem espai. Ha d'aparèixer una bomba que desapareix al cap de 2 segons. Si prems espai una altra vegada mentre hi és, no n'ha de sortir cap altra. (De moment, després de la primera ja no en sortiran més: ho arreglaràs al pas 5.)

&#91;image: Bloc on A button pressed que posa la bomba\]

## Pas 5. L'explosió

Quan la bomba desapareix, explota: crema la seva casella i les quatre del costat (dalt, baix, esquerra i dreta). Això fa una creu.

**La funció cremar**

Aquesta funció crema una sola casella. Crea-la amb dos paràmetres **Number**: `col` i `fila`.

1. `set lloc to` **Scene** › `tilemap col (col) row (fila)`.
2. **Logic** › `if not (tile at lloc is [mur]) then`. Els murs no es poden cremar. El bloc `tile at … is` és a **Scene**; tria el mur al desplegable.
3. Dins de l'`if`:
   - Un altre `if tile at lloc is [totxo] then` amb dos blocs a dins: **Scene** › `set [terra] at lloc` (el totxo es converteix en terra) i **Scene** › `set wall OFF at lloc` (ja no és paret).
   - Sota d'aquest `if` (però encara dins del primer): `set foc to sprite [ ] of kind …`. Dibuixa una flama de 16 × 16 i crea el tipus nou `Foc`.
   - `place foc on top of lloc` i `set foc lifespan to 500`: la flama dura mig segon.

&#91;image: Funció cremar\]

**Quan la bomba desapareix**

1. **Sprites** › `on destroyed sprite of kind Bomba`.
2. A dins, `set columna to` (`tilemap location of sprite` › **column**) i `set fila to` (… › **row**). Arrossega `sprite` des de la capçalera del bloc.
3. Cinc vegades `call cremar`: la casella de la bomba i les quatre del costat.

| Casella | col | fila |
| --- | --- | --- |
| La de la bomba | columna | fila |
| Dreta | columna + 1 | fila |
| Esquerra | columna − 1 | fila |
| A sota | columna | fila + 1 |
| A sobre | columna | fila − 1 |

4. Al final, `set bombaPosada to false`: ja pots posar una altra bomba.

&#91;image: Bloc on destroyed sprite of kind Bomba\]

**Prova-ho:** posa una bomba al costat d'un totxo i allunya't dues caselles, o amaga't darrere d'una cantonada. Quan exploti, han de sortir cinc flames en creu i el totxo s'ha de convertir en terra. Els murs grisos no s'han de trencar mai.

## Pas 6. Guanyar i perdre

1. A `on start`, afegeix **Info** › `set score to 0`.
2. **Sprites** › `on sprite of kind Foc overlaps otherSprite of kind Enemy`:
   - `destroy otherSprite`, **Info** › `change score by 1` i `change enemics by -1`.
   - `if enemics = 0 then` → **Game** › `game over WIN`.
3. `on sprite of kind Player overlaps otherSprite of kind Foc` → `game over LOSE`. Compte amb les teves bombes!
4. `on sprite of kind Player overlaps otherSprite of kind Enemy` → `game over LOSE`.

&#91;image: Bloc on sprite of kind Foc overlaps otherSprite of kind Enemy\]

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Foc\]

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Enemy\]

**Prova-ho:** atrapa un monstre amb una explosió: ha de desaparèixer i la puntuació ha de pujar 1. Quan els atrapis tots tres, guanyes. Si et toca un monstre o la teva flama, perds.

**Truc per jugar:** després de posar una bomba, allunya't dues caselles en línia recta o gira una cantonada. L'explosió només arriba a una casella de distància.

## Pas 7. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| El jugador o els monstres travessen murs o totxos | A l'editor de mapes, marca'ls amb l'eina de **parets**. |
| El jugador s'encalla a les cantonades | Fes el dibuix del jugador més petit (unes 10 × 10 caselles). |
| Els monstres no es mouen | Revisa els números de `vx` i `vy` de cada `call crearEnemic`. |
| Els monstres s'enganxen a la paret | Falta `set enemic bounce on wall ON` a la funció `crearEnemic`. |
| Només es pot posar una bomba en tota la partida | Falta `set bombaPosada to false` al final d'`on destroyed … Bomba`. |
| La bomba no explota | Revisa `set bomba lifespan to 2000` i que el bloc `on destroyed` sigui del tipus **Bomba**. |
| Les flames surten en un lloc estrany | Revisa la taula del pas 5: cada `cremar` ha de tenir el +1 o el −1 al lloc correcte. |
| Els totxos es cremen però no desapareixen | Dins de `cremar`, falta `set [terra] at lloc`. |
| Després de cremar un totxo encara no pots passar | Falta `set wall OFF at lloc`. |
| Les bombes trenquen els murs grisos | El primer `if` de `cremar` ha de tenir **not** i el mur al desplegable. |
| Atrapes tots els monstres però no guanyes | A `on start` ha de ser `set enemics to 3`, i al bloc del foc, `change enemics by -1`. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| Un quart monstre | Afegeix un altre `call crearEnemic` amb una casella de terra lliure, i posa `enemics` a 4. |
| Sona un so quan explota la bomba | **Music** › `play sound … in background` dins d'`on destroyed … Bomba`. |
| Tens 3 vides | `set life to 3` a `on start`. Quan et toca un monstre, `change life by -1` i torna el jugador a la columna 1, fila 1, en lloc de `game over`. |
| Un segon nivell | Quan guanyes, en lloc de `game over WIN`, posa un mapa nou amb `set tilemap to` i crea monstres nous. |
| Explosió més gran | Fes que `cremar` també cremi a 2 caselles de distància. Compte: si hi ha un mur al mig, no hauria de passar! |
