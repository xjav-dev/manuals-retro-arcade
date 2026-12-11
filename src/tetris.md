# Tetris amb la RETRO Arcade · Manual de l'alumne

Nov 30, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** col·loca les peces que cauen perquè formin files senceres, sense forats. Les mous amb la creu i les gires amb el botó **A**. Cada fila plena desapareix i et dona 100 punts. Si les peces arriben a dalt de tot, s'acaba la partida.

&#91;image: Captura del Tetris: peces de colors al tauler i una barra que cau\]

| Dificultat | ★★★ Difícil |
| --- | --- |
| **Temps** | 4 sessions o més |
| **Què has de saber abans** | Haver fet els jocs de naus i de Corre i salta. |
| **Què aprendràs** | Guardar moltes dades en una llista, crear les teves pròpies funcions i girar peces amb coordenades. |

**Consell:** és un repte llarg. Fes-lo en parella, segueix els passos en ordre i prova el joc cada vegada que el manual t'ho digui.

## Abans de començar

Faràs un Tetris en 9 passos. Les peces cauen, les mous amb la creu, les gires amb el botó **A** i, quan omples una fila sencera, desapareix i guanyes 100 punts. Si una peça nova ja no hi cap, s'acaba la partida.

Aquest joc és més llarg que el de naus: fa servir **llistes** i **funcions**. Llegeix aquesta pàgina abans de començar i prova el joc cada vegada que el manual t'ho digui.

**Com funciona el tauler**

- El tauler és una graella de **10 columnes** (de 0 a 9) i **20 files** (de 0 a 19). La fila 0 és a dalt.
- Cada casella fa **6 punts** de costat a la pantalla, així que el tauler fa 60 × 120 punts.
- El joc guarda el tauler en una llista anomenada `tauler` amb **200 números** (10 × 20). Cada número diu què hi ha en una casella: **0 = buida**, qualsevol altre número = el color d'un tros de peça.
- Per saber quina posició de la llista correspon a una casella, es fa servir aquesta fórmula: **posició = fila × 10 + columna**. Per exemple, la casella de la fila 2, columna 3 és la posició 23.

**Com funcionen les peces**

- Cada peça té **4 quadrats**. La peça que cau es guarda en dues llistes de 4 números: `pecaX` (columnes) i `pecaY` (files).
- Aquests números són **desplaçaments** respecte al centre de la peça. El centre és a la casella (`posX`, `posY`). Per exemple, si `posX` és 4 i un quadrat té X = −1, aquell quadrat és a la columna 3.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Tetris`.
2. Treballa a la pestanya **Blocks**.
3. Les variables i les funcions es creen a **Variables › Make a Variable…** i a **Advanced › Functions › Make a Function…**. Escriu els noms exactament com al manual, sense accents: `tauler`, `pecaX`, `pecaY`, `posX`, `posY`, `tipus`, `pantalla`, `formesX`, `formesY`, `colors`.

## Pas 1. Prepara la pantalla i les dades

Dins d'`on start` crearàs el tauler negre, la llista de 200 caselles buides i les dades de les 7 peces.

Posa aquests blocs dins d'`on start`, en aquest ordre:

1. **Scene** › `set background color to` i tria un color fosc (el lila fosc, per exemple).
2. **Variables** › `set pantalla to` amb **Advanced › Images** › `create image width 60 height 120` a dins. Aquesta imatge serà el tauler: hi dibuixaràs les peces.
3. **Sprites** › `set mySprite to sprite [ ] of kind Player`.
   - Canvia la variable `mySprite` per una de nova anomenada `taulerSprite`.
   - Arrossega la variable `pantalla` al lloc del dibuix.
4. **Variables** › `set tauler to` amb **Advanced › Arrays** › `empty array` a dins.
5. **Loops** › `repeat 200 times`. A dins, **Arrays** › `tauler add value 0 to end`. Així la llista tindrà 200 zeros: totes les caselles buides.
6. Tres blocs **Variables** › `set … to` amb un text (**Advanced › Text** › `" "`) a dins. Copia els textos amb molta cura:
   - `formesX` = `0123001220121212120110120112`
   - `formesY` = `1111011101111122112201111122`
   - `colors` = `9845732`
7. **Info** › `set score to 0`.

**Què volen dir aquests textos?** Cada peça ocupa 4 xifres seguides de `formesX` i 4 de `formesY`, una per quadrat. A cada xifra li restarem 1, per això el 0 vol dir −1 (una casella a l'esquerra o a dalt del centre), l'1 vol dir 0 (el centre) i el 2 vol dir +1. El text `colors` té un número de color per a cada peça.

| Peça | Número (tipus) | X (4 xifres) | Y (4 xifres) | Color |
| --- | --- | --- | --- | --- |
| I (barra) | 0 | 0123 | 1111 | 9 (blau clar) |
| J | 1 | 0012 | 0111 | 8 (blau) |
| L | 2 | 2012 | 0111 | 4 (taronja) |
| O (quadrat) | 3 | 1212 | 1122 | 5 (groc) |
| S | 4 | 1201 | 1122 | 7 (verd) |
| T | 5 | 1012 | 0111 | 3 (rosa) |
| Z | 6 | 0112 | 1122 | 2 (vermell) |

**Prova-ho:** prem ▶. Has de veure un rectangle negre al mig de la pantalla i la puntuació 0 a dalt a la dreta. Encara no surt cap peça.

Així quedarà `on start` quan acabis el pas 4 (els dos blocs `call` del final els afegiràs llavors):

&#91;image: Bloc on start complet\]

## Pas 2. Funció potMoure: hi cap la peça?

Aquesta funció respon **true** (sí) o **false** (no) a una pregunta: si movem la peça `dx` caselles cap als costats i `dy` cap avall, hi cap? La faràs servir per caure, moure, girar i saber si s'ha acabat la partida.

1. **Advanced › Functions** › **Make a Function…**. Posa-li el nom `potMoure` i afegeix dos paràmetres de tipus **Number**: `dx` i `dy`.
2. A dins, **Loops** › `for index from 0 to 4`. Canvia la variable per una de nova anomenada `i` i el 4 per **3** (els 4 quadrats: 0, 1, 2 i 3).
3. Dins del `for`, calcula on aniria cada quadrat:
   - `set cx to` posX + (pecaX get value at i) + dx. Fes servir dos blocs **Math** › `+` un dins de l'altre, i **Arrays** › `get value at`.
   - `set cy to` posY + (pecaY get value at i) + dy.
4. Tres blocs **Logic** › `if … then`, cadascun amb **Functions** › `return false` a dins:
   - Surt pels costats: `cx < 0` **or** `cx > 9`.
   - Surt per dalt o per baix: `cy < 0` **or** `cy > 19`.
   - La casella ja està ocupada: `tauler get value at (cy × 10 + cx)` **>** 0.
5. Fora del `for`, al final de tot, `return true`. Si cap quadrat ha fallat, la peça hi cap.

El `return false` acaba la funció de seguida: n'hi ha prou que un sol quadrat no hi càpiga.

**Així ha de quedar:**

&#91;image: Funció potMoure\]

## Pas 3. Funció novaPeca: treu una peça a l'atzar

Aquesta funció tria una de les 7 peces, en llegeix la forma i el color i la posa a dalt del tauler. Si no hi cap, s'acaba la partida.

1. Crea la funció `novaPeca` (sense paràmetres).
2. `set tipus to` **Math** › `pick random 0 to 6`.
3. `set colorPeca to` **Text** › `parse to number` amb **Text** › `char from colors at tipus` a dins. Agafa la xifra número `tipus` del text `colors`.
4. `set pecaX to empty array` i `set pecaY to empty array`: comencem la peça de zero.
5. **Loops** › `for j from 0 to 3`. A dins:
   - `set n to tipus × 4 + j`. És la posició de la xifra dins de `formesX` i `formesY`: la peça 2 comença a la posició 8.
   - `pecaX add value (parse to number (char from formesX at n)) − 1 to end`.
   - `pecaY add value (parse to number (char from formesY at n)) − 1 to end`.
6. `set posX to 4` i `set posY to 1`: el centre de la peça nova, a dalt i al mig.
7. **Logic** › `if … then` amb **Logic** › `not` i `call potMoure 0 0` a dins. Dins de l'`if`, **Game** › `game over LOSE`.

El `− 1` de les dues llistes és el que converteix les xifres 0, 1, 2, 3 en −1, 0, 1, 2.

**Així ha de quedar:**

&#91;image: Funció novaPeca\]

## Pas 4. Dibuixa el tauler i la peça

Ara faràs dues funcions: una que pinta una sola casella i una altra que redibuixa tot el tauler. Després acabaràs `on start` i, per primera vegada, veuràs una peça.

**Funció pintarCasella**

1. Crea la funció `pintarCasella` amb tres paràmetres **Number**: `col`, `fil` i `color`.
2. A dins, **Advanced › Images** › `fill rectangle in pantalla at x … y … width … height … color`:
   - x = `col × 6` i y = `fil × 6` (cada casella fa 6 punts).
   - width **5** i height **5**: deixem 1 punt de separació entre caselles.
   - color = el paràmetre `color`.

**Funció dibuixar**

1. Crea la funció `dibuixar`.
2. **Advanced › Images** › `fill pantalla with` negre: esborra el dibuix anterior.
3. Dos **Loops** › `for` un dins de l'altre: `for fila from 0 to 19` i, a dins, `for columna from 0 to 9`. Dins del segon:
   - `set valor to tauler get value at (fila × 10 + columna)`.
   - `if valor > 0 then` → `call pintarCasella columna fila valor`.
4. Després dels dos `for` (fora d'ells), un altre `for k from 0 to 3` per pintar la peça que cau:
   - `set cx to posX + (pecaX get value at k)`.
   - `set cy to posY + (pecaY get value at k)`.
   - `call pintarCasella cx cy colorPeca`.

**Acaba on start:** al final d'`on start`, afegeix `call novaPeca` i, a sota, `call dibuixar`.

**Prova-ho:** prem ▶ diverses vegades amb ⟳. Cada cop ha de sortir una peça diferent, quieta, a dalt del tauler. Si una peça surt desfeta, revisa els textos `formesX` i `formesY` del pas 1.

**Així han de quedar:**

&#91;image: Funció pintarCasella\]

&#91;image: Funció dibuixar\]

## Pas 5. Fes caure la peça i fixa-la

Cada mig segon la peça baixa una casella. Quan ja no pot baixar més, es queda enganxada al tauler i en surt una de nova.

**Funció fixarPeca** (de moment, sense esborrar línies)

1. Crea la funció `fixarPeca`.
2. `for l from 0 to 3`. A dins:
   - `set cx to posX + (pecaX get value at l)`.
   - `set cy to posY + (pecaY get value at l)`.
   - **Arrays** › `tauler set value at (cy × 10 + cx) to colorPeca`. Ara aquella casella del tauler queda pintada per sempre.
3. Fora del `for`, `call novaPeca`.

**La gravetat**

1. **Game** › `on game update every 500 ms`, solt a l'espai de treball.
2. A dins, **Logic** › `if … then … else` amb `call potMoure 0 1` com a condició:
   - Si hi cap una casella més avall: `change posY by 1`.
   - Si no (**else**): `call fixarPeca`.
3. Fora de l'`if`, al final, `call dibuixar`.

**Prova-ho:** prem ▶. Les peces han de caure, quedar-se apilades a baix i sortir-ne de noves. Com que encara no les pots moure, s'apilaran al mig fins que arribin a dalt i surti **GAME OVER**.

**Així ha de quedar la gravetat:**

&#91;image: Bloc on game update every 500 ms\]

## Pas 6. Mou la peça amb la creu

Cada vegada que premis esquerra, dreta o avall, la peça es mou una casella, però només si hi cap.

Fes tres blocs **Controller** › `on … button pressed`, solts a l'espai de treball:

| Botó | Condició de l'`if` | Què fa si hi cap |
| --- | --- | --- |
| **left** | `call potMoure -1 0` | `change posX by -1` |
| **right** | `call potMoure 1 0` | `change posX by 1` |
| **down** | `call potMoure 0 1` | `change posY by 1` |

A tots tres, després de l'`if` (fora d'ell), posa `call dibuixar` perquè el canvi es vegi de seguida.

**Prova-ho:** mou les peces amb les fletxes. No han de poder sortir del tauler ni travessar les peces que ja hi ha.

**Així han de quedar:**

&#91;image: Blocs on left, on right i on down button pressed\]

## Pas 7. Gira la peça amb el botó A

Girar una peça un quart de volta és fàcil amb els desplaçaments: cada quadrat que era a (x, y) passa a (−y, x). Per exemple, el quadrat de la dreta (1, 0) passa a baix (0, 1).

**Funció girar**

1. Crea la funció `girar`.
2. `for m from 0 to 3`. A dins:
   - `set guarda to pecaX get value at m`. Guardem la x abans de perdre-la.
   - `pecaX set value at m to (0 − (pecaY get value at m))`. La nova x és −y.
   - `pecaY set value at m to guarda`. La nova y és la x antiga.

**El botó A**

1. **Controller** › `on A button pressed`.
2. A dins, `if tipus ≠ 3 then`. La peça 3 és el quadrat: si el giréssim, es mouria de lloc.
3. Dins d'aquest `if`:
   - `call girar`.
   - `if not (call potMoure 0 0) then` → tres vegades `call girar`. Si girada no hi cap, tres girs més la tornen a deixar com estava (4 quarts de volta = una volta sencera).
   - `call dibuixar`.

**Prova-ho:** prem **espai** o **Z** mentre cau una peça. Ha de girar. Al costat d'una paret o d'altres peces, si no hi cap, no ha de girar.

**Així han de quedar:**

&#91;image: Funció girar\]

&#91;image: Bloc on A button pressed\]

## Pas 8. Esborra les línies plenes i suma punts

Una fila és plena quan cap de les seves 10 caselles val 0. Llavors s'esborra, totes les files de sobre baixen una posició i guanyes 100 punts.

**Funció filaPlena**

1. Crea la funció `filaPlena` amb un paràmetre **Number**: `numFila`.
2. `for c from 0 to 9`. A dins: `if tauler get value at (numFila × 10 + c) = 0 then return false`.
3. Fora del `for`: `return true`.

**Funció esborrarLinies**

1. Crea la funció `esborrarLinies`.
2. `set linia to 19`: comencem per la fila de baix.
3. **Loops** › `while linia ≥ 0`. A dins, un `if … then … else` amb `call filaPlena linia`:
   - Si és plena:
     - `repeat 10 times` → **Arrays** › `tauler remove value at (linia × 10)`. Treu les 10 caselles d'aquella fila.
     - `repeat 10 times` → **Arrays** › `tauler insert 0 at beginning`. Afegeix una fila buida a dalt de tot, i així les de sobre baixen.
     - `change score by 100`.
   - Si no (**else**): `change linia by -1`. Passem a la fila de sobre.

Quan esborres una fila, no canvies `linia`: la fila que ha baixat a aquell lloc també pot ser plena.

**Acaba fixarPeca:** dins de `fixarPeca`, entre el `for` i `call novaPeca`, afegeix `call esborrarLinies`.

**Prova-ho:** omple una fila sencera. Ha de desaparèixer, les peces de sobre han de baixar i la puntuació ha de pujar 100.

**Així han de quedar:**

&#91;image: Funció filaPlena\]

&#91;image: Funció esborrarLinies\]

&#91;image: Funció fixarPeca acabada, amb call esborrarLinies\]

## Pas 9. Passa el joc a la RETRO

Fes-ho igual que amb el joc de naus. Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

A la consola, la creu mou la peça i el botó **A** la gira.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| No es veu el tauler negre | El `set taulerSprite to sprite …` ha de tenir la variable `pantalla` al lloc del dibuix. |
| La peça surt desfeta o estranya | Els textos `formesX` i `formesY` han de tenir exactament 28 xifres. Compara'ls amb la taula del pas 1. |
| Totes les peces són del mateix color | A `novaPeca`, `colorPeca` ha de llegir `char from colors at tipus`. |
| Les peces no cauen | `on game update every 500 ms` ha d'estar solt, no dins d'`on start`. |
| Les peces travessen el terra o altres peces | Revisa els tres `if` de `potMoure` i el `return true` del final (fora del `for`). |
| La peça no es veu fins que la mous | Falta `call dibuixar` al final d'`on start` o del bloc de la gravetat. |
| Les peces no es queden al tauler | A `fixarPeca`, la posició ha de ser `cy × 10 + cx` i el valor `colorPeca`. |
| El quadrat es mou quan el gires | Falta el `if tipus ≠ 3` al botó A. |
| Una peça girada queda dins d'una altra | Falten els tres `call girar` dins de l'`if not potMoure`. |
| Les files plenes no s'esborren | Falta `call esborrarLinies` a `fixarPeca`, o `filaPlena` no té el `return true` fora del `for`. |
| El joc es penja en esborrar una fila | A `esborrarLinies`, el `change linia by -1` ha d'anar dins de l'**else**. |
| S'esborra una fila però queda tot desplaçat | Els dos `repeat 10 times` han d'anar separats: primer els 10 `remove`, després els 10 `insert`. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat o falta una variable. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

Si acabes abans, tria'n un o més.

| Repte | Pista |
| --- | --- |
| Mantenir premut esquerra o dreta mou la peça sense parar | Als blocs `on left button pressed` i `on right button pressed`, canvia **pressed** per **repeated**. |
| El botó B deixa caure la peça de cop | `on B button pressed` → **Loops** › `while call potMoure 0 1` → `change posY by 1`. Després, `call dibuixar`. |
| Sona un so quan esborres una línia | **Music** › `play sound` a `esborrarLinies`, al costat de `change score by 100`. |
| Les peces tenen uns altres colors | Canvia les xifres del text `colors` (de 1 a 9). Evita el 15, que és negre com el fons del tauler. |
