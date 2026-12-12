# El ratolí golafre amb la RETRO Arcade · Manual de l'alumne

Dec 12, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** ets un ratolí amb molta gana dins d'un laberint ple de molles de formatge. Menja-te-les **totes** per guanyar. Però vigila: dues abelles volen per sobre del laberint i et persegueixen. Si una abella et pica, perds una vida i tots tornen a la sortida. Tens **3 vides**. És un joc inspirat en el clàssic Pac-Man.

&#91;image: Captura del joc El ratolí golafre: el ratolí, dues abelles i les molles del laberint\]

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Batalla aèria i Bombes al laberint (per saber fer un mapa de rajoles). |
| **Què aprendràs** | Repetir uns blocs per a cada casella del mapa amb un bucle, fer que un personatge en persegueixi un altre, fer que un personatge travessi parets i comptar vides. |

## Abans de començar

Faràs aquest joc en 6 passos. Prova'l cada vegada que el manual t'ho digui.

**Dues idees noves**

- **Bucle per a cada element d'una llista.** El laberint té 46 caselles de terra. En lloc de posar 46 molles una a una, demanaràs a MakeCode la llista de totes les caselles de terra i li diràs: *per a cada casella de la llista, posa-hi una molla*. Els blocs de dins del bucle es repeteixen una vegada per cada casella.
- **Seguir un altre personatge.** El bloc `follow` fa que un sprite vagi sempre cap a un altre. Les abelles seguiran el ratolí.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `El ratolí golafre`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `ratoli`, `abella1`, `abella2`, `molla`.

Al simulador: **fletxes** = creu.

## Pas 1. Dibuixa el laberint

1. Dins d'`on start`, posa **Scene** › `set tilemap to tilemap [ ]` i clica el quadre gris per obrir l'**editor de mapes**.
2. Canvia la mida del mapa a **11 × 9**.
3. Fes dues rajoles a **My Tiles**: un **mur** (blau, amb la vora més clara) i **terra** (tota negra).
4. Pinta el mapa com el de la imatge: tot el contorn i els blocs de dins de mur, i la resta de terra.
5. Amb l'eina de **parets**, pinta per sobre de **tots els murs**. Prem **Done**.

Així ha de quedar el mapa. Els personatges només indiquen on començaran: el ratolí a baix al mig i les abelles a les cantonades de dalt.

&#91;image: Mapa del laberint d'11 columnes i 9 files\]

Rajoles, d'esquerra a dreta: mur, terra, i terra amb una molla (la molla no és una rajola: la faràs al pas 2).

&#91;image: Rajoles: mur, terra i una molla\]

**Prova-ho:** prem ▶. Has de veure part del laberint al simulador.

## Pas 2. Omple el laberint de molles

1. Sota el bloc del mapa, posa **Loops** › `for element value of list`. Clica `value` i canvia el nom per `lloc`.
2. Al forat de la llista, posa **Scene** › `array of all [ ] locations` i tria la rajola de **terra**. Això és la llista de totes les caselles de terra.
3. Dins del bucle:
   - `set molla to sprite [ ] of kind Food`. Dibuixa una molla groga de 4 × 4 caselles.
   - **Scene** › `place molla on top of lloc`. Arrossega `lloc` des del bloc del bucle.

&#91;image: Bucle que posa una molla a cada casella de terra\]

**Prova-ho:** cada casella de terra ha de tenir una molla al mig, i cap mur.

## Pas 3. El ratolí que menja

1. A `on start`, sota el bucle (no a dins!): `set ratoli to sprite [ ] of kind Player`. Dibuixa un ratolí **petit**, d'unes 10 × 10 caselles.
2. **Controller** › `move ratoli with buttons` amb **vx 60** i **vy 60**, i **Scene** › `camera follow sprite ratoli`.
3. Crea una funció **Advanced › Functions › Make a Function…** que es digui `tornarAlPrincipi`. De moment, a dins només hi poses `place ratoli on top of tilemap col 5 row 7`.
4. Al final d'`on start`, posa `call tornarAlPrincipi`.
5. **Sprites** › `on sprite of kind Player overlaps otherSprite of kind Food`. A dins:
   - `destroy otherSprite`: la molla desapareix.
   - **Info** › `change score by 1`.
   - `if (length of array (array of sprites of kind Food)) = 0 then` → **Game** › `game over WIN`. Vol dir: si ja no queda cap molla, guanyes. `length of array` és a **Arrays** i `array of sprites of kind` a **Sprites**.

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Food\]

**Prova-ho:** el ratolí surt a baix al mig, no travessa els murs i es menja les molles. Cada molla suma 1 punt. Si te les menges totes (46), guanyes.

## Pas 4. Les abelles

1. A `on start`, **abans** de `call tornarAlPrincipi`, posa `set abella1 to sprite [ ] of kind Enemy`. Dibuixa una abella d'unes 12 × 10 caselles.
2. **Sprites** › `set mySprite stay in screen ON`, amb `abella1`, i al desplegable tria **ghost through walls**. Les abelles volen: passen per sobre dels murs.
3. **Sprites** › `set myEnemy follow mySprite`: posa `abella1` i `ratoli`. Clica el ⊕ i posa la velocitat a **25**.
4. Repeteix-ho per a `abella2`, amb un altre color i velocitat **20**.
5. A la funció `tornarAlPrincipi`, afegeix `place abella1 on top of tilemap col 1 row 1` i `place abella2 on top of tilemap col 9 row 1`.

&#91;image: Funció tornarAlPrincipi\]

**Compte amb l'ordre.** `call tornarAlPrincipi` ha d'anar després de crear les dues abelles. Si la crides abans, la funció intenta moure unes abelles que encara no existeixen i el joc falla.

Així queda `on start` sencer, amb els blocs del pas 5 inclosos:

&#91;image: Bloc on start complet\]

**Prova-ho:** les abelles surten de les cantonades de dalt, volen per sobre dels murs i van cap al ratolí. Ell es pot escapar perquè és més ràpid. Si una abella el toca, de moment no passa res.

## Pas 5. Les picades i les vides

1. Al final d'`on start`, afegeix **Info** › `set score to 0` i `set life to 3`. A dalt de la pantalla apareixeran tres cors.
2. **Sprites** › `on sprite of kind Player overlaps otherSprite of kind Enemy`. A dins:
   - **Info** › `change life by -1`.
   - `call tornarAlPrincipi`: el ratolí i les abelles tornen al lloc on han començat.

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Enemy\]

No cal programar el final de la partida: quan les vides arriben a 0, MakeCode fa sol el `game over`.

**Prova-ho:** deixa que una abella et toqui. Has de perdre un cor i tots han de tornar a la sortida. Les molles que t'has menjat no tornen. Amb 0 cors, s'acaba la partida.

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
| El ratolí travessa els murs | A l'editor de mapes, marca tots els murs amb l'eina de **parets**. |
| El ratolí s'encalla a les cantonades | Fes el dibuix del ratolí més petit (unes 10 × 10 caselles). |
| Hi ha molles dins dels murs, o cap molla | A `array of all [ ] locations` has de triar la rajola de **terra**. |
| Només hi ha una molla | El bloc `place molla on top of lloc` ha d'anar **dins** del bucle. |
| Les molles es mouen amb el ratolí o surten totes al mateix lloc | A `place molla on top of`, ha de posar `lloc`, no una altra casella. |
| El ratolí surt dins d'un mur | A `tornarAlPrincipi`: columna 5, fila 7. |
| El joc s'atura amb un error en començar | `call tornarAlPrincipi` ha d'anar després de crear el ratolí i les abelles. |
| Les abelles s'encallen als murs | Falta `ghost through walls ON` a cada abella. |
| Les abelles no es mouen | Revisa el bloc `follow` i la velocitat (clica el ⊕). |
| Una picada treu totes les vides | Falta `call tornarAlPrincipi` al bloc de les abelles: sense ell, l'abella continua tocant el ratolí. |
| Et menges totes les molles però no guanyes | Revisa l'`if`: el tipus ha de ser **Food** i el número **0**. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| Una tercera abella | Una `abella3` amb velocitat 15, que surti d'una altra cantonada. No t'oblidis d'afegir-la a `tornarAlPrincipi`. |
| So en menjar | **Music** › `play sound … in background` dins del bloc de les molles. |
| Les abelles van més ràpid quan queden poques molles | Dins del bloc de les molles: `if score = 30` → torna a posar el `follow` de cada abella amb velocitat 35. |
| Un formatge gros | Posa un sprite d'un tipus nou, `Formatge`, en una casella. Quan el ratolí el toca, les abelles s'aturen 5 segons (`follow` amb velocitat 0, **Loops** › `pause 5000` i torna-les a posar en marxa). |
| Un segon laberint | Quan no queden molles, en lloc de `game over WIN`, canvia el mapa amb `set tilemap to`, torna a fer el bucle de les molles i `call tornarAlPrincipi`. |
