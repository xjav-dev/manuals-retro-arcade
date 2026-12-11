# Corre i salta amb la RETRO Arcade · Manual de l'alumne

Nov 30, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** ajuda el teu personatge a córrer pel desert tanta estona com puguis. Salta els cactus amb el botó **A** però, quan passi un ocell, no saltis! Cada segon guanyes punts, i el joc va cada vegada més ràpid. Si toques un cactus o un ocell, s'acaba la partida.

&#91;image: Captura del joc Corre i salta: el personatge, un cactus i núvols\]

| Dificultat | ★★☆ Mitjana |
| --- | --- |
| **Llargada** | 🧩🧩 Mitjà |
| **Què has de saber abans** | Haver fet el joc de naus, o saber crear sprites i fer servir blocs com `on start` i `on A button pressed`. |
| **Què aprendràs** | Com funcionen la gravetat i els salts, com fer que les coses surtin a l'atzar i com fer que un joc sigui cada vegada més difícil. |

## Abans de començar

Faràs un joc de córrer i saltar en 9 passos. El teu personatge corre pel desert, salta amb el botó **A** i ha d'esquivar els cactus i, de tant en tant, un ocell que l'obliga a no saltar. Cada vegada van més ràpid. Com més temps aguantes, més punts. Si toques un cactus, s'acaba la partida.

El personatge el dibuixes tu: un robot, un gat, un monstre inventat… El que vulguis, mirant cap a la dreta.

**Un truc del joc:** el personatge no es mou. Són els cactus i els núvols els que viénen cap a ell, i això fa semblar que corre.

**Tres idees que faràs servir**

- **Coordenades.** La pantalla fa 160 × 120 punts i la **y creix cap avall**. En aquest joc, el terra comença a la **y = 100**.
- **Velocitat (vx, vy).** Quants punts es mou un sprite cada segon. Una **vy negativa fa pujar** i una vx negativa fa anar cap a l'esquerra.
- **Acceleració (ay).** És la gravetat: cada segon, la vy augmenta. Quan saltes, la gravetat et frena i et torna a fer baixar, com a la vida real.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Corre i salta`.
2. Treballa a la pestanya **Blocks**.
3. Crea les variables a **Variables › Make a Variable…** amb aquests noms: `imatgeTerra`, `terra`, `corredor`, `velocitat`, `tirada`, `cactus`, `ocell`, `nuvol`.

Al simulador: **espai** o **Z** = botó A.

## Pas 1. El cel, el terra i el personatge

Dins d'`on start` posa aquests blocs, en aquest ordre:

1. **Scene** › `set background color to` i tria el **blau clar**: és el cel.
2. El terra:
   - `set imatgeTerra to` **Advanced › Images** › `create image width 160 height 20`.
   - **Advanced › Images** › `fill imatgeTerra with` un color de sorra.
   - **Sprites** › `set terra to sprite … of kind …`. Arrossega la variable `imatgeTerra` al lloc del dibuix. Al desplegable del tipus, tria **Add a new kind…** i escriu `Decorat`.
   - **Sprites** › `set terra x to …`: canvia **x** per **bottom** i posa **120**. El terra queda enganxat a baix de tot.
3. El personatge:
   - **Sprites** › `set corredor to sprite [ ] of kind Player`. Clica el quadre gris i dibuixa el teu personatge mirant cap a la dreta. No el facis gaire alt: unes 15 caselles.
   - `set corredor x to 30`: a l'esquerra de la pantalla.
   - `set corredor bottom to 100`: amb els peus sobre el terra.

**Prova-ho:** prem ▶. Has de veure el cel blau, el terra a baix i el teu personatge a l'esquerra, dret sobre el terra.

Així quedarà `on start` quan acabis el pas 6 (els tres últims blocs els afegiràs més endavant):

&#91;image: Bloc on start complet\]

## Pas 2. La gravetat i el terra

Primer posaràs gravetat al personatge i veuràs què passa. Després faràs que el terra l'aguanti.

1. Al final d'`on start`, **Sprites** › `set corredor x to …`: canvia **x** per **ay (acceleration y)** i posa **600**.
2. **Prova-ho:** prem ▶. El personatge cau i travessa el terra! La gravetat l'estira cap avall, però encara no hi ha res que l'aturi.
3. **Game** › `on game update` (sense «every»): s'executa moltes vegades per segon. A dins:
   - **Logic** › `if … then` amb la condició `corredor bottom > 100`. Fes servir **Logic** › `0 < 0` i, a l'esquerra, **Sprites** › `corredor x` canviat per **bottom**.
   - Dins de l'`if`: `set corredor bottom to 100`. El tornem a posar sobre el terra.
   - A sota: `set corredor vy (velocity y) to 0`. L'aturem perquè no continuï caient.

**Prova-ho:** ara el personatge s'ha de quedar quiet sobre el terra.

**Així ha de quedar:**

&#91;image: Bloc on game update que aguanta el personatge sobre el terra\]

## Pas 3. Salta amb el botó A

Saltar vol dir donar al personatge una velocitat cap amunt. La gravetat del pas 2 ja s'encarrega de frenar-lo i fer-lo baixar.

1. **Controller** › `on A button pressed`.
2. A dins, `if corredor bottom ≥ 100 then`. Només es pot saltar quan es trepitja el terra: així no pots saltar enlaire.
3. Dins de l'`if`: `set corredor vy (velocity y) to -220`. Negatiu vol dir cap amunt.

**Prova-ho:** prem **espai** o **Z**. El personatge ha de fer un salt i tornar a caure sobre el terra. Si prems A mentre és enlaire, no ha de passar res.

Pots provar altres números: amb **-300** salta més alt, i amb una **ay** més gran cau més de pressa.

**Així ha de quedar:**

&#91;image: Bloc on A button pressed per saltar\]

## Pas 4. Fes aparèixer cactus a l'atzar

Cada 0,9 segons el joc tira un dau de 10 cares: tria un número de l'1 al 10. Si surt 1, 2, 3 o 4, apareix un cactus per la dreta. Passa 4 vegades de cada 10, i així no saps mai quan vindrà el següent. Al pas 8 faràs servir aquest mateix dau per treure ocells.

1. Al final d'`on start`, `set velocitat to 80`. És la velocitat dels cactus, en punts per segon.
2. **Game** › `on game update every … ms` i posa-hi **900**.
3. A dins, `set tirada to` **Math** › `pick random 1 to 10`. És el dau.
4. A sota, **Logic** › `if … then` amb la condició `tirada ≤ 4`. Fes servir **Logic** › `0 < 0` i canvia `<` per `≤`.
5. Dins de l'`if`:
   - **Sprites** › `set projectile to projectile [ ] from side with vx … vy …`. Canvia la variable per `cactus`.
   - Dibuixa el cactus: unes 8 caselles d'ample i 14 d'alt, de color verd.
   - A la **vx** posa **Math** › `0 − velocitat`: negatiu vol dir cap a l'esquerra. A la **vy** posa **0**.
   - `set cactus kind to Enemy`.
   - `set cactus bottom to 100`: el cactus surt plantat al terra.

Un projectil amb vx negativa apareix sol pel costat dret de la pantalla i desapareix quan surt per l'esquerra.

**Prova-ho:** prem ▶. Han de venir cactus des de la dreta, de vegades seguits i de vegades amb més espai. Salta'ls amb A. De moment, si et toquen no passa res.

**Així ha de quedar:**

&#91;image: Bloc on game update every 900 ms amb el dau i els cactus\]

## Pas 5. Si toques un cactus, GAME OVER

1. **Sprites** › `on sprite of kind Player overlaps otherSprite of kind …` i tria **Enemy** al segon desplegable.
2. A dins, **Game** › `game over LOSE`.

El terra i (al pas 7) els núvols són de tipus `Decorat`: com que no són `Enemy`, no et fan res.

**Prova-ho:** deixa que un cactus et toqui. Ha de sortir **GAME OVER**.

**Així ha de quedar:**

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Enemy\]

## Pas 6. Punts i velocitat creixent

Com més temps aguantis, més punts. I perquè no sigui sempre igual de fàcil, cada 5 segons els cactus vindran una mica més ràpid.

**Els punts**

1. Al final d'`on start`, **Info** › `set score to 0`.
2. **Game** › `on game update every 100 ms`. A dins, **Info** › `change score by 1`. Així guanyes 10 punts cada segon.

**La velocitat**

1. **Game** › `on game update every 5000 ms` (5 segons).
2. A dins, `if velocitat < 200 then` → `change velocitat by 10`. El límit de 200 evita que el joc sigui impossible.

Només canvien de velocitat els cactus nous: els que ja són a la pantalla mantenen la que tenien.

**Prova-ho:** la puntuació ha de pujar sola a dalt a la dreta. Al cap d'una estona, els cactus han d'anar clarament més ràpid. En el GAME OVER, MakeCode t'ensenya la puntuació final.

**Així han de quedar:**

&#91;image: Bloc on game update every 100 ms per sumar punts\]

&#91;image: Bloc on game update every 5000 ms per accelerar els cactus\]

## Pas 7. Núvols de decoració

Els núvols passen lentament pel cel i ajuden a fer veure que el personatge corre. No fan mal.

1. **Game** › `on game update every 2000 ms`.
2. A dins:
   - `set nuvol to projectile [ ] from side with vx -20 vy 0`. Dibuixa un núvol blanc, ample i baixet.
   - `set nuvol kind to Decorat`.
   - `set nuvol y to` **Math** › `pick random 10 to 50`: cada núvol surt a una altura diferent.

Els núvols van a −20 i els cactus a −80 o més: les coses llunyanes semblen moure's més a poc a poc.

**Prova-ho:** han de passar núvols pel cel a diferents altures, més lents que els cactus.

**Així ha de quedar:**

&#91;image: Bloc on game update every 2000 ms que crea els núvols\]

## Pas 8. Ocells: de vegades, millor no saltar

De tant en tant passarà un ocell a l'altura del cap. Si estàs dret, et passa per sobre; si saltes, hi xoques.

L'ocell surt del mateix dau que els cactus, quan surt un 5 o un 6. Així mai no poden sortir un cactus i un ocell alhora, i entre un obstacle i el següent sempre hi ha almenys 0,9 segons. Com que tots van a la mateixa velocitat, aquesta distància no s'escurça: sempre tens temps d'aterrar abans del següent obstacle.

1. Al bloc dels cactus (pas 4), clica el ⊕ de sota de l'`if` fins que aparegui un `else if`. Si també apareix un `else` buit, treu-lo amb el ⊖.
2. Posa-hi la condició `tirada ≤ 6`. Com que els números de l'1 al 4 ja han entrat a l'`if` de dalt, aquí només hi arriben el 5 i el 6.
3. Dins de l'`else if`:
   - `set ocell to projectile [ ] from side with vx (0 − velocitat) vy 0`. Dibuixa l'ocell mirant cap a l'esquerra, d'unes 16 caselles d'ample i 7 d'alt. Ha d'anar a la mateixa velocitat que els cactus.
   - `set ocell kind to Enemy`.
   - `set ocell bottom to 82`.

**Per què 82?** El personatge dret té el cap a uns 15 punts per sobre del terra (y = 85). Un ocell amb el `bottom` a 82 passa just per sobre. Si el teu personatge fa més de 18 caselles d'alt, l'ocell el tocarà encara que no salti: fes el personatge més baix o posa un número més petit.

**Prova-ho:** queda't quiet quan passa un ocell: t'ha de passar per sobre. Salta quan n'arriba un: ha de sortir GAME OVER. Mai no han de sortir un ocell i un cactus junts.

**Així ha de quedar el bloc sencer:**

&#91;image: Bloc on game update every 900 ms amb el dau, els cactus i els ocells\]

## Pas 9. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

A la consola, el botó **A** fa saltar.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| No es veu el terra | `set terra bottom to 120`: ha de ser **bottom**, no x ni y. I `imatgeTerra` ha d'estar al lloc del dibuix del sprite. |
| El personatge travessa el terra | El bloc del pas 2 ha de ser `on game update` sense «every», i la condició `corredor bottom > 100`. |
| El personatge no cau quan salta | Falta `set corredor ay to 600` a `on start`. |
| No salta | La condició ha de ser `corredor bottom ≥ 100` (major o igual) i la vy **negativa** (-220). |
| Pot saltar enlaire sense parar | Falta l'`if corredor bottom ≥ 100` al botó A. |
| No surt cap cactus | El bloc `on game update every 900 ms` ha d'estar solt, no dins d'`on start`. I `velocitat` ha de valer 80 a `on start`. |
| Els cactus surten per l'esquerra o no es mouen | La vx ha de ser `0 − velocitat` (negativa). Si velocitat val 0, els cactus no es mouen. |
| Els cactus floten o són enterrats | `set cactus bottom to 100`, igual que el personatge. |
| Tocar un cactus no fa res | El tipus del cactus ha de ser `Enemy` i el bloc del pas 5, `Player` amb `Enemy`. |
| Tocar un núvol o el terra acaba la partida | El terra i els núvols han de ser de tipus `Decorat`. |
| La puntuació no puja | `on game update every 100 ms` amb `change score by 1`. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |
| Un ocell et toca encara que no saltis | L'ocell ha de tenir el bottom a 82. Si el teu personatge fa més de 18 caselles d'alt, fes-lo més baix o posa un número més petit. |
| Un ocell i un cactus surten alhora | L'ocell ha d'anar a l'else if del mateix bloc que els cactus, no en un bloc on game update a part. |
| L'ocell atrapa un cactus o se n'allunya | La vx de l'ocell ha de ser la mateixa que la dels cactus: 0 − velocitat. |

## Reptes per millorar el joc

Si acabes abans, tria'n un o més.

| Repte | Pista |
| --- | --- |
| També es pot saltar amb la fletxa amunt | Copia el bloc del botó A (clic dret › **Duplicate**) i canvia **A** per **up**. |
| Sona un so en saltar | **Music** › `play sound … in background` dins de l'`if` del botó A. |
| Els ocells només surten a partir de 200 punts | A l'`else if`, canvia la condició per `tirada ≤ 6` **and** `score > 200` (**Logic** › `and`, **Info** › `score`). |
| Cactus de mides diferents | Dins de l'`if` dels cactus, un altre `if 50 % chance` que creï un cactus petit i, a l'**else**, un de gran. |
| El personatge mou les cames | **Animation** › `animate corredor frames [ ] interval 200 loop ON` dins d'`on start`, amb 2 dibuixos del personatge amb les cames diferents. |
