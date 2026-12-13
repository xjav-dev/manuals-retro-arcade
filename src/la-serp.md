# La serp amb la RETRO Arcade · Manual de l'alumne

Dec 13, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** guies una serp verda per la pantalla. Cada poma que et menges et dona 1 punt i fa la serp un tros més llarga. Si toques la vora de la pantalla o et mossegues la cua, s'acaba la partida. Quants punts pots fer? És un joc inspirat en el clàssic joc de la serp dels primers telèfons mòbils.

&#91;image: Captura del joc La serp: una serp verda llarga i una poma\]

| Dificultat | ★★★ Difícil |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Batalla aèria i El ratolí golafre (per saber fer un bucle per a cada element d'una llista). |
| **Què aprendràs** | Guardar el cos de la serp en una llista de sprites, afegir i treure elements d'una llista, moure un personatge a salts de casella en casella i comprovar xocs amb un bucle. |

## Abans de començar

Faràs aquest joc en 6 passos. Prova'l cada vegada que el manual t'ho digui.

**Tres idees noves**

- **La serp és una llista.** Cada tros del cos és un sprite verd de 8 × 8 píxels. La llista `cos` els guarda en ordre: el primer (posició **0**) és el cap i l'últim és la cua.
- **La serp es mou a salts.** No llisca com la nau de Batalla aèria: cada 150 mil·lisegons fa un salt d'una casella. I no cal moure tots els trossos! N'hi ha prou de posar un **cap nou** al davant i **treure la cua** del final. Sembla que tota la serp hagi avançat.
- **La direcció són dos números.** `dx` diu si va cap a la dreta (1) o cap a l'esquerra (-1). `dy` diu si va avall (1) o amunt (-1). Quan un val 1 o -1, l'altre val 0.

**La pantalla és una graella.** La pantalla fa 160 × 120 píxels. Si la partim en caselles de 8, hi ha 20 columnes i 15 files. El centre d'una casella sempre és un múltiple de 8 més 4: 4, 12, 20, 28… Per això veuràs tants `× 8` i `+ 4` als blocs.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `La serp`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `cos`, `cap`, `cua`, `poma`, `dx`, `dy`, `novaDx`, `novaDy`, `nouX`, `nouY`.

Al simulador: **fletxes** = creu.

## Pas 1. La serp de tres trossos

1. Dins d'`on start`, posa **Scene** › `set background color to` i tria el **negre**.
2. Posa `set dx to 1`, `set dy to 0`, `set novaDx to 1` i `set novaDy to 0`. La serp començarà anant cap a la dreta.
3. Posa `set cos to` i, al forat, **Advanced › Arrays** › `empty array`. Ara `cos` és una llista buida.
4. Posa **Loops** › `for index from 0 to 2`. A dins:
   - `set cap to sprite [ ] of kind Player`. Dibuixa un quadrat verd de **8 × 8** caselles. Si vols, deixa buides les quatre cantonades.
   - **Sprites** › `set cap position to x … y 60`. A la x hi poses `84 - index × 8` (dos blocs de **Math**). Per a index 0, 1 i 2 dona 84, 76 i 68: tres trossos l'un al costat de l'altre.
   - **Arrays** › `cos add value cap to end`. Cada tros nou va al final de la llista.

Així ha de quedar `on start`. Els tres últims blocs (la poma) els afegiràs al pas 2.

&#91;image: Bloc on start complet\]

**Prova-ho:** prem ▶. Has de veure tres quadrats verds enganxats al mig de la pantalla, sobre fons negre.

## Pas 2. La poma

1. Crea una funció a **Advanced › Functions › Make a Function…** i posa-li el nom `mourePoma`.
2. A dins, posa `set poma position to x … y …`:
   - a la x: `pick random 0 to 19` × 8 + 4
   - a la y: `pick random 0 to 14` × 8 + 4

   Així la poma surt en una casella a l'atzar, sempre al centre, igual que els trossos de la serp.

&#91;image: Funció mourePoma\]

3. A `on start`, **sota** el bucle (no a dins!), posa:
   - `set poma to sprite [ ] of kind Food`. Dibuixa una poma vermella de 8 × 8.
   - `call mourePoma`.
   - **Info** › `set score to 0`.

**Prova-ho:** prem ▶ unes quantes vegades. La poma ha de sortir cada vegada en un lloc diferent.

## Pas 3. Fes moure la serp

Crea una funció nova que es digui `moure`. Fa un salt de la serp.

**Primer, calcula on anirà el cap.** Dins de `moure`, posa:

1. `set dx to novaDx` i `set dy to novaDy`. Ara no fan res: els entendràs al pas 4.
2. `set nouX to` … la x del cap més `dx × 8`. La x del cap es fa amb **Sprites** › `mySprite x`, i a dins hi poses **Arrays** › `cos get value at 0` (el primer de la llista, que és el cap).
3. `set nouY to` … el mateix amb la **y** i `dy × 8`.

&#91;image: Inici de la funció moure: on anirà el cap\]

**Després, posa el cap nou i treu la cua.** Continua a sota, dins de `moure`:

1. `set cap to sprite [ ] of kind Player`, amb el mateix quadrat verd. Pots fer clic dret al bloc d'`on start` i triar **Duplicate**.
2. `set cap position to x nouX y nouY`.
3. **Arrays** › `cos insert at 0 value cap`. El cap nou passa a ser el primer de la llista.
4. **Logic** › `if … then … else`. La condició és `nouX = poma x` **and** `nouY = poma y`: el cap és damunt de la poma.
   - A **then** (s'ha menjat la poma): `change score by 1` i `call mourePoma`. No treus la cua, i per això la serp creix un tros.
   - A **else** (no ha menjat): `set cua to` **Arrays** › `get and remove last value from cos`, i després **Sprites** › `destroy cua`. La serp té la mateixa llargada que abans.

&#91;image: Final de la funció moure: cap nou, menjar o treure la cua\]

5. Fora de la funció, posa **Game** › `on game update every 150 ms` i, a dins, `call moure`.

&#91;image: Bloc on game update every 150 ms\]

**Prova-ho:** la serp avança cap a la dreta, casella a casella. Si passa per damunt de la poma, se la menja, suma un punt i es fa un tros més llarga. Quan arriba a la vora, surt de la pantalla: ho arreglaràs al pas 5.

## Pas 4. Gira amb la creu

1. Posa **Controller** › `on up button pressed`. A dins: `if dy = 0 then` → `set novaDx to 0` i `set novaDy to -1`.

&#91;image: Bloc on up button pressed\]

2. Fes els altres tres botons. Pots duplicar el bloc i canviar-ne els valors:

| Botó | Condició de l'if | novaDx | novaDy |
| --- | --- | --- | --- |
| up | dy = 0 | 0 | -1 |
| down | dy = 0 | 0 | 1 |
| left | dx = 0 | -1 | 0 |
| right | dx = 0 | 1 | 0 |

**Per què cal l'if?** Una serp que va cap a la dreta no pot girar de cop cap a l'esquerra: es mossegaria a si mateixa. Només pot girar amunt o avall. L'`if` només deixa girar cap als costats.

**Per què novaDx i no dx?** Si prems dues fletxes molt de pressa entre dos salts, la serp podria fer mitja volta. Per això els botons només guarden la direcció **nova**, i `moure` la fa servir al principi de cada salt. Així la serp gira com a molt una vegada per salt.

**Prova-ho:** gira amb les quatre fletxes. Prova de girar cap enrere: no ha de passar res.

## Pas 5. Xocar amb la vora i amb la cua

Dins de `moure`, **entre** `set nouY` i `set cap to sprite`, afegeix dos blocs. Han d'anar abans de posar el cap nou: si no, el cap xocaria amb ell mateix.

1. `if … then` → **Game** › `game over` (LOSE). La condició és `nouX < 0` **or** `nouX > 160` **or** `nouY < 0` **or** `nouY > 120`: el cap nou sortiria de la pantalla. Necessites tres blocs `or` de **Logic**, l'un dins de l'altre.
2. **Loops** › `for element value of list`. Canvia `value` per `tros` i posa-hi la llista `cos`. A dins: `if tros x = nouX and tros y = nouY then` → `game over`. Vol dir: si algun tros del cos ja és a la casella on va el cap, la serp s'ha mossegat.

&#91;image: Blocs de xoc amb la vora i amb el cos\]

Així queda la funció `moure` sencera:

&#91;image: Funció moure sencera\]

**Prova-ho:** porta la serp contra una vora: s'ha d'acabar la partida. Torna a començar, menja't unes quantes pomes i fes una volta tancada fins a tocar-te el cos: també s'ha d'acabar.

## Pas 6. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| La serp no es mou | Falta `on game update every 150 ms` amb `call moure` a dins. |
| La serp s'allarga sense parar | A l'**else** hi ha d'haver `set cua to get and remove last value from cos` i `destroy cua`. |
| La serp passa per la poma però no se la menja | A `mourePoma` ha de ser `× 8 + 4`, i la serp ha de començar a x 84 i y 60. Si no, el cap i la poma mai no coincideixen. |
| Els trossos queden separats o un damunt de l'altre | El dibuix del tros ha de fer 8 × 8, i a `nouX` i `nouY` has de multiplicar per **8**. |
| La partida s'acaba només començar | Els dos blocs de xoc del pas 5 han d'anar **abans** de `set cap to sprite`. |
| La partida s'acaba quan la serp toca la vora per dins | Revisa la condició: ha de ser `> 160` i `> 120`, i `< 0`. |
| En girar molt de pressa fa mitja volta i perds | Als botons has de canviar `novaDx` i `novaDy`, no `dx` i `dy`. |
| La serp pot girar cap enrere | Amunt i avall miren `dy = 0`. Esquerra i dreta miren `dx = 0`. |
| Error a `cos get value at 0` | La llista `cos` s'ha de crear a `on start` abans del bucle. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| So en menjar | **Music** › `play sound … in background` a la part **then** de l'`if` de la poma. |
| Una serp més llarga al principi | Canvia el `2` del bucle d'`on start` per un número més gran. |
| Cada vegada més ràpida | Substitueix l'interval per **Loops** › `forever` amb `call moure` i `pause velocitat`. Crea la variable `velocitat` amb 150 i, cada vegada que mengis, fes `change velocitat by -5`. |
| Sense vores | En lloc de `game over` quan surts per la dreta, fes `set nouX to 4`; per l'esquerra, `set nouX to 156`. Fes el mateix amb la y (4 i 116). |
| Una poma d'or | Un segon sprite d'un tipus nou que val 3 punts i que surt cada 10 segons en una casella a l'atzar. |
