# 5 Metrické a topologické prostory

> Zdroj: MPaTP_5.pdf

V předchozí kapitole jsme zkoumali různé způsoby, jak kvantifikovat vzájemný vztah mezi objekty. Ačkoliv metriky poskytují přesné „pravítko“ pro měření číselné vzdálenosti $d(x, y)$, v mnoha praktických i teoretických aplikacích (datové vědy, klasifikace, analýza sítí či teorie rough množin) je číselná hodnota vzdálenosti příliš svazující nebo nedostupná. Často potřebujeme pouze vědět, zda jsou si objekty „dostatečně blízko“, zda je bod uvnitř nějakého shluku, nebo zda je zobrazení mezi strukturami plynulé (spojité).

Topologie představuje zobecnění metrických prostorů „bez nutnosti měřit přesné vzdálenosti“. Zatímco v metrickém prostoru tvoříme okolí bodů pomocí otevřených koulí $B(x, \varepsilon)$, v topologickém prostoru přímo pracujeme se systémem tzv. otevřených množin.

Tato kapitola ukáže:

- Jak každá metrika z předchozí kapitoly přirozeně generuje topologii (metrizovatelný prostor),
- Proč některé topologie naopak pomocí žádné metriky popsat nelze (nemetrizovatelný prostor).

## 5.1 Základní definice

Pro přehlednost nejdříve navážeme na formální definici metrického prostoru z předchozí kapitoly, zavedeme základní geometrické objekty (otevřené a uzavřené koule) a následně strukturu zobecníme do topologického prostoru.

### Definice 5.1 (Metrický prostor)

Dvojice $(X, d)$, kde $X \ne \emptyset$ a $d : X \times X \to \mathbb{R}_{\ge 0}$ je funkce (metrika) splňující pro všechna $x, y, z \in X$:

1. $d(x, y) \ge 0$ (nezápornost),
2. $d(x, y) = 0 \iff x = y$ (totožnost),
3. $d(x, y) = d(y, x)$ (symetrie),
4. $d(x, z) \le d(x, y) + d(y, z)$ (trojúhelníková nerovnost).

### Definice 5.2 (Otevřená koule, uzavřená koule a sféra)

Nechť $(X, d)$ je metrický prostor, $x \in X$ a $r > 0$.

- **Otevřená koule** se středem $x$ a poloměrem $r$ je množina $B(x, r) = \{y \in X \mid d(x, y) < r\}$.
- **Uzavřená koule** se středem $x$ a poloměrem $r$ je množina $K(x, r) = \{y \in X \mid d(x, y) \le r\}$.
- **Sféra** se středem $x$ a poloměrem $r$ je množina $S(x, r) = \{y \in X \mid d(x, y) = r\}$.

Platí $S(x, r) = K(x, r) \setminus B(x, r)$, sféra tedy tvoří geometrickou hranici otevřené i uzavřené koule.

### Příklad 5.1 (Standardní metriky a ultrametrika)

Typickými příklady metrických prostorů jsou:

- **Eukleidovský prostor** $(\mathbb{R}^n, d_2)$, **manhattanský prostor** $(\mathbb{R}^n, d_1)$ a **maximový prostor** $(\mathbb{R}^n, d_\infty)$, které využívají standardní $p$-metriky. V $\mathbb{R}^2$ tvoří uzavřená jednotková koule $K(0, 1)$ v těchto metrikách postupně eukleidovský kruh, kosočtverec a čtverec.
- **Diskrétní metrický prostor** $(X, d_{\text{diskr}})$, kde $d_{\text{diskr}}(x, y) = 0$ pro $x = y$ a $d_{\text{diskr}}(x, y) = 1$ pro $x \ne y$. Tato metrika je výjimečná tím, že splňuje tzv. **silnou (ultrametrickou) trojúhelníkovou nerovnost**:

  $$d_d(x, z) \le \max\{d_d(x, y), d_d(y, z)\} \qquad \forall x, y, z \in X.$$

  Diskrétní metrika tak tvoří speciální případ metrického prostoru — ultrametrický prostor.

### Příklad 5.2 (Tvar koule v různých metrikách na $\mathbb{R}^2$)

Geometrický tvar jednotkové uzavřené koule $K((0, 0), 1)$ v reálné rovině $X = \mathbb{R}^2$ závisí na volbě metriky. Přehled těchto uzavřených jednotkových koulí je na obrázku 3.

[Obr. 3: Uzavřené koule $K_d(0, 1) \subset \mathbb{R}^2$ pro metriky/nemetriky s $d = 1/2, 1, 2, 3, \infty, \text{diskr}$. Čtyři souřadnicové grafy na $[-1, 1]^2$ ukazují postupně: (1) $K_1(0,1)$ jako kosočtverec a $K_{1/2}(0,1)$ jako dovnitř prohnutý hvězdicovitý tvar uvnitř něj; (2) $K_2(0,1)$ jako kružnici a $K_3(0,1)$ jako zaoblený čtverec vně ní; (3) $K_\infty(0,1)$ jako čtverec $[-1,1]^2$; (4) $K_{\text{diskr}}(0,1)$, která pro diskrétní metriku a $r = 1$ tvoří celou rovinu $\mathbb{R}^2$ (světle zelená plocha), zatímco pro $r < 1$ se redukuje pouze na samotný bod $0$ (modrý bod).]

### Definice 5.3 (Topologický prostor)

Dvojice $(X, \tau)$, kde $X \ne \emptyset$ a $\tau \subseteq \mathcal{P}(X)$ je systém podmnožin (topologie) splňující:

1. $\emptyset \in \tau$ a $X \in \tau$,
2. Libovolné sjednocení prvků z $\tau$ leží v $\tau$,
3. Konečný průnik prvků z $\tau$ leží v $\tau$.

Množiny $U \in \tau$ nazýváme **otevřené množiny**.

### Definice 5.4 (Báze topologie)

Nechť $(X, \tau)$ je topologický prostor. Systém podmnožin $\mathcal{B} \subseteq \tau$ se nazývá **báze topologie** $\tau$, pokud lze každou otevřenou množinu $U \in \tau$ vyjádřit jako sjednocení prvků z $\mathcal{B}$.

### Příklad 5.3 (Báze v konečném a nekonečném prostoru)

- **Konečný prostor:** Mějme $X = \{a, b, c\}$ s topologií $\tau = \{\emptyset, \{a\}, \{b\}, \{a, b\}, \{b, c\}, X\}$. Bází této topologie je pouze tříprvkový systém $\mathcal{B} = \{\{a\}, \{b\}, \{b, c\}\}$.
  Všechny zbývající otevřené množiny z $\tau$ získáme sjednocením prvků z $\mathcal{B}$: $\{a, b\} = \{a\} \cup \{b\}$, $X = \{a\} \cup \{b, c\}$, $\emptyset$ je sjednocením prázdného systému prvků z $\mathcal{B}$.
- **Nekonečný prostor ($\mathbb{R}$):** Na množině reálných čísel $\mathbb{R}$ se standardní (eukleidovskou) topologií tvoří bázi systém všech otevřených intervalů:

  $$\mathcal{B} = \{(a, b) \mid a, b \in \mathbb{R}, a < b\}.$$

  Každá otevřená množina $U \subseteq \mathbb{R}$ je totiž definována tak, že je sjednocením takovýchto otevřených intervalů.

### Příklad 5.4 (Konečné topologické prostory a jejich specifika)

Je-li nosič $X$ konečná množina (tj. $|X| < \infty$), nazýváme $(X, \tau)$ **konečným topologickým prostorem**.

Příklady konečných topologií na $X = \{a, b, c\}$:

- **Indiskrétní topologie:** $\tau_{\text{ind}} = \{\emptyset, X\}$ (nejchudší možná topologie, jediná báze je $\{X\}$).
- **Diskrétní topologie:** $\tau_{\text{disk}} = \mathcal{P}(X)$ (nejbohatší možná topologie, minimální bázi tvoří jednobodové množiny $\{\{a\}, \{b\}, \{c\}\}$).
- **Sierpińského topologie na množině $\{0, 1\}$:** $\tau = \{\emptyset, \{0\}, \{0, 1\}\}$.

Specifika konečných topologických prostorů:

1. **Minimální otevřená okolí:** Pro každý bod $x \in X$ existuje právě jedna nejmenší otevřená množina $V_x \in \tau$ obsahující tento bod (vznikne jako průnik všech otevřených množin obsahujících $x$).
2. **Kanonická (minimální) báze:** Systém těchto minimálních okolí

   $$\mathcal{B}_{\min} = \{V_x \mid x \in X\}$$

   tvoří jedinečnou minimální bázi topologie $\tau$. Každá otevřená množina je pak sjednocením některých prvků z $\mathcal{B}_{\min}$.

### Definice 5.5 (Metrizovatelnost a indukovaná topologie)

Nechť $(X, d)$ je metrický prostor. Systém množin $\tau_d$ definovaný jako:

$$U \in \tau_d \iff \forall x \in U \, \exists \varepsilon > 0 : B(x, \varepsilon) \subseteq U$$

tvoří topologii na $X$ indukovanou metrikou $d$.

Obecný topologický prostor $(X, \tau)$ nazýváme **metrizovatelný**, pokud existuje metrika $d$ na množině $X$ taková, že $\tau = \tau_d$.

### Příklad 5.5 (Metrizovatelný vs. nemetrizovatelný prostor)

- **Standardní reálná osa $(\mathbb{R}, \tau_{\text{std}})$:** Jde o metrizovatelný prostor. Množina všech otevřených intervalů $(a, b)$ tvoří bázi topologie, která je přesně indukována Eukleidovskou metrikou $d(x, y) = |x - y|$.
- **Indiskrétní prostor $(X, \tau_{\text{ind}})$ pro $|X| \ge 2$:** Nechť $\tau_{\text{ind}} = \{\emptyset, X\}$. Tento prostor není metrizovatelný. V jakémkoliv metrickém prostoru totiž lze pro dva různé body $x \ne y$ vždy najít dostatečně malou kouli $B(x, \varepsilon)$, která bod $y$ neobsahuje, což v indiskrétní topologii nelze (jediná neprázdná otevřená množina je celé $X$).

## 5.2 Základní metrické a topologické pojmy

### Definice 5.6 (Okolí bodu)

Nechť $x \in X$.

- **V metrickém prostoru:** Otevřená koule se středem $x$ a poloměrem $\varepsilon > 0$ je $B(x, \varepsilon) = \{y \in X \mid d(x, y) < \varepsilon\}$. Ryzí (prstencové) okolí je $P(x, \varepsilon) = B(x, \varepsilon) \setminus \{x\}$.
- **V topologickém prostoru:** Množina $V \subseteq X$ je okolím bodu $x$, pokud existuje otevřená množina $U \in \tau$ taková, že $x \in U \subseteq V$.

### Definice 5.7 (Otevřená, uzavřená a obojetná množina)

Nechť $A \subseteq X$.

- Množina $A$ je **otevřená** v topologickém prostoru, pokud $A \in \tau$. V metrickém prostoru to znamená: $\forall x \in A \, \exists \varepsilon > 0 : B(x, \varepsilon) \subseteq A$.
- Množina $A$ je **uzavřená**, pokud je její doplněk $X \setminus A$ otevřenou množinou.
- Množina $A$ je **obojetná (clopen)**, pokud je současně otevřená i uzavřená v $\tau$.

### Definice 5.8 (Vnitřek, uzávěr a hranice)

Nechť $A \subseteq X$.

- **Vnitřek $\operatorname{int}(A)$:** Největší otevřená množina obsažená v $A$ (sjednocení všech otevřených množin ležících v $A$). Bod $x \in \operatorname{int}(A)$ se nazývá vnitřní bod.
- **Uzávěr $\operatorname{cl}(A)$:** Nejmenší uzavřená nadmnožina $A$ (průnik všech uzavřených nadmnožin obsahujících $A$).
- **Hranice $\partial A$:** Množina bodů $\partial A = \operatorname{cl}(A) \setminus \operatorname{int}(A)$. Bod $x \in \partial A$ právě tehdy, když každé jeho okolí protíná jak $A$, tak $X \setminus A$.

### Definice 5.9 (Hromadný a izolovaný bod)

Nechť $A \subseteq X$ a $x \in X$.

- Bod $x$ je **hromadný bod** množiny $A$, pokud každé ryzí (prstencové) okolí bodu $x$ obsahuje alespoň jeden bod z $A$ (tj. $P(x) \cap A \ne \emptyset$). Hromadný bod nemusí náležet do $A$.
- Bod $x \in A$ je **izolovaný bod** množiny $A$, pokud existuje okolí $V(x)$ takové, že $V(x) \cap A = \{x\}$.

### Definice 5.10 (Souvislost topologického prostoru)

Topologický prostor $(X, \tau)$ je **nesouvislý**, pokud jej lze vyjádřit jako sjednocení dvou neprázdných disjunktních otevřených množin.

Ekvivalentně: Prostor $X$ je **souvislý**, pokud v něm neexistují žádné netriviální obojetné (otevřené a zároveň uzavřené) množiny — neboli jedinými obojetnými množinami v $X$ jsou prázdná množina $\emptyset$ a celý prostor $X$.

Pro ilustraci výše uvedených pojmů uvažujme tři různé topologické prostory a v nich vybrané podmnožiny $A_1, A_2, A_3$:

1. **Prostor 1 ($\mathbb{R}$ se standardní metrikou $d_2$):** Mějme podmnožinu $A_1 = (0, 1] \cup \{3\} \subset \mathbb{R}$.
2. **Prostor 2 (Diskrétní metrický prostor na konečné množině):** Mějme $X = \{1, 2, 3\}$ s diskrétní metrikou $d_{\text{diskr}}$ a v něm podmnožinu $A_2 = \{1, 2\}$.
3. **Prostor 3 (Konečný topologický prostor):** Mějme $X = \{a, b, c, d\}$ s topologií $\tau = \{\emptyset, \{a\}, \{a, b\}, X\}$ a podmnožinu $A_3 = \{a, c\}$.

Přehled vypočtených charakteristik a vlastností pro tyto tři případy uvádí Tabulka 5.

| Charakteristika | Prostor 1 ($A_1$) | Prostor 2 ($A_2$) | Prostor 3 ($A_3$) |
| :--- | :--- | :--- | :--- |
| Vnitřek $\operatorname{int}(\cdot)$ | $(0, 1)$ | $\{1, 2\}$ | $\{a\}$ |
| Uzávěr $\operatorname{cl}(\cdot)$ | $[0, 1] \cup \{3\}$ | $\{1, 2\}$ | $\{a, b, c, d\}$ |
| Hranice $\partial(\cdot)$ | $\{0, 1, 3\}$ | $\emptyset$ | $\{b, c, d\}$ |
| Hromadné body | $[0, 1]$ | $\emptyset$ | $\{b, c, d\}$ |
| Izolované body | $\{3\}$ | $\{1, 2\}$ | $\{a\}$ |
| Souvislost prostoru | Souvislý | Nesouvislý | Souvislý |

*Tabulka 5: Srovnání základních topologických charakteristik ve třech různých prostorech.*

## 5.3 Oddělovací axiomy a hranice metrizovatelnosti

Nemůžeme každý topologický prostor popsat metrikou. Zda je prostor metrizovatelný, do značné míry závisí na tom, jak dobře dokáže jeho topologie „oddělovat“ různé body od sebe. K tomuto účelu slouží tzv. oddělovací axiomy.

### Definice 5.11 (Základní oddělovací axiomy)

Nechť $(X, \tau)$ je topologický prostor.

- **Axiom $T_0$ (Kolmogorovův):** Pro každé dva různé body $x, y \in X$ existuje otevřená množina obsahující právě jeden z nich.
- **Axiom $T_1$ (Fréchetův):** Pro každé dva různé body $x, y \in X$ existují otevřené množiny $U, V \in \tau$ takové, že $x \in U, y \notin U$ a $y \in V, x \notin V$. (Ekvivalentně: Každá jednoprvková množina $\{x\}$ je uzavřená.)
- **Axiom $T_2$ (Hausdorffův):** Pro každé dva různé body $x, y \in X$ existují *disjunktní* otevřená okolí $U, V \in \tau$ ($x \in U, y \in V$) splňující $U \cap V = \emptyset$.
- **Regulární prostor:** Pro každý bod $x \in X$ a každou uzavřenou množinu $F \subseteq X$ neobsahující $x$ ($x \notin F$) existují disjunktní otevřená množiny $U, V \in \tau$ takové, že $x \in U$ a $F \subseteq V$. Je-li prostor navíc $T_1$, nazývá se **$T_3$ prostor**.
- **Tichonovův (zcela regulární) prostor / $T_{3\frac{1}{2}}$:** Pro každý bod $x \in X$ a uzavřenou množinu $F \subseteq X$ neobsahující $x$ existuje spojitá funkce $f : X \to [0, 1]$ taková, že $f(x) = 0$ a $f(y) = 1$ pro všechna $y \in F$. Je-li prostor navíc $T_1$, nazývá se **$T_{3\frac{1}{2}}$ prostor**.
- **Normální prostor:** Pro každé dvě disjunktní uzavřené množiny $E, F \subseteq X$ ($E \cap F = \emptyset$) existují disjunktní otevřené množiny $U, V \in \tau$ takové, že $E \subseteq U$ a $F \subseteq V$. Je-li prostor navíc $T_1$, nazývá se **$T_4$ prostor**.

Předchozí axiomy tvoří hierarchii $T_4 \implies T_{3\frac{1}{2}} \implies T_3 \implies T_2 \implies T_1 \implies T_0$. Pro ilustraci hranic platnosti těchto axiomů uvažujme šest reprezentativních topologických prostorů:

1. **Prostor $P_1$ (Indiskrétní):** $X = \{a, b\}$ s $\tau_{\text{ind}} = \{\emptyset, X\}$.
2. **Prostor $P_2$ (Pawlakova topologie):** $X = \{a, b, c\}$ s rozkladem $\mathcal{B} = \{\{a\}, \{b, c\}\}$ a $\tau_R = \{\emptyset, \{a\}, \{b, c\}, X\}$.
3. **Prostor $P_3$ (Sierpińského):** $X = \{0, 1\}$ s $\tau = \{\emptyset, \{1\}, \{0, 1\}\}$.
4. **Prostor $P_4$ (Kofinitní na $\mathbb{R}$):** $X = \mathbb{R}$, otevřené jsou $\emptyset$ a množiny s konečným doplňkem.
5. **Prostor $P_5$ (Standardní eukleidovský):** $(\mathbb{R}, d_2)$.
6. **Prostor $P_6$ (Diskrétní):** $X$ s $\tau_{\text{disk}} = \mathcal{P}(X)$.

Srovnání jejich oddělovacích vlastností a metrizovatelnosti je uvedeno v Tabulce 6.

| Prostor | Splněné axiomy | Porušené axiomy | Metrizovatelný? | Souvislost |
| :--- | :--- | :--- | :--- | :--- |
| $P_1$ | Žádný | $T_0, T_1, T_2, T_3, T_4$ | Ne | Souvislý |
| $P_2$ | Žádný | $T_0, T_1, T_2, T_3, T_4$ | Ne | Nesouvislý |
| $P_3$ | $T_0$ | $T_1, T_2, T_3, T_4$ | Ne | Souvislý |
| $P_4$ | $T_0, T_1$ | $T_2, T_3, T_4$ | Ne | Souvislý |
| $P_5$ | $T_0, T_1, T_2, T_3, T_{3\frac{1}{2}}, T_4$ | Žádný | Ano | Souvislý |
| $P_6$ | $T_0, T_1, T_2, T_3, T_{3\frac{1}{2}}, T_4$ | Žádný | Ano | Nesouvislý* |

*Tabulka 6: Oddělovací axiomy, metrizovatelnost a souvislost u vybraných prostorů.*

### Věta 5.1 (Nutná podmínka metrizovatelnosti)

Každý metrický prostor $(X, d)$ tvoří ve své indukované topologii $\tau_d$ Hausdorffův ($T_2$) prostor.

### Poznámka 5.1

Každý metrizovatelný prostor musí splňovat axiom $T_2$ (Hausdorffův). Pokud v prostoru existují dva různé body, které nelze oddělit disjunktními otevřenými množinami, neexistuje žádná metrika, která by danou topologii generovala.

### Poznámka 5.2 (Topologický význam Pawlakových aproximací)

Aproximační prostor $(U, R)$ generuje **Pawlakovu topologii** $\tau_R$ s bází tvořenou třídami ekvivalence $[x]_R$. Protože tyto třídy tvoří rozklad $U$, je každá otevřená množina v $\tau_R$ zároveň uzavřená (clopen).

Operace z teorie rough množin pro $A \subseteq U$ odpovídají standardním topologickým operacím:

- **Dolní aproximace = vnitřek:** $\underline{R}(A) = \{x \in U \mid [x]_R \subseteq A\} = \operatorname{int}(A)$.
- **Horní aproximace = uzávěr:** $\overline{R}(A) = \{x \in U \mid [x]_R \cap A \ne \emptyset\} = \operatorname{cl}(A)$.
- **Oblast nejistoty = hranice:** $BN_R(A) = \overline{R}(A) \setminus \underline{R}(A) = \partial A$.

**Souvislost a oddělitelnost v Pawlakově prostoru:**

- **Souvislost:** Prostor je souvislý pouze při jediné třídě ekvivalence (indiskrétní topologie). Při $2$ a více třídách je díky netriviálním clopen množinám **nesouvislý** (dokonce zcela nesouvislý).
- **Oddělitelnost:** Obsahuje-li jakákoliv třída více než jeden prvek, nelze tyto prvky oddělit otevřenou množinou a prostor nesplňuje ani axiom $T_0$ (ani $T_1, T_2$). Výjimkou je případ jednobodových tříd, kdy přechází v *diskrétní topologii* (ta je $T_2$ a metrizovatelná).

## 5.4 Spojitost zobrazení

V metrických prostorech definujeme spojitost pomocí vzdáleností ($\varepsilon$-$\delta$ kritérium). V topologických prostorech, kde vzdálenost nemáme, se spojitost definuje pomocí vzorů otevřených množin.

### Definice 5.12 (Spojité zobrazení)

Nechť $(X, \tau_X)$ a $(Y, \tau_Y)$ jsou topologické prostory. Zobrazení $f : X \to Y$ je **spojité**, pokud pro každou otevřenou množinu $V \in \tau_Y$ je její vzor $f^{-1}(V)$ otevřenou množinou v $X$ (tj. $f^{-1}(V) \in \tau_X$).

### Věta 5.2 (Ekvivalence spojitosti v metrickém prostoru)

V metrických prostorech $(X, d_X)$ a $(Y, d_Y)$ s indukovanými topologiemi je zobrazení $f : X \to Y$ spojité podle předchozí topologické definice právě tehdy, když platí klasická $\varepsilon$-$\delta$ podmínka:

$$\forall x \in X \, \forall \varepsilon > 0 \, \exists \delta > 0 : f(B_X(x, \delta)) \subseteq B_Y(f(x), \varepsilon).$$
