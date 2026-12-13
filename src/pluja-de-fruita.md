# Pluja de fruita amb la RETRO Arcade · Manual de l'alumne

Dec 13, 2026 · @sam

## El joc que faràs

**Objectiu del joc:** del cel cau fruita i també alguna pedra. Mou el cistell amb la creu per recollir **20 taronges** i guanyar. Cada taronja dona 1 punt. Si et cau una pedra al cistell, perds una vida. Tens **3 vides**.

&#91;image: Captura del joc Pluja de fruita: el cistell, taronges i una pedra que cauen\]

| Dificultat | ★☆☆ Fàcil |
| --- | --- |
| **Llargada** | 🧩 Curt |
| **Què has de saber abans** | Res: és un bon primer joc. Si ja has fet Batalla aèria, et servirà per practicar el que hi vas aprendre. |
| **Què aprendràs** | Fer caure sprites des de llocs a l'atzar, esborrar els que surten de la pantalla, sumar punts, perdre vides i guanyar quan arribes a una puntuació. |

## Abans de començar

Faràs aquest joc en 5 passos. Prova'l cada vegada que el manual t'ho digui.

**Tres idees**

- **Fer caure una cosa.** Un sprite amb **vy** (velocitat vertical) positiva va cap avall. Com més gran és el número, més de pressa cau.
- **Un lloc a l'atzar.** El bloc `pick random 10 to 150` tria un número diferent cada vegada. Així cada taronja cau per un lloc nou.
- **Esborrar el que surt de la pantalla.** Amb `auto destroy ON`, un sprite s'esborra sol quan surt de la pantalla. Si no, se n'acumularien centenars i el joc aniria lent.

**Obre el projecte**

1. Entra a **arcade.makecode.com**, prem **New Project** i posa-li el nom `Pluja de fruita`.
2. Treballa a la pestanya **Blocks**.
3. Crea aquestes variables a **Variables › Make a Variable…**: `cistell`, `fruita`, `pedra`.

Al simulador: **fletxes** = creu.

## Pas 1. El cistell

Dins d'`on start`, posa:

1. **Scene** › `set background color to` i tria el **blau cel**.
2. **Variables** › `set cistell to` i, al forat, **Sprites** › `sprite [ ] of kind Player`. Clica el quadre gris i dibuixa un cistell marró de **16 × 8** caselles.
3. **Sprites** › `set cistell position to x 80 y 108`: a baix de tot, al mig.
4. **Sprites** › `set cistell stay in screen ON`, perquè no surti per un costat.
5. **Controller** › `move cistell with buttons`. Clica el ⊕ i posa **vx 100** i **vy 0**: el cistell només anirà a esquerra i dreta.
6. **Info** › `set score to 0` i `set life to 3`.

&#91;image: Bloc on start complet\]

**Prova-ho:** prem ▶. El cistell ha de moure's cap als costats amb les fletxes, però no amunt ni avall.

## Pas 2. Fes ploure taronges

1. Posa **Game** › `on game update every 500 ms` i canvia el número per **800**. El que hi posis a dins passarà cada 800 mil·lisegons.
2. A dins:
   - `set fruita to sprite [ ] of kind Food`. Dibuixa una taronja de **8 × 8** amb una fulla verda.
   - `set fruita position to x … y 0`. A la x, posa **Math** › `pick random 10 to 150`. La **y 0** vol dir a dalt de tot.
   - `set fruita vy to 50`. El bloc és a **Sprites**: tria **vy (velocity y)** al desplegable.
   - `set fruita auto destroy ON`. És el bloc `set mySprite stay in screen ON`: canvia **stay in screen** per **auto destroy** al desplegable.

&#91;image: Bloc on game update every 800 ms amb la taronja\]

**Prova-ho:** han de caure taronges, d'una en una, per llocs diferents. Encara no les pots agafar.

## Pas 3. Agafa les taronges

Posa **Sprites** › `on sprite of kind Player overlaps otherSprite of kind Food`. Vol dir: quan el cistell (Player) toca una taronja (Food). A dins:

1. `destroy otherSprite`: la taronja desapareix dins del cistell.
2. **Info** › `change score by 1`.
3. **Logic** › `if … then`. A la condició, posa `score = 20`: `score` és a **Info**. A dins, **Game** › `game over` i canvia-ho a **WIN**.

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Food\]

**Prova-ho:** cada taronja que agafes suma 1 punt. Quan n'agafes 20, has de veure «You win!».

## Pas 4. Compte amb les pedres

1. Posa un altre `on game update every` amb **2000** ms. A dins, fes el mateix que amb les taronges, però amb una **pedra**:
   - `set pedra to sprite [ ] of kind Enemy`. Dibuixa una pedra grisa de 8 × 8.
   - `set pedra position to x (pick random 10 to 150) y 0`.
   - `set pedra vy to 70`: les pedres cauen més de pressa.
   - `set pedra auto destroy ON`.

&#91;image: Bloc on game update every 2000 ms amb la pedra\]

2. Posa `on sprite of kind Player overlaps otherSprite of kind Enemy`. A dins:
   - `destroy otherSprite`.
   - **Info** › `change life by -1`.
   - **Scene** › `camera shake by 4 pixels for 500 ms`: la pantalla tremola un moment.

&#91;image: Bloc on sprite of kind Player overlaps otherSprite of kind Enemy\]

No cal programar el final de la partida: quan les vides arriben a 0, MakeCode fa sol el `game over`.

**Prova-ho:** deixa que una pedra caigui al cistell. Has de perdre un cor i la pantalla ha de tremolar. Amb 0 cors, s'acaba la partida.

## Pas 5. Passa el joc a la RETRO

Fes servir **Chrome** o **Edge**.

1. Connecta la RETRO a l'ordinador amb el cable USB i engega-la.
2. A MakeCode, prem **Download**.
3. Si et demana el maquinari, tria **F4**.
4. A la llista de dispositius, tria **Arcade (app)** i prem **Connecta**.
5. Espera que acabi. Si no troba la consola, prem **reset** a la RETRO i torna a prémer **Download**.

## Si alguna cosa no funciona

| Què passa | Què has de revisar |
| --- | --- |
| El cistell no es mou | Falta `move cistell with buttons` a `on start`. |
| El cistell puja i baixa | A `move cistell with buttons`, **vy** ha de ser 0. |
| El cistell surt de la pantalla | Falta `set cistell stay in screen ON`. |
| No cau res | Revisa el bloc `on game update every 800 ms` i que la fruita tingui **vy 50**. |
| Les taronges cauen totes pel mateix lloc | A la x, has de posar `pick random 10 to 150`, no un número. |
| Les taronges apareixen a baix | La **y** ha de ser 0. |
| Les taronges no s'agafen | Al bloc `on sprite … overlaps`, el primer tipus ha de ser **Player** i el segon, **Food**. La taronja ha de ser de tipus Food. |
| No guanyes en arribar a 20 | L'`if` ha d'anar dins del bloc de les taronges, i el `game over` ha de dir **WIN**. |
| Les pedres no treuen vides | Les pedres han de ser de tipus **Enemy**, i el bloc, `overlaps otherSprite of kind Enemy`. |
| Hi ha blocs grisos o un triangle groc | Un bloc no està ben encaixat. Arrossega'l fins que faci «clic». |

## Reptes per millorar el joc

| Repte | Pista |
| --- | --- |
| Cada vegada més ràpid | A les taronges, posa la **vy** a `50 + score`. Com més punts, més ràpid cauen. |
| So en agafar fruita | **Music** › `play sound … in background` dins del bloc de les taronges. |
| Fruita que fa punts dobles | Un tercer `on game update every 5000 ms` amb una fruita d'un tipus nou (per exemple, una maduixa) que val 2 punts. |
| Una vida extra | Un cor que cau de tant en tant i que, si l'agafes, fa `change life by 1`. |
| Un fons dibuixat | **Scene** › `set background image to` i dibuixa un cel amb núvols. |
