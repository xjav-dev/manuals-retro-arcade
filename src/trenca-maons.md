# Trenca-maons amb la RETRO Arcade · Manual de l'alumne

Dec 13, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** mou la pala amb la creu i fes rebotar la pilota per trencar tots els maons de la paret. Cada maó val 1 punt. Si la pilota cau per sota de la pala, perds una vida. Tens **3 vides** i **3 nivells**: a cada nivell la paret té una fila més i la pilota va més ràpid. És un joc inspirat en el clàssic joc de trencar maons.

&#91;image: Captura del joc Trenca-maons: la pala, la pilota i dues files de maons\]

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Batalla aèria i Duel de pales (per saber fer rebotar una pilota amb el valor absolut). |
| **Què aprendràs** | Construir una paret amb un bucle dins d'un altre bucle, crear tipus de sprites nous, pintar imatges des del programa i passar de nivell. |

## Abans de començar

Faràs aquest joc en 7 passos. Prova'l cada vegada que el manual t'ho digui.

**Dues idees noves**

- **Un bucle dins d'un altre bucle.** La paret té files i columnes. El bucle de fora passa per cada **fila**, i el de dins posa els 10 maons d'aquella fila. Amb només tres blocs al mig, fas 20, 30 o 40 maons.
- **Tipus de sprites propis.** A més de `Player` o `Enemy`, pots inventar tipus nous. En aquest joc en faràs dos: `Pilota` i `Mao`. Així MakeCode sap si la pilota ha tocat la pala o un maó.

**Recorda com rebota la pilota.** Com a Duel de pales, `vx` és la velocitat cap als costats i `vy`, amunt i avall. Si `vy` és negativa, la pilota puja. El bloc `absolute of` treu el signe menys: `absolute of vx` sempre és positiu (cap a la dreta) i `0 - absolute of vx` sempre és negatiu (cap a l'esquerra).

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Trenca-maons`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `pala`, `pilota`, `mao`, `nivell`, `velocitat`.
4. Els tipus nous es fan des de qualsevol bloc que tingui `of kind`: obre el desplegable, tria **Add a new kind…** i escriu `Pilota`. Fes el mateix amb `Mao`.

Al simulador: **fletxes** = creu.

## Pas 1. La pala i la pilota

Dins d'`on start`, posa:

1. **Scene** › `set background color to` i tria el **negre**.
2. `set pala to sprite [ ] of kind Player`. Dibuixa una barra blau clar de **24 × 4** caselles.
3. `set pala position to x 80 y 112`, `set pala stay in screen ON` i **Controller** › `move pala with buttons`. Clica el ⊕ i posa **vx 100** i **vy 0**: la pala només anirà a esquerra i dreta.
4. `set pilota to sprite [ ] of kind Pilota`. Dibuixa una pilota blanca de **4 × 4**.
5. `set nivell to 1`, `set velocitat to 60`, **Info** › `set score to 0` i `set life to 3`.

Així queda `on start` quan acabis el joc. Els dos `call` del final els afegiràs als passos 2 i 4.

&#91;image: Bloc on start complet\]

**Prova-ho:** la pala es mou només cap als costats i no surt de la pantalla. La pilota és quieta al mig.

## Pas 2. Treu la pilota i fes-la rebotar

1. Crea una funció a **Advanced › Functions › Make a Function…** que es digui `treure`. A dins:
   - `set pilota position to x (pala x) y 100`: la pilota surt just a sobre de la pala.
   - `set pilota vx to pick random -30 to 30`: surt una mica torta, cada vegada diferent.
   - `set pilota vy to 0 - velocitat`: negativa, cap amunt.

&#91;image: Funció treure\]

2. Al final d'`on start`, posa `call treure`.
3. Posa **Game** › `on game update` amb quatre `if`:

| Si… | Llavors… | Per què |
| --- | --- | --- |
| `pilota left < 0` | `set pilota vx to absolute of (pilota vx)` | Toca la paret esquerra: va cap a la dreta. |
| `pilota right > 160` | `set pilota vx to 0 - absolute of (pilota vx)` | Toca la paret dreta: va cap a l'esquerra. |
| `pilota top < 0` | `set pilota vy to velocitat` | Toca el sostre: baixa. |
| `pilota top > 120` | `change life by -1` i `call treure` | Ha caigut per sota: perds un cor i tornes a treure. |

&#91;image: Bloc on game update amb els rebots a les parets\]

**Prova-ho:** la pilota puja, rebota a les parets i al sostre i cau. Quan surt per baix, perds un cor i torna a sortir des de la pala. Amb 0 cors, s'acaba la partida.

## Pas 3. Rebota a la pala

Posa **Sprites** › `on sprite of kind Pilota overlaps otherSprite of kind Player`. A dins:

1. `set sprite bottom to (otherSprite top)`. Col·loca la pilota just a sobre de la pala, perquè no s'hi quedi enganxada.
2. `set sprite vy to 0 - velocitat`. Torna amunt.
3. `set sprite vx to (sprite x - otherSprite x) × 4`. Si la pilota toca la pala pel costat dret, surt cap a la dreta; si toca pel mig, surt recta.

&#91;image: Bloc on sprite of kind Pilota overlaps otherSprite of kind Player\]

**Prova-ho:** torna la pilota amb la pala. Prova de tocar-la amb una punta de la pala: ha de sortir cap a aquell costat.

## Pas 4. Construeix la paret

Crea una funció nova que es digui `construirMur`. A dins:

1. **Loops** › `for index from 0 to 4`. Clica `index`, tria **Rename variable** i posa-li `fila`. En lloc del 4, posa la variable `nivell`. Al nivell 1 hi haurà les files 0 i 1: dues files.
2. A dins, un altre `for`, amb la variable `columna`, **from 0 to 9**: deu maons per fila.
3. Dins del segon bucle:
   - `set mao to sprite [ ] of kind Mao`. En lloc de dibuixar, posa-hi **Advanced › Images** › `create image width 14 height 6`: un rectangle buit.
   - **Images** › `fill [picture] with [color]`. A la imatge, posa **Sprites** › `mao image`, i al color, `2 + fila`. Així cada fila té un color: 2 vermell, 3 rosa, 4 taronja i 5 groc.
   - `set mao position to x (columna × 16 + 8) y (fila × 8 + 20)`. Cada maó fa 14 píxels d'ample i el següent comença 16 més enllà: queda un espai de 2 entre maó i maó.

&#91;image: Funció construirMur\]

4. A `on start`, posa `call construirMur` **abans** de `call treure`.

**Prova-ho:** has de veure dues files de 10 maons, una vermella i una rosa. La pilota encara els travessa: ho arreglaràs al pas 5.

## Pas 5. Trenca els maons

Posa `on sprite of kind Pilota overlaps otherSprite of kind Mao`. A dins:

1. `destroy otherSprite`: el maó desapareix.
2. `if (sprite y > otherSprite y) then … else …`:
   - a **then** (la pilota és per sota del maó): `set sprite vy to velocitat`, i baixa.
   - a **else** (és per sobre): `set sprite vy to 0 - velocitat`, i puja.
3. `change score by 1`.

&#91;image: Bloc on sprite of kind Pilota overlaps otherSprite of kind Mao\]

**Per què l'if?** De vegades la pilota toca dos maons alhora. Si només canviessis el signe de `vy`, el canviaries dues vegades i la pilota continuaria recta. Amb l'`if`, sempre rebota cap al costat bo.

**Prova-ho:** cada maó que toques desapareix, suma 1 punt i fa rebotar la pilota.

## Pas 6. Passa de nivell

Al final del bloc dels maons, afegeix:

1. `if (length of array (array of sprites of kind Mao)) = 0 then`: ja no queda cap maó. `length of array` és a **Arrays** i `array of sprites of kind` a **Sprites**.
2. A dins, un altre `if nivell = 3 then … else …`:
   - a **then**: **Game** › `game over WIN`. Has superat els tres nivells.
   - a **else**: `change nivell by 1`, `change velocitat by 10`, `call construirMur`, `call treure` i **Sprites** › `pala say (join "Nivell " nivell) for 1500 ms`.

&#91;image: Bloc dels maons acabat, amb el canvi de nivell\]

**Prova-ho:** quan trenques els 20 maons, apareix una paret de 3 files, la pilota torna a la pala, va una mica més ràpid i la pala diu «Nivell 2». Després del nivell 3, que té 4 files, guanyes. Si ho trenques tot, tens 90 punts.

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
| La pala puja i baixa | A `move pala with buttons`, **vy** ha de ser 0. |
| La pilota no es mou | Falta `call treure` al final d'`on start`. |
| La pilota surt de la pantalla pels costats | Revisa els dos primers `if` del bloc `on game update`: `left < 0` i `right > 160`. |
| La pilota tremola enganxada a una paret | Fes servir `absolute of`, com a la taula del pas 2, i no només el canvi de signe. |
| La pilota travessa la pala | Al bloc de la pala, el segon tipus ha de ser **Player**, i la pala, de tipus Player. |
| La pilota s'enganxa a la pala | Falta `set sprite bottom to otherSprite top`. |
| Només hi ha una fila o un sol maó | El segon `for` ha d'anar **dins** del primer, i els tres blocs del maó, dins del segon. |
| Tots els maons són al mateix lloc | A la posició, fes servir les variables `columna` i `fila`, no números. |
| Els maons no tenen color | Falta el bloc `fill mao image with 2 + fila`. |
| La pilota travessa els maons | Al bloc dels maons, el segon tipus ha de ser **Mao**, i els maons, de tipus Mao. |
| No passa de nivell | Revisa l'`if`: `array of sprites of kind` **Mao** i el número **0**. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| So en trencar un maó | **Music** › `play sound … in background` dins del bloc dels maons. |
| Més nivells | Canvia el 3 de `if nivell = 3` per un 5. Hi haurà parets de fins a 6 files. |
| Els maons valen més als nivells alts | En lloc de `change score by 1`, posa `change score by nivell`. |
| Una vida extra | Quan passes de nivell, afegeix `change life by 1`. |
| Pala més petita | Al nivell 3, canvia el dibuix de la pala per un de 16 caselles amb **Sprites** › `set pala image to`. |
