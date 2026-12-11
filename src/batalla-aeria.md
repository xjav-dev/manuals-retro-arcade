# Manual · Batalla aèria amb la RETRO Arcade

Nov 30, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** pilota una nau espacial i destrueix els enemics que cauen del cel. Dispares amb el botó **A**. Cada enemic destruït et dona 1 punt. Si un enemic et toca, perds una vida, i quan les perds totes 3 s'acaba la partida.

&#91;image: Captura del joc de naus: la nau dispara contra dos enemics\]

| Dificultat | ★☆☆ Fàcil |
| --- | --- |
| **Temps** | 1 o 2 sessions |
| **Què has de saber abans** | Res: és el primer joc. |
| **Què aprendràs** | Crear personatges (sprites), moure'ls amb els botons, fer que xoquin, i comptar vides i punts. |

## Abans de començar

Faràs un joc de naus en 6 passos: la teva nau es mou amb la creu, dispara amb el botó A i ha de destruir els enemics que cauen des de dalt. Tens 3 vides i cada enemic destruït suma 1 punt.

**Què necessites:** un ordinador amb Chrome o Edge, una consola RETRO Arcade i el seu cable USB.

**Obre el projecte:**

1. Entra a **arcade.makecode.com**.
2. Prem **New Project** i posa-li el nom `Batalla aèria`.
3. Comprova que ets a la pestanya **Blocks** (a dalt, al mig).

**Com és la pantalla de MakeCode:**

| Zona | Per a què serveix |
| --- | --- |
| Esquerra: el simulador | Hi veus el joc funcionant. Prem ▶ per començar i ⟳ per reiniciar. |
| Al mig: les categories | Cada color és una família de blocs: **Sprites**, **Controller**, **Game**, **Scene**, **Info**, **Math**… |
| Dreta: l'espai de treball | Hi arrossegues els blocs i els encaixes. |

Al simulador, juga amb el teclat: **fletxes** = creu de direcció, **espai** o **Z** = botó A.

**Tres paraules que sortiran sovint:**

- **Sprite**: qualsevol personatge o objecte del joc (la nau, un enemic, una bala).
- **Kind (tipus)**: el grup al qual pertany un sprite. En aquest joc en fem servir tres: `Player` (la teva nau), `Enemy` (els enemics) i `Projectile` (les bales).
- **Bloc contenidor**: un bloc amb forma de pinça que s'executa quan passa alguna cosa, com `on start` (en començar el joc). Els blocs que hi posis a dins s'executen en ordre, de dalt a baix.

Si tens MakeCode en català (⚙️ › Language), els blocs són a la mateixa categoria i tenen el mateix color que en aquest manual.

## Pas 1. Crea la teva nau

Tot el que posis dins d'`on start` passa una sola vegada, quan comença el joc. Aquí hi prepares la nau, el fons i les vides.

El bloc `on start` ja hi és quan obres el projecte. Posa-hi a dins aquests 5 blocs, en aquest ordre:

1. De **Sprites**, arrossega `set mySprite to sprite [ ] of kind Player`.
   - Clica el quadre gris del mig: s'obre l'editor de dibuix. Dibuixa la teva nau mirant cap amunt i prem **Done**.
   - Comprova que el tipus és `Player`.
2. De **Controller**, arrossega `move mySprite with buttons`. Ara la nau es mourà amb la creu.
3. De **Sprites**, arrossega `set mySprite stay in screen` i deixa'l en **ON**. Així la nau no surt de la pantalla.
4. De **Scene**, arrossega `start screen [ ] effect` i tria **star field** (camp d'estrelles).
5. De **Info**, arrossega `set life to 3`.

**Així ha de quedar** (la nau serà la que hagis dibuixat tu):

&#91;image: Bloc on start amb els 5 blocs del pas 1\]

**Prova-ho:** prem ▶ al simulador. Has de veure la nau al mig de la pantalla, el fons d'estrelles movent-se i 3 cors a dalt a l'esquerra. Mou la nau amb les fletxes fins a les vores: no n'ha de sortir.

## Pas 2. Fes caure enemics

Cada segon caurà un enemic des de dalt, en un lloc diferent de la pantalla.

**Abans, dues idees:**

- La pantalla de la RETRO fa **160 punts d'ample** (x de 0 a 160) i **120 d'alt** (y de 0 a 120). La **y = 0 és a dalt** i creix cap avall.
- La velocitat té dues parts: **vx** mou cap als costats i **vy** mou amunt o avall. Una **vy positiva fa baixar** i una **vy negativa fa pujar**.

**Fes-ho així:**

1. De **Game**, arrossega `on game update every … ms` a l'espai de treball, fora d'`on start`. Posa-hi **1000** ms (1 segon).
2. Dins seu, de **Sprites**, posa `set projectile to projectile [ ] from side with vx … vy …`.
   - Dibuixa l'enemic mirant cap avall.
   - Posa **vx 0** i **vy 50**: l'enemic baixarà recte.
3. A sota, de **Sprites**, posa `set projectile position to x … y …`.
   - De **Math**, arrossega `pick random … to …` i encaixa'l al forat de la **x**. Posa-hi **0 to 160**.
   - Posa la **y a 0** perquè l'enemic surti de dalt de tot.
4. A sota, de **Sprites**, posa `set projectile kind to …` i tria **Enemy** a la llista.

L'últim bloc és molt important. El bloc del punt 2 crea l'objecte de tipus `Projectile`, el mateix tipus que tindran les teves bales. Si no el canvies a `Enemy`, el joc no sabrà distingir enemics i bales.

**Així ha de quedar:**

&#91;image: Bloc on game update every 1000 ms amb els 3 blocs del pas 2\]

**Prova-ho:** prem ▶. Cada segon ha de caure un enemic des de dalt, cada vegada en un lloc diferent. De moment no et fan res si et toquen: ho arreglaràs al pas 3.

## Pas 3. Perd una vida quan et toca un enemic

Quan un enemic toqui la teva nau, perdràs una vida i l'enemic desapareixerà.

1. De **Sprites**, arrossega `on sprite of kind … overlaps otherSprite of kind …` a l'espai de treball.
   - Al primer desplegable tria **Player** (la teva nau).
   - Al segon tria **Enemy**.
2. Dins seu, de **Info**, posa `change life by -1`.
3. A sota, de **Sprites**, posa `destroy …`.
   - Arrossega la pastilla vermella **otherSprite** des de la capçalera del bloc i deixa-la al forat del `destroy`.

**Així ha de quedar:**

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Enemy\]

Dins d'aquest bloc, **sprite** és la teva nau i **otherSprite** és l'enemic que t'ha tocat. Per això destrueixes `otherSprite`: si destruïssis `sprite`, desapareixeria la teva nau.

**Prova-ho:** prem ▶ i deixa't tocar per un enemic. Has de perdre un cor i l'enemic ha de desaparèixer. Quan perds els 3 cors, surt **GAME OVER**: MakeCode acaba la partida sol quan la vida arriba a 0.

## Pas 4. Dispara amb el botó A

Cada vegada que premis A, sortirà una bala de la nau cap amunt.

1. De **Controller**, arrossega `on A button pressed` a l'espai de treball.
2. Dins seu, de **Sprites**, posa `set projectile to projectile [ ] from mySprite with vx … vy …`.
   - Clica el desplegable **projectile** i tria **New variable…**. Anomena-la `projectile2`. Així no es barreja amb la variable dels enemics.
   - Dibuixa una bala petita.
   - Posa **vx 0** i **vy -70**. Recorda: vy negativa vol dir que puja.
3. A sota, de **Sprites** (apartat **Effects**), posa el bloc `… start … effect`.
   - Al primer desplegable tria `projectile2`.
   - Al segon tria **fire**: la bala deixarà un rastre de foc.

**Així ha de quedar:**

&#91;image: Bloc on A button pressed amb la bala i l'efecte de foc\]

Cada pulsació dispara una sola bala. Si mantens premut A, no en surten més: has de tornar a prémer.

**Prova-ho:** prem ▶ i després **espai** (o Z). Ha de sortir una bala amb foc cap amunt. De moment travessa els enemics: ho arreglaràs al pas 5.

## Pas 5. Destrueix enemics i suma punts

Quan una bala toqui un enemic, desapareixeran tots dos i guanyaràs 1 punt.

1. De **Sprites**, arrossega un altre `on sprite of kind … overlaps otherSprite of kind …`.
   - Al primer desplegable tria **Projectile** (la bala).
   - Al segon tria **Enemy**.
2. Dins seu, de **Sprites**, posa `destroy …` i arrossega-hi la pastilla **sprite** (la bala).
3. A sota, un altre `destroy …` amb la pastilla **otherSprite** (l'enemic).
4. A sota, de **Info**, posa `change score by 1`.

**Així ha de quedar:**

&#91;image: Bloc on sprite of kind Projectile overlaps otherSprite of kind Enemy\]

**Prova-ho:** prem ▶ i dispara als enemics. Quan n'encertes un, la bala i l'enemic desapareixen i la puntuació de dalt a la dreta puja 1.

Ja tens el joc acabat: la **vida** baixa quan un enemic et toca i, quan arriba a 0, s'acaba la partida; la **puntuació** puja cada vegada que destrueixes un enemic.

## Pas 6. Passa el joc a la RETRO

Quan el joc funcioni bé al simulador, descarrega'l a la consola. Fes servir **Chrome** o **Edge**: amb altres navegadors no es pot connectar.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem el botó lila **Download** (a baix a l'esquerra).
3. Si et demana quin maquinari tens, tria **F4**: és la placa de la RETRO.
4. Quan el navegador t'ensenyi la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi la descàrrega. No desconnectis el cable mentrestant.
6. Si no troba la consola, prem el botó **reset** de la RETRO i torna a prémer **Download**.

La connexió només cal fer-la el primer cop. Les vegades següents, prémer **Download** ja envia el joc a la consola.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| La nau no es mou | El bloc `move mySprite with buttons` ha d'estar **dins** d'`on start`, encaixat (no solt al costat). |
| La nau surt de la pantalla | `set mySprite stay in screen` ha d'estar en **ON**. |
| No cau cap enemic | El bloc `on game update every 1000 ms` ha d'estar solt a l'espai de treball, **no** dins d'`on start`. |
| Els enemics surten tots pel mateix lloc | Falta el `pick random 0 to 160` al forat de la x. |
| Els enemics pugen en lloc de baixar | La **vy** dels enemics ha de ser **positiva** (50). |
| Els enemics no et treuen vides | Revisa `set projectile kind to Enemy` (pas 2) i els desplegables **Player** i **Enemy** del pas 3. |
| Quan et toca un enemic, desapareix la teva nau | Has posat `destroy sprite` en lloc de `destroy otherSprite` al pas 3. |
| La bala va cap avall | La **vy** de la bala ha de ser **negativa** (-70). |
| Les bales no destrueixen els enemics | Al pas 5, el primer desplegable ha de ser **Projectile** i el segon **Enemy**. |
| Hi ha un triangle groc o un bloc gris | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic» dins del contenidor. |
| La RETRO no es connecta | Fes servir Chrome o Edge, prova un altre port USB i prem **reset** a la consola. Si encara no va, avisa el docent. |

## Programa complet

El programa acabat té **5 blocs contenidors**. Fes-los servir per comprovar el teu:

| Bloc contenidor | Què hi ha a dins | Pas |
| --- | --- | --- |
| `on start` | Crear la nau (Player) · moure-la amb botons · no sortir de la pantalla · fons d'estrelles · 3 vides | 1 |
| `on game update every 1000 ms` | Crear un enemic (vx 0, vy 50) · posar-lo a x a l'atzar (0 a 160), y 0 · canviar-lo a tipus Enemy | 2 |
| `on sprite of kind Player overlaps otherSprite of kind Enemy` | Restar 1 vida · destruir otherSprite | 3 |
| `on A button pressed` | Crear projectile2 des de la nau (vx 0, vy -70) · efecte de foc | 4 |
| `on sprite of kind Projectile overlaps otherSprite of kind Enemy` | Destruir sprite · destruir otherSprite · sumar 1 punt | 5 |

L'ordre dels blocs contenidors a l'espai de treball no importa. El que sí que importa és l'ordre dels blocs de dins d'`on start` i d'`on game update`.
