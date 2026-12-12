# Duel de pales amb la RETRO Arcade · Manual de l'alumne

Dec 12, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** és un joc per a **dues persones amb una sola consola**. Cadascú mou una pala per tornar la pilota a l'altre costat. Si la pilota passa per darrere de la pala del teu rival, guanyes un punt. El primer que arriba a **5 punts** guanya. Cada cop que una pala toca la pilota, la pilota va una mica més ràpid. És un joc inspirat en el clàssic Pong.

&#91;image: Captura del joc Duel de pales: la pala blava, la pala vermella i la pilota\]

| Jugador | Pala | Com la mou |
| --- | --- | --- |
| **Jugador 1** | Blava, a l'esquerra | Creu: **amunt** i **avall** |
| **Jugador 2** | Vermella, a la dreta | Botó **A** = amunt, botó **B** = avall |

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet Batalla aèria. |
| **Què aprendràs** | Fer que dues persones juguin amb la mateixa consola, fer rebotar una pilota canviant-ne la velocitat, fer servir el valor absolut i portar el marcador de dos jugadors. |

## Abans de començar

Faràs aquest joc en 7 passos. Prova'l cada vegada que el manual t'ho digui.

**Com es juga a dues persones.** Poseu-vos un al costat de l'altre amb la consola al mig. El jugador 1 fa servir la creu, que és a l'esquerra de la consola, i el jugador 2 els botons A i B, que són a la dreta. Les dues pales es mouen només amunt i avall.

**Al simulador** (amb el teclat de l'ordinador):

| Jugador | Amunt | Avall |
| --- | --- | --- |
| Jugador 1 | Fletxa ↑ | Fletxa ↓ |
| Jugador 2 | **Espai** (botó A) | **Enter** (botó B) |

Passa el ratolí per sobre del simulador perquè reaccioni a les tecles. També pots clicar els botons dibuixats a la consola del simulador.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Duel de pales`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `pala1`, `pala2`, `pilota`, `velocitat`.

**Una idea nova: el valor absolut.** El valor absolut d'un número és el mateix número sense el signe menys: el valor absolut de −50 és 50, i el de 50 també és 50. El faràs servir per decidir cap a on ha d'anar la pilota quan rebota. El bloc és a **Math** › `absolute of`.

## Pas 1. Les dues pales

Dins d'`on start`, posa:

1. **Scene** › `set background color to` i tria el **negre**.
2. **Sprites** › `set mySprite to sprite [ ] of kind Player`. Canvia la variable per `pala1` i dibuixa una pala **blava** de 4 caselles d'ample i 24 d'alt.
3. **Sprites** › `set pala1 position to x 6 y 60`: a l'esquerra de la pantalla.
4. **Sprites** › `set pala1 stay in screen ON`: així no sortirà per dalt ni per baix.
5. **Controller** › `move pala1 with buttons`. Clica el ⊕ i posa **vx 0** i **vy 100**. Amb vx 0, la pala no es mou de costat.
6. Repeteix els passos 2 a 4 per a `pala2`: dibuixa-la **vermella**, de la mateixa mida, i posa-la a **x 154**, y 60, a la dreta. A la pala 2 **no** li posis `move with buttons`.

**Prova-ho:** amb les fletxes ↑ i ↓ la pala blava ha de pujar i baixar sense sortir de la pantalla. La vermella, de moment, no es mou.

## Pas 2. La pala del jugador 2

El bloc `move with buttons` només funciona amb la creu. Per moure la pala vermella amb A i B, ho has de programar tu: mentre A està apretat, la pala puja; mentre B està apretat, baixa; si no n'hi ha cap d'apretat, s'atura.

1. **Game** › `on game update`. El que hi ha a dins es repeteix moltes vegades per segon.
2. A dins, **Logic** › `if … then … else`. Clica el ⊕ per afegir un `else if`.
3. Condicions: **Controller** › `is A button pressed` a l'`if` i `is B button pressed` a l'`else if`.
4. A cada branca, **Sprites** › `set pala2 vy (velocity y) to`: **−100** per a A (amunt), **100** per a B (avall) i **0** a l'`else` (quieta).

&#91;image: Bloc on game update que mou la pala 2 amb els botons A i B\]

**Per què no `on A button pressed`?** Aquell bloc només s'executa una vegada, en el moment de prémer. Nosaltres volem que la pala es mogui *tota l'estona* que el botó està apretat.

**Prova-ho:** amb espai la pala vermella puja i amb Enter baixa. Quan deixes anar la tecla, s'atura.

## Pas 3. La pilota

1. A `on start`, afegeix `set pilota to sprite [ ] of kind …`. Dibuixa una pilota blanca de 4 × 4 caselles i, al tipus, tria **Add a new kind…** i escriu `Pilota`.
2. Crea una funció: **Advanced › Functions › Make a Function…**. Posa-li el nom `servir` i afegeix un paràmetre **Number** que es digui `cap`.
3. Dins de la funció:
   - `set pilota position to x 80 y 60`: la pilota torna al mig.
   - `set pilota vx (velocity x) to (cap × 50)`. El bloc de multiplicar és a **Math**.
   - `set pilota vy (velocity y) to (pick random -30 to 30)`: cada servei surt amb una inclinació diferent.
4. Al final d'`on start`, posa **Functions** › `call servir` amb el número **1**.

El paràmetre `cap` diu cap a on surt la pilota: amb **1** va cap a la dreta (vx = 50) i amb **−1** va cap a l'esquerra (vx = −50).

&#91;image: Funció servir\]

Així quedarà `on start` quan acabis el pas 6. Els dos blocs `set player … score` els afegiràs al pas 6.

&#91;image: Bloc on start complet\]

**Prova-ho:** la pilota surt del mig cap a la dreta i s'escapa per la pantalla. És normal: encara no rebota enlloc.

## Pas 4. Rebota a dalt i a baix

La pilota ha de rebotar contra la part de dalt i la de baix de la pantalla, però no contra els costats: pels costats s'han de poder marcar punts.

1. Afegeix un altre **Game** › `on game update`.
2. Primer `if`: `pilota top < 0` (ha tocat a dalt) → `set pilota vy to (absolute of pilota vy)`. Un número positiu fa que baixi.
3. Segon `if`: `pilota bottom > 120` (ha tocat a baix) → `set pilota vy to (0 − absolute of pilota vy)`. Un número negatiu fa que pugi.

Els blocs `pilota top` i `pilota bottom` són a **Sprites**: és el bloc `mySprite x`, canviant **x** per **top** o **bottom**.

&#91;image: Bloc on game update que fa rebotar la pilota a dalt i a baix\]

**Per què el valor absolut i no canviar el signe?** Si només canvies el signe de vy, la pilota que encara toca la vora el pot tornar a canviar al cop següent, i es queda enganxada tremolant. Amb el valor absolut, a dalt sempre surt cap avall i a baix sempre surt cap amunt.

**Prova-ho:** la pilota rebota a dalt i a baix, però encara travessa les pales i s'escapa pels costats.

## Pas 5. Rebota a les pales

1. **Sprites** › `on sprite of kind Pilota overlaps otherSprite of kind Player`. Les dues pales són del tipus Player, així que aquest bloc serveix per a totes dues.
2. `set velocitat to (min of (absolute of sprite vx + 5) and 150)`. Cada cop que toca una pala, la pilota va 5 punts més ràpid, fins a un màxim de 150. El bloc `min of` és a **Math**.
3. Un `if sprite x < 80 then … else`, per saber quina pala ha tocat:
   - **Pala esquerra** (x < 80): `set sprite left to otherSprite right` (treu la pilota de dins la pala) i `set sprite vx to velocitat` (cap a la dreta).
   - **Pala dreta** (else): `set sprite right to otherSprite left` i `set sprite vx to (0 − velocitat)` (cap a l'esquerra).
4. Al final, fora de l'`if`: `set sprite vy to ((sprite y − otherSprite y) × 5)`.

&#91;image: Bloc on sprite of kind Pilota overlaps otherSprite of kind Player\]

L'últim bloc fa que el lloc on toques la pilota importi: si la toques amb la part de dalt de la pala, surt cap amunt; amb el mig, surt recta; amb la part de baix, surt cap avall.

**Prova-ho:** juga amb un company o fes servir les dues mans. La pilota ha de rebotar a les dues pales i anar cada vegada més ràpid.

## Pas 6. Punts i guanyador

1. A `on start`, abans de `call servir`, afegeix **Info** › `set player 1 score to 0` i `set player 2 score to 0`. Són a la part **Multiplayer**, al final de la categoria Info; canvia el número del jugador al desplegable. Apareixeran els dos marcadors a dalt de la pantalla.
2. Afegeix un tercer **Game** › `on game update` amb dos `if`:
   - `if pilota right < 0` (ha sortit per l'esquerra: punt per al jugador 2): `change player 2 score by 1`. Dins d'un altre `if player 2 score = 5`: **Game** › `use message "GUANYA EL JUGADOR 2!" for WIN` i `game over WIN`. Al final de l'`if` gran, `call servir -1`.
   - `if pilota left > 160` (ha sortit per la dreta: punt per al jugador 1): el mateix per al jugador 1, i `call servir 1`.

&#91;image: Bloc on game update que compta els punts i decideix qui guanya\]

Després d'un punt, la pilota torna al mig i surt cap al jugador que l'ha deixat passar, perquè tingui l'oportunitat de tornar-la.

**Prova-ho:** deixa passar la pilota per cada costat. El marcador del rival ha de pujar 1 i la pilota ha de tornar al mig. Quan un jugador arriba a 5, surt el missatge amb el guanyador.

## Pas 7. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

Ara poseu la consola entre tots dos i jugueu: el de l'esquerra amb la creu, el de la dreta amb A i B.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| La pala blava també es mou de costat | A `move pala1 with buttons`, vx ha de ser **0**. |
| La pala vermella no es mou | Al pas 2, revisa que les condicions siguin **A** i **B** i que la variable sigui `pala2`. |
| La pala vermella va al revés | A (amunt) ha de ser **−100** i B (avall) **100**. |
| La pala vermella no s'atura | Falta l'`else` amb `vy to 0`. |
| Les pales surten de la pantalla | Falta `stay in screen ON`. |
| La pilota no es mou | Revisa `call servir 1` al final d'`on start`, i que a `servir` hi hagi `cap × 50`. |
| La pilota s'enganxa i tremola a dalt o a baix | Al pas 4, falta el bloc `absolute of`. |
| La pilota travessa les pales | El bloc del pas 5 ha de ser del tipus **Pilota** amb **Player**, i la pilota ha de ser del tipus Pilota. |
| La pilota s'enganxa a una pala | Falten els blocs `set sprite left to otherSprite right` i `set sprite right to otherSprite left`. |
| La pilota va massa ràpid de seguida | Revisa el `min of … and 150` i el **+ 5**. |
| El punt se'l queda qui no toca | Revisa el pas 6: si la pilota surt per l'esquerra (right < 0), el punt és del **jugador 2**. |
| No surt el missatge del guanyador | El número de l'`if` ha de ser **5**, i el `use message` ha d'anar abans del `game over`. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| Una xarxa al mig | Dibuixa un sprite d'una casella d'ample i 120 d'alt, amb ratlles, i posa'l a x 80, y 60. Fes-lo d'un tipus nou, `Decorat`, perquè la pilota no hi rebot. |
| So quan la pilota toca una pala | **Music** › `play sound … in background` dins del bloc del pas 5. |
| Partides més llargues | Canvia el 5 per 10 als dos `if` del pas 6. |
| Pales més petites a mesura que avança | Quan un jugador arriba a 3 punts, canvia el dibuix de la seva pala per un de més curt (`set pala1 image to`). |
| Mode entrenament per a un sol jugador | Canvia el bloc del pas 2 perquè la pala vermella es mogui sola: si la pilota és més amunt que la pala, vy −60; si és més avall, vy 60. Com que va més a poc a poc que la pilota, de vegades fallarà. |
