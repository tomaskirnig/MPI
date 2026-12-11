# 4 Metriky, ultrametriky a míry podobnosti

> Zdroj: Metriky_4.pdf

V této kapitole navážeme na koncepty algeber, svazů a fuzzy množin. Budeme zkoumat způsoby, jak matematicky formalizovat vzdálenost nebo naopak podobnost mezi objekty. Míry podobnosti a vzdálenosti představují základní nástroj pro porovnávání složitějších struktur (vektorů, řetězců, množin, grafů) a úzce souvisí jak s porovnáváním fuzzy množin, tak s hierarchickým uspořádáním objektů.

## 4.1 Metrický a ultrametrický prostor

### Definice 4.1 (Metrika, vzdálenost a metrický prostor)

Nechť $X$ je neprázdná množina. Zobrazení $d : X \times X \to \mathbb{R}$ se nazývá **metrika** na $X$ a hodnota $d(x, y)$ pro prvky $x, y \in X$ se nazývá jejich **vzdálenost**, pokud pro všechny prvky $x, y, z \in X$ splňuje následující axiomy:

1. **Nezápornost:** $d(x, y) \ge 0$,
2. **Totožnost:** $d(x, y) = 0 \iff x = y$,
3. **Symetrie:** $d(x, y) = d(y, x)$,
4. **Trojúhelníková nerovnost:** $d(x, y) \le d(x, z) + d(z, y)$.

Dvojice $(X, d)$ se nazývá **metrický prostor**. Pokud funkce $d$ splňuje vlastnosti (1), (3), (4) a ze slabší podmínky $x = y \implies d(x, y) = 0$ neplyne nutně zpětná implikace, nazývá se **pseudometrika**.

### Poznámka 4.1 (Redundance axiomu nezápornosti)

Axiom nezápornosti je nadbytečný, neboť vyplývá z ostatních axiomů. Z trojúhelníkové nerovnosti pro $z = x$: $d(x, x) \le d(x, y) + d(y, x)$. Díky totožnosti $d(x, x) = 0$ a symetrii $d(y, x) = d(x, y)$ dostáváme $0 \le 2d(x, y) \implies d(x, y) \ge 0$. V definicích se však ponechává pro názornost.

### Poznámka 4.2

V matematice je nezápornost ($d(x, y) \ge 0$) a symetrie ($d(x, y) = d(y, x)$) nezbytnými axiomy metriky. V informatice a praxi se však běžně setkáváme s funkcemi, které tyto axiomy porušují:

- **Záporné hodnoty (míry nepodobnosti, skóre, nákladové funkce):**
  - **Teorie grafů (Nejkratší cesty):** Uvažují se záporně ohodnocené hrany (např. Bellman-Fordův algoritmus), kde záporná „délka“ představuje zisk nebo úsporu energie.
  - **Míry založené na korelaci:** Při použití Pearsonova koeficientu $r \in [-1, 1]$ reprezentují záporné hodnoty nepodobnost ve smyslu inverzního chování.
- **Asymetrické metriky (Quasimetriky):** Někdy neplatí ani axiom symetrie ($d(x, y) \ne d(y, x)$). Taková funkce se v matematice a informatice nazývá **quasimetrika** (*quasi-metric*) nebo **asymetrická metrika**.
  - **Orientované grafy a navigace:** Cesta z bodu $A$ do $B$ může mít jinou délku/čas než z $B$ do $A$ (např. jednosměrné ulice, chůze do kopce vs. z kopce).
  - **Informační teorie:** Míry odlišnosti pravděpodobnostních rozdělení (např. *Kullback-Leiblerova divergence*) jsou přirozeně nesymetrické ($D_{KL}(P \parallel Q) \ne D_{KL}(Q \parallel P)$).

### Definice 4.2 (Ultrametrika)

Metrika $d$ na množině $X$ se nazývá **ultrametrika**, pokud pro všechny $x, y, z \in X$ splňuje **silnou trojúhelníkovou nerovnost**:

$$d(x, y) \le \max(d(x, z), d(y, z)).$$

Dvojice $(X, d)$ se nazývá **ultrametrický prostor**.

### Příklad 4.1 (Geometrická a hierarchická vlastnost ultrametriky)

Silná trojúhelníková nerovnost přímo implikuje, že v ultrametrickém prostoru je každý trojúhelník tvořený trojicí bodů $x, y, z$ **rovnoramenný** s kratší nebo stejně dlouhou základnou. Pro vzdálenosti mezi libovolnými třemi body platí, že dvě z nich jsou si rovny a třetí je menší nebo rovna těmto dvěma.

### Poznámka 4.3 (Vazba na stromové hierarchie a shlukování)

Ultrametriky mají úzkou vazbu na svazové struktury a stromy: pokud reprezentujeme objekty jako listy stromu a vzdálenost mezi libovolnými dvěma listy definujeme jako výšku nejmenšího podstromu (nejbližšího společného předka), ve kterém se tyto listy společně vyskytují, získaná míra vzdálenosti tvoří vždy ultrametriku. V datové analýze odpovídají ultrametriky výstupům hierarchického aglomerativního shlukování (dendrogramům).

### 4.1.1 Míry vzdálenosti na vybraných množinách

Vzdálenost lze formalizovat nejen na spojitých vektorových prostorech $\mathbb{R}^n$, ale i na diskrétních strukturách, jako jsou množiny, slova nebo grafy.

- **Minkowského vzdálenosti ($L_p$ metriky na $\mathbb{R}^n$):** Pro dva vektory $\mathbf{x} = (x_1, \dots, x_n)$ a $\mathbf{y} = (y_1, \dots, y_n) \in \mathbb{R}^n$ definujeme pro $p \ge 1$ třídu $L_p$ metrik předpisem:

  $$L_p(\mathbf{x}, \mathbf{y}) = \left( \sum_{i=1}^{n} |x_i - y_i|^p \right)^{\frac{1}{p}}.$$

  Významné případy:
  - **Manhattanská vzdálenost ($L_1$):** $L_1(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^{n} |x_i - y_i|$,
  - **Eukleidovská vzdálenost ($L_2$):** $L_2(\mathbf{x}, \mathbf{y}) = \sqrt{\sum_{i=1}^{n} (x_i - y_i)^2}$,
  - **Čebyševova vzdálenost ($L_\infty$):** $L_\infty(\mathbf{x}, \mathbf{y}) = \max_{i=1\dots n} |x_i - y_i|$.

- **Frakční vzdálenost ($L_p$ pro $0 < p < 1$):** Pro $p < 1$ funkce $L_p$ porušuje trojúhelníkovou nerovnost (např. v $\mathbb{R}^1$ pro $x = 0, z = 1, y = 2$ a $p = 0{,}5$ platí $d(0, 2) = 2^{1/0.5} = 4$, ale $d(0, 1) + d(1, 2) = 1 + 1 = 2$, tedy $4 \not\le 2$). Nejedná se proto o metriku, ale pouze o míru nepodobnosti.

  V datové analýze se používá ve vysokodimenzionálních prostorech ($n \gg 100$), protože běžné metriky ($L_1, L_2$) mají tendenci konvergovat k vyrovnaným vzdálenostem mezi všemi body. Volba frakčního $p < 1$ zvyšuje relativní kontrast mezi nejbližším a nejvzdálenějším sousedem.

- **Mahalanobisova vzdálenost:** Pro vektory $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$ a pozitivně definitní kovarianční matici $\mathbf{\Sigma}$ je definována jako:

  $$d_M(\mathbf{x}, \mathbf{y}) = \sqrt{(\mathbf{x} - \mathbf{y})^T \mathbf{\Sigma}^{-1} (\mathbf{x} - \mathbf{y})}.$$

  Tato vzdálenost odstraňuje závislost na měřítku a rotaci souřadného systému tím, že bere v úvahu různé rozptyly v jednotlivých dimenzích a korelaci mezi příznaky.

- **Jaccardova vzdálenost (množiny):** Pro dvě konečné neprázdné množiny $A, B \subseteq X$ je definována jako doplněk Jaccardova indexu pomocí symetrické diference $A \triangle B$:

  $$d_J(A, B) = 1 - \frac{|A \cap B|}{|A \cup B|} = \frac{|A \cup B| - |A \cap B|}{|A \cup B|} = \frac{|A \triangle B|}{|A \cup B|}.$$

  Pro $A = B = \emptyset$ se kladně definuje $d_J(\emptyset, \emptyset) = 0$.

- **Geodetická vzdálenost (grafy):** Pro uzly $u, v \in V$ v souvislém neorientovaném grafu $G = (V, E)$ je geodetická vzdálenost $d_G(u, v)$ definována jako délka (počet hran) nejkratší cesty $P$ spojující tyto uzly:

  $$d_G(u, v) = \min\{|P| \mid P \text{ je cesta mezi } u \text{ a } v \text{ v grafu } G \text{ a } |P| \text{ značí její počet hran}\}.$$

  Pokud cesty mezi $u$ a $v$ neexistují (nesouvislý graf), klade se $d_G(u, v) = \infty$.

- **Hammingova vzdálenost (slova):** Pro slova stejné délky $u, v \in \Sigma^n$ nad konečnou abecedou $\Sigma$ udává počet pozic, na kterých se znaky liší:

  $$d_H(u, v) = |\{i \in \{1, \dots, n\} \mid u_i \ne v_i\}|.$$

- **Editační vzdálenost (Levenshteinova):** Minimální počet úprav (vložení, smazání, zaměnění znaku) potřebný k převodu slova $u$ na $v$.

- **LCS vzdálenost (Indel vzdálenost):** Minimální počet operací vložení a smazání znaku (bez možnosti přepisování) potřebný k převodu slova $u$ na $v$:

  $$d_{LCS}(u, v) = |u| + |v| - 2 \cdot |LCS(u, v)|,$$

  kde $LCS(u, v)$ značí nejdelší společnou podsekvenci slov $u$ a $v$.

### Příklad 4.2 (Výpočet vzdáleností na vektorech)

Mějme vektory $\mathbf{x} = (1, 5)$ a $\mathbf{y} = (4, 1) \in \mathbb{R}^2$:

- $L_1(\mathbf{x}, \mathbf{y}) = |1 - 4| + |5 - 1| = 3 + 4 = 7$,
- $L_2(\mathbf{x}, \mathbf{y}) = \sqrt{(1 - 4)^2 + (5 - 1)^2} = \sqrt{9 + 16} = 5$,
- $L_\infty(\mathbf{x}, \mathbf{y}) = \max(|1 - 4|, |5 - 1|) = 4$.

### Příklad 4.3 (Výpočet vzdáleností na slovech)

Mějme slovo $u = \text{KOTEL}$ a $v = \text{VRTAL}$ (délky $|u| = |v| = 5$):

- **Hammingova vzdálenost:** $d_H(u, v) = 3$ (shoda na 3. a 5. pozici u písmen 'T' a 'L').
- **LCS vzdálenost:** Nejdelší společnou podsekvencí je $LCS(u, v) = \text{TL}$ (délka $|LCS| = 2$).

  $$d_{LCS}(u, v) = 5 + 5 - 2 \cdot 2 = 6.$$

- **Levenshteinova vzdálenost:** $d_{Lev}(u, v) = 3$ (zaměnění $\text{K} \to \text{V}$, $\text{O} \to \text{R}$, $\text{E} \to \text{A}$).

## 4.2 Míry podobnosti a nepodobnosti

Zatímco vzdálenost (metrika) měří odlišnost a nabývá hodnot v intervalu $[0, \infty)$, míra podobnosti měří příbuznost či podobnost prvků – čím vyšší hodnota, tím jsou si objekty podobnější. Na rozdíl od metriky nemusí být funkce podobnosti nezáporná a její obor hodnot může zahrnovat i záporná čísla (např. interval $[-1, 1]$ nebo $(-\infty, \infty)$).

### Definice 4.3 (Míra podobnosti)

Nechť $X$ je neprázdná množina. Zobrazení $s : X \times X \to \mathbb{R}$ se nazývá **míra podobnosti** (*similarity measure*) na $X$, pokud pro všechny prvky $x, y \in X$ splňuje následující axiomy:

1. **Symetrie:** $s(x, y) = s(y, x)$,
2. **Totožnost:** $s(x, y) = s(x, x) \iff x = y$,
3. **Omezenost vlastní podobností:** $s(x, y) \le s(x, x)$,
4. **Nezápornost vlastní podobností:** $0 \le s(x, x)$.

### Poznámka 4.4

V praxi některé běžně užívané míry podobnosti (např. kosinová podobnost) splňují axiom totožnosti pouze na třídách ekvivalence (např. rovnoběžné vektory různé délky), což odpovídá zjemněnému pohledu na rovnost objektů v daném aplikačním kontextu.

### Definice 4.4 (Míra nepodobnosti)

Nechť $X$ je neprázdná množina. Zobrazení $D : X \times X \to \mathbb{R}_{\ge 0}$ se nazývá **míra nepodobnosti** (*dissimilarity measure*) na $X$, pokud pro všechny prvky $x, y \in X$ splňuje následující axiomy:

1. **Nezápornost:** $D(x, y) \ge 0$,
2. **Totožnost:** $D(x, y) = 0 \iff x = y$,
3. **Symetrie:** $D(x, y) = D(y, x)$.

### Poznámka 4.5

Nepodobnost představuje slabší koncept než metrika: vyžaduje nezápornost, totožnost i symetrii, ale nemusí splňovat trojúhelníkovou nerovnost. Každá metrika je tedy nepodobností, ale ne každá nepodobnost je metrikou.

### 4.2.1 Příklady míry podobnosti

- **Skalární součin (Neomezená míra):** Pro vektory $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$ je základní mírou podobnosti jejich skalární součin:

  $$s_{dot}(\mathbf{x}, \mathbf{y}) = \mathbf{x} \cdot \mathbf{y} = \sum_{i=1}^{n} x_i y_i.$$

  Nabývá hodnot v intervalu $(-\infty, \infty)$ a demonstruje, že podobnost nemusí být ohraničena.

- **Kosinová podobnost:** Normalizovaný skalární součin měřící kosinus úhlu mezi dvěma nenulovými vektory $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$:

  $$s_{cos}(\mathbf{x}, \mathbf{y}) = \frac{\mathbf{x} \cdot \mathbf{y}}{\|\mathbf{x}\|_2 \|\mathbf{y}\|_2} = \frac{\sum_{i=1}^{n} x_i y_i}{\sqrt{\sum_{i=1}^{n} x_i^2} \sqrt{\sum_{i=1}^{n} y_i^2}}.$$

  Pro obecné vektory z $\mathbb{R}^n$ nabývá hodnot z intervalu $[-1, 1]$, pro nezáporné vektory $\mathbb{R}^n_{\ge 0}$ nabývá hodnot z intervalu $[0, 1]$.

- **Pearsonova korelační podobnost:** Měří míru lineární závislosti mezi dvěma náhodnými veličinami nebo vektory vlastností $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n$. Je definována jako:

  $$s_{corr}(\mathbf{x}, \mathbf{y}) = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^{n} (x_i - \bar{x})^2} \sqrt{\sum_{i=1}^{n} (y_i - \bar{y})^2}},$$

  kde $\bar{x}, \bar{y}$ jsou průměrné hodnoty složek daných vektorů. Jedná se o podobnost vyjadřující shodu v trendech vlastností objektů. Nabývá hodnot v intervalu $[-1, 1]$, kde hodnota $1$ značí přímou lineární závislost, $0$ nekorelovanost a $-1$ inverzní závislost.

- **Jaccardova podobnost (Jaccardův index):** Pro dvě konečné neprázdné množiny $A, B \subseteq X$ udává poměr velikosti jejich průniku k velikosti jejich sjednocení:

  $$s_J(A, B) = \frac{|A \cap B|}{|A \cup B|}.$$

  Pro $A = B = \emptyset$ klademe $s_J(\emptyset, \emptyset) = 1$. Nabývá hodnot v intervalu $[0, 1]$, kde hodnota $1$ značí totožné množiny a $0$ disjunktní množiny.

- **Sørensen-Diceova podobnost (Diceův koeficient):** Pro dvě konečné neprázdné množiny $A, B \subseteq X$ je definována jako dvojnásobek průniku lomený součtem jejich velikostí:

  $$s_{Dice}(A, B) = \frac{2 \cdot |A \cap B|}{|A| + |B|}.$$

  Nabývá hodnot v intervalu $[0, 1]$. Na rozdíl od Jaccardovy podobnosti dává vyšší váhu společným prvkům (průniku), což je výhodné v úlohách s vysokou řídkostí (např. v bioinformatice při porovnávání řetězců DNA nebo při porovnávání shluků).

- **Růžičkova podobnost (Vážený Jaccardův index):** Pro nezáporné vektory $\mathbf{x}, \mathbf{y} \in \mathbb{R}^n_{\ge 0}$ zavedeme podobnost předpisem:

  $$s_R(\mathbf{x}, \mathbf{y}) = \frac{\sum_{i=1}^{n} \min(x_i, y_i)}{\sum_{i=1}^{n} \max(x_i, y_i)}.$$

### Poznámka 4.6

Pokud vektory $\mathbf{x}, \mathbf{y}$ reprezentují stupně příslušnosti prvků $u_i \in U$ do fuzzy množin $A, B$ (tj. $x_i = A(u_i)$ a $y_i = B(u_i)$), pak operace $\min(x_i, y_i)$ odpovídá průniku fuzzy množin a $\max(x_i, y_i)$ jejich sjednocení. Růžičkova podobnost je tak přímým zobecněním Jaccardova indexu pro fuzzy množiny s oborem hodnot $[0, 1]$.

### Poznámka 4.7

I přes odlišný původ jsou si Pearsonův koeficient a kosinová podobnost matematicky velice blízké:

- **Pearsonův koeficient ($r$):** Karl Pearson (1896, biometrie/statistika) – míra lineární závislosti náhodných veličin.
- **Kosinová podobnost ($s_{cos}$):** Gerard Salton (60.–70. léta 20. st., informatika) – míra podobnosti vektorů dokumentů.

Geometricky platí, že **Pearsonův koeficient je roven kosinové podobnosti vycentrovaných vektorů**:

$$\tilde{\mathbf{x}} = \mathbf{x} - \bar{x}\mathbf{1}, \quad \tilde{\mathbf{y}} = \mathbf{y} - \bar{y}\mathbf{1}.$$

Dosazením vycentrovaných vektorů $\tilde{\mathbf{x}}, \tilde{\mathbf{y}}$ do vzorce kosinové podobnosti dostáváme:

$$s_{cos}(\tilde{\mathbf{x}}, \tilde{\mathbf{y}}) = \frac{\tilde{\mathbf{x}} \cdot \tilde{\mathbf{y}}}{\|\tilde{\mathbf{x}}\|_2 \|\tilde{\mathbf{y}}\|_2} = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^{n} (x_i - \bar{x})^2} \sqrt{\sum_{i=1}^{n} (y_i - \bar{y})^2}} = \frac{n \cdot Cov(x, y)}{(\sqrt{n} \cdot \sigma_x) \cdot (\sqrt{n} \cdot \sigma_y)} = \frac{n \cdot Cov(x, y)}{n \cdot \sigma_x \sigma_y} = \frac{Cov(x, y)}{\sigma_x \sigma_y} = r_{x,y}. \tag{1}$$

## 4.3 Přechod mezi podobností a vzdáleností

Při převodu mezi podobností $s(x, y)$ a nepodobností/vzdáleností $d(x, y)$ volíme transformaci podle toho, zda jsou veličiny ohraničené (normalizované), či nikoliv.

### 4.3.1 Přechod z normalizované podobnosti $s$ na obecně nepodobnost $d$

Pro normalizovanou podobnost $s(x, y) \in [0, 1]$ lze na nepodobnost (a někdy i na vzdálenost) $d(x, y)$ přejít pomocí několika standardních vztahů:

- **Lineární doplněk:** $d(x, y) = 1 - s(x, y) \in [0, 1]$ pro $s(x, y) \in [0, 1]$
- **Inverzní transformace:** $d(x, y) = \frac{1 - s(x, y)}{s(x, y)} \in [0, \infty)$ pro $s(x, y) \in (0, 1]$
- **Logaritmická transformace:** $d(x, y) = -\ln(s(x, y)) \in [0, \infty)$ pro $s(x, y) \in (0, 1]$
- **Odmocnina z lineárního doplňku:** $d(x, y) = \sqrt{1 - s(x, y)} \in [0, 1]$ pro $s(x, y) \in [0, 1]$

### 4.3.2 Přechod z neomezené vzdálenosti $d \in [0, \infty)$ na podobnost $s \in (0, 1]$

Pro neomezenou nezápornou vzdálenost $d(x, y)$ používáme transformace, které nevyžadují znalost horní meze:

- **Exponenciální transformace:** $s(x, y) = e^{-d(x,y)}$
- **Převrácená hodnota (racionální):** $s(x, y) = \frac{1}{1 + d(x, y)}$
- **Gaussovská (RBF) transformace:** $s(x, y) = \exp\left(-\frac{d(x, y)^2}{2\sigma^2}\right)$, kde $\sigma > 0$ řídí šířku pásma.

### 4.3.3 Speciální případy a normalizace

- **Kosinová podobnost $s_{cos} \in [-1, 1]$:** Jelikož nabývá i záporných hodnot, převádí se na normalizovanou nepodobnost $D(x, y) \in [0, 1]$ jako:

  $$D_{cos}(x, y) = \frac{1 - s_{cos}(x, y)}{2}.$$

- **Normalizace vzdálenosti z $d \in [0, d_{max}]$ na $d_{norm} \in [0, 1]$:** Známe-li maximální možnou vzdálenost $d_{max}$, přejdeme na $d_{norm}(x, y) = \frac{d(x, y)}{d_{max}}$. Následně lze použít lineární přechod $s(x, y) = 1 - d_{norm}(x, y)$.
