# 📐 MPI — Kompletní přehled vzorců

---

# 🔴 ČÁST A: Vzorce pro příklady z `test_priprava/` (Písemná práce 2)

*(Zahrnuje všechny 3 varianty z `t1/t2`, `test1/test2`, `petr1/petr2`.)*

## Příklad 1 — Hyperkoule $K_D(r)$ a hyperkrychle $C_D(r) = [-r, r]^D$

- **Objem hyperkoule** (pro sudé $D$ zadané v testu; obecně přes $\Gamma$):
  $$V(K_D(r)) = \frac{\pi^{D/2}}{(D/2)!}\, r^D = \frac{\pi^{D/2}}{\Gamma\!\left(\frac{D}{2} + 1\right)}\, r^D$$
- **Objem hyperkrychle $C_D(r) = [-r, r]^D$** *(POZOR: délka hrany je $2r$, ne $r$!)*:
  $$V(C_D(r)) = (2r)^D$$
- **Poměr koule / krychle** *($r^D$ se zkrátí)*:
  $$\frac{V(K_D(r))}{V(C_D(r))} = \frac{\pi^{D/2}}{(D/2)!\, 2^D}$$
- **Podíl vnitřního jádra** *(stejný vzorec pro kouli $K_D$ i krychli $C_D$!)*:
  $$\frac{V(K_D(r-\varepsilon))}{V(K_D(r))} = \frac{V(C_D(r-\varepsilon))}{V(C_D(r))} = \left(\frac{r - \varepsilon}{r}\right)^D = \left(1 - \frac{\varepsilon}{r}\right)^D$$
- **Podíl vnější slupky tloušťky $\varepsilon$** *(pro kouli i krychli)*:
  $$\frac{V(K_D(r)) - V(K_D(r-\varepsilon))}{V(K_D(r))} = \frac{V(C_D(r)) - V(C_D(r-\varepsilon))}{V(C_D(r))} = 1 - \left(1 - \frac{\varepsilon}{r}\right)^D$$

---

## Příklad 2 — PCA přes Gramovu matici $G = \tilde{X}^T \tilde{X}$ *(pouze centrovaná data)*

1. **Sloupcové průměry:**
   $$\mu_j = \frac{1}{N}\sum_{i=1}^N X_{ij}$$
2. **Centrovaná matice $\tilde{X}$:** $\tilde{X}_{ij} = X_{ij} - \mu_j$ *(od každého sloupce odečti jeho průměr)*.
3. **Gramova matice:**
   $$G = \tilde{X}^T \tilde{X} \qquad \text{(v Písemné práci 2 BEZ dělení } N-1\text{)}$$
4. **Vlastní čísla $\lambda_1 > \lambda_2$:**
   $$\det(G - \lambda I) = 0 \qquad \text{(kontrola: } \lambda_1 + \lambda_2 = \operatorname{tr}(G),\; \lambda_1 \lambda_2 = \det(G)\text{)}$$
5. **Singulární čísla $\sigma_1 \ge \sigma_2$:**
   $$\sigma_i = \sqrt{\lambda_i(G)}$$
6. **Jednotkový 1. hlavní směr $v_1$:**
   - Vyřeš $(G - \lambda_1 I) v = 0$ *(zvol volnou složku, např. $1$)*.
   - Znormuj: $v_1 = \dfrac{v}{\|v\|}$, kde $\|v\| = \sqrt{\sum_k v_k^2}$.
   - **Znaménko:** první nenulová složka musí být kladná *(jinak vynásob $-1$)*.
7. **Projekce do 1D** *(POZOR: rozměr $(N\times 2)\cdot(2\times 1) = N\times 1$, tedy **1 sloupec**!)*:
   $$Y = \tilde{X} v_1$$
8. **Podíl vysvětleného rozptylu $\operatorname{CEVR}(1)$:**
   $$\operatorname{CEVR}(1) = \frac{\lambda_1}{\lambda_1 + \lambda_2} \qquad \left(\text{obecně } \operatorname{CEVR}(k) = \frac{\sum_{i=1}^k \lambda_i}{\sum_{i=1}^D \lambda_i}\right)$$

---

## Příklad 3 — Konečná topologie $(X, \tau)$

- **Uzavřené množiny:** $\mathcal{F} = \{X \setminus U \mid U \in \tau\}$ *(doplňky všech otevřených)*.
- **Vnitřek:** $\operatorname{int}(A) = \bigcup \{U \in \tau \mid U \subseteq A\}$ *(největší otevřená podmnožina uvnitř $A$)*.
- **Uzávěr:** $\operatorname{cl}(A) = \bigcap \{F \in \mathcal{F} \mid A \subseteq F\}$ *(nejmenší uzavřená nadmnožina obsahující $A$)*.
- **Hranice:**
  $$\partial A = \operatorname{cl}(A) \setminus \operatorname{int}(A)$$
- **Minimální otevřené okolí bodu $x$:**
  $$V_x = \bigcap \{U \in \tau \mid x \in U\} \qquad \text{(nejmenší otevřená obsahující } x\text{)}$$
- **Oddělovací axiomy (pro všechna $x \neq y$):**
  - **$T_0$:** $\exists U \in \tau$ obsahující přesně jeden z $x, y$ *(v konečném $X \iff V_x \neq V_y$)*.
  - **$T_1$:** $\forall x \neq y\ \exists U \in \tau : x \in U \land y \notin U$ *(ekvivalentně: každé $\{x\}$ je uzavřené)*.
  - **$T_2$ (Hausdorff):** $\forall x \neq y\ \exists U, V \in \tau : x \in U,\; y \in V,\; U \cap V = \emptyset$.
- **Metrizovatelný:** pro **konečné** $X$ platí: $\text{metrizovatelný} \iff T_2 \iff T_1 \iff \tau = \mathcal{P}(X)$ *(diskrétní topologie)*. Obecně: $\text{metrika} \implies T_2 \implies T_1 \implies T_0$.
- **Souvislý:** neexistují neprázdné disjunktní $U, V \in \tau$ s $U \cup V = X$ *(ekvivalentně: jediné clopen množiny jsou $\emptyset$ a $X$)*.

---

## Příklad 4 — Kontingenční tabulka, entropie, MI, NMI, nezávislost

*(Základ vždy $\log_2$ [bit], konvence $0\log_2 0 = 0$; na kalkulačce $\log_2 p = \frac{\ln p}{\ln 2}$.)*

### Tabulky pravděpodobností
- **Celkový počet:** $N = \sum_{x, y} n_{y, x}$
- **Sdružená pravděpodobnost:** $p(x, y) = \dfrac{n_{y, x}}{N}$
- **Marginální:** $p_X(x) = \sum_y p(x, y)$ *(součet sloupce)*, $\quad p_Y(y) = \sum_x p(x, y)$ *(součet řádku)*, $\quad$ roh $= 1$.
- **Podmíněná:** $p(y \mid x) = \dfrac{p(x, y)}{p_X(x)}$ *(každý sloupec se sčítá do $1$)*.

### Entropie *(v testech se objevují OBĚ cesty — A i B)*
- **Marginální entropie:**
  $$H(X) = -\sum_x p_X(x)\log_2 p_X(x), \qquad H(Y) = -\sum_y p_Y(y)\log_2 p_Y(y)$$
- **Cesta A — přes tabulku $p(y \mid x)$** *(varianta `t2`)*:
  $$H(Y \mid X = x) = -\sum_y p(y \mid x)\log_2 p(y \mid x)$$
  $$H(Y \mid X) = \sum_x p_X(x)\, H(Y \mid X = x)$$
- **Cesta B — přes sdruženou entropii a řetízkové pravidlo** *(varianty `test1`, `petr1`)*:
  $$H(X, Y) = -\sum_{x, y} p(x, y)\log_2 p(x, y)$$
  $$H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$$
  $$\implies H(Y \mid X) = H(X, Y) - H(X), \qquad H(X \mid Y) = H(X, Y) - H(Y)$$

### MI, NMI a nezávislost
- **Vzájemná informace (MI):**
  $$I(X; Y) = H(Y) - H(Y \mid X) = H(X) - H(X \mid Y) = H(X) + H(Y) - H(X, Y)$$
- **Normalizovaná vzájemná informace (NMI — kurzový vzorec):**
  $$\operatorname{NMI}(X, Y) = \frac{2\, I(X; Y)}{H(X) + H(Y)} \in [0, 1]$$
- **Test nezávislosti:**
  $$X \perp Y \iff I(X; Y) = 0 \iff \forall x, y:\; p(x, y) = p_X(x)\, p_Y(y)$$

---

# 🔵 ČÁST B: Zbytek vzorců z `materialy/` (Cv. 1–8)

*(Doplňuje vše z přednášek a cvičení, co nebylo pokryto v Části A.)*

## B1 — Cv. 1: Relace, posety, svazy, algebry

### Relace a uzávěry relací
- **Vlastnosti binární relace $R$ na $X$:** RE ($xRx$), IR ($\neg xRx$), SY ($xRy \Rightarrow yRx$), AS ($xRy \Rightarrow \neg yRx$), AN ($xRy \land yRx \Rightarrow x=y$), TR ($xRy \land yRz \Rightarrow xRz$), ÚP ($xRy \lor yRx$).
- **Uzávěry:** $\operatorname{Re}(R) = R \cup \operatorname{id}_X$, $\;\operatorname{Sy}(R) = R \cup R^{-1}$, $\;\operatorname{Tr}(R) = \bigcup_{i=1}^{|X|} R^i$.
- **Tolerance** = RE + SY; **Ekvivalence $\varepsilon$** = RE + SY + TR; třída $[a]_\varepsilon = \{x \mid (a,x)\in\varepsilon\}$, faktorová množina $X/\varepsilon$.
- **Složení:** $(x, z) \in R_1 \circ R_2 \iff \exists y : x R_1 y \land y R_2 z$.

### Posety, svazy a Booleova algebra
- **Poset $(P, \le)$:** RE + AN + TR. $\inf A = \max\{\text{dolní závory } A\}$, $\sup A = \min\{\text{horní závory } A\}$.
- **Svaz dělitelů $(D_n, \mid)$:** $a \wedge b = \gcd(a,b)$, $a \vee b = \operatorname{lcm}(a,b)$; komplementární $\iff n$ je bezčtvercové.
- **Svaz $(L, \wedge, \vee)$:** komutativní, asociativní, idempotentní + **absorpce**: $a \wedge (a \vee b) = a$, $a \vee (a \wedge b) = a$. Propojení: $a \le b \iff a \wedge b = a \iff a \vee b = b$.
- **Klasifikace svazů:**
  - **Modulární:** $a \le c \implies a \vee (b \wedge c) = (a \vee b) \wedge c$ $\iff$ neobsahuje podsvaz $N_5$ (pentagon).
  - **Distributivní:** $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$ $\iff$ neobsahuje $N_5$ ani $M_3$ (diamant).
  - **Komplementární:** $\forall a\ \exists a': a \wedge a' = 0 \land a \vee a' = 1$.
  - **Booleova algebra:** distributivní + komplementární (ohraničený) svaz.

### Algebry, grupy, okruhy, tělesa, vektorový prostor
- **Hierarchie 1 operace $(G, \circ)$:** Grupoid (UZ) $\to$ Pologrupa (+AS) $\to$ Monoid (+EJ $e$) $\to$ Grupa (+IN $a^{-1}$) $\to$ Abelova grupa (+KO).
- **Podgrupa $H \subseteq G$ ($H \neq \emptyset$):** $\forall a,b \in H : a \circ b^{-1} \in H$ *(pro konečné $H$ stačí UZ $a\circ b \in H$)*.
- **Lagrangeova věta:** $\operatorname{ord}(a) \mid |G|$ a $|H| \mid |G|$, kde $\operatorname{ord}(a) = \min\{n \ge 1 : a^n = e\}$.
- **Hierarchie 2 operací $(R, +, \cdot)$:**
  - **Okruh:** $(R,+)$ Abelova grupa, $(R,\cdot)$ pologrupa, oboustranná distributivita. **Unitární:** má $1 \neq 0$.
  - **Dělitel nuly:** $a \neq 0, b \neq 0 : a\cdot b = 0$.
  - **Obor integrity:** komutativní unitární okruh bez dělitelů nuly.
  - **Těleso / Pole:** $(F,+)$ a $(F\setminus\{0\}, \cdot)$ jsou Abelovy grupy. **Pravidlo $\mathbb{Z}_n$:** těleso $\mathbb{F}_p \iff n = p$ prvočíslo.
- **Homomorfismus:** $h(a \circ_A b) = h(a) \circ_B h(b)$. **Kongruence:** ekvivalence zachovávající operace ($a \equiv b \pmod p \iff p \mid a-b$).
- **Podprostor VP $U \subseteq V$:** $U \neq \emptyset$, $u+v \in U$, $\alpha \cdot u \in U$. Binární VP $GF(2)^n$: $|GF(2)^n| = 2^n$, $\dim = n$.

---

## B2 — Cv. 2: FCA, uzávěry a asociační pravidla

- **Uzávěrový systém $\mathcal{C} \subseteq 2^X$:** $X \in \mathcal{C}$ a uzavřenost na libovolné průniky ($\bigcap \mathcal{S} \in \mathcal{C}$).
- **Uzávěrový operátor $\operatorname{cl}$:** extenzivita ($Y \subseteq \operatorname{cl}(Y)$), monotonie ($Y \subseteq Z \Rightarrow \operatorname{cl}(Y) \subseteq \operatorname{cl}(Z)$), idempotence ($\operatorname{cl}(\operatorname{cl}(Y)) = \operatorname{cl}(Y)$).
- **Převod systém $\leftrightarrow$ operátor:**
  $$\operatorname{cl}_{\mathcal{C}}(Y) = \bigcap \{Z \in \mathcal{C} \mid Y \subseteq Z\}, \qquad \mathcal{C}_{\operatorname{cl}} = \{Y \subseteq X \mid \operatorname{cl}(Y) = Y\}$$
- **Šipkové operátory v kontextu $(G, M, I)$:**
  $$A^\uparrow = \{m \in M \mid \forall g \in A : (g, m) \in I\}, \qquad B^\downarrow = \{g \in G \mid \forall m \in B : (g, m) \in I\}$$
- **Formální koncept:** $(A, B)$ s $A^\uparrow = B$ a $B^\downarrow = A$; uspořádání $(A_1, B_1) \le (A_2, B_2) \iff A_1 \subseteq A_2 \iff B_2 \subseteq B_1$.
- **Infimum a supremum v konceptuálním svazu:**
  $$\bigwedge_{j} (A_j, B_j) = \left(\bigcap_j A_j,\; \left(\bigcup_j B_j\right)^{\downarrow\uparrow}\right), \qquad \bigvee_{j} (A_j, B_j) = \left(\left(\bigcup_j A_j\right)^{\uparrow\downarrow},\; \bigcap_j B_j\right)$$
- **Asociační pravidlo $X \Rightarrow Y$ ($X \cap Y = \emptyset$):**
  $$\operatorname{supp}(X \Rightarrow Y) = \frac{|(X \cup Y)^\downarrow|}{|G|}, \qquad \operatorname{conf}(X \Rightarrow Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X)}, \qquad \operatorname{lift}(X \Rightarrow Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X)\operatorname{supp}(Y)}$$
  *($\operatorname{lift} > 1$ pozitivní vazba, $= 1$ nezávislost, $< 1$ negativní vazba.)*

---

## B3 — Cv. 3: Fuzzy množiny a Rough sets

### Fuzzy množiny ($\mu_A : U \to [0, 1]$)
- **Nosič / Jádro / Výška / $\alpha$-řez:**
  $$\operatorname{supp}(A) = \{x \mid \mu_A(x) > 0\}, \quad \operatorname{core}(A) = \{x \mid \mu_A(x) = 1\}, \quad h(A) = \max_x \mu_A(x), \quad A_\alpha = \{x \mid \mu_A(x) \ge \alpha\}$$
- **Lichoběžníková funkce $(a, b, c, d)$:**
  $$\mu_A(x) = \begin{cases} 0 & x < a \text{ nebo } x > d \\ \frac{x-a}{b-a} & a \le x < b \\ 1 & b \le x \le c \\ \frac{d-x}{d-c} & c < x \le d \end{cases}, \qquad A_\alpha = \bigl[a + \alpha(b-a),\; d - \alpha(d-c)\bigr]$$
- **Operace ($a = \mu_A(x),\; b = \mu_B(x)$, doplněk $\mu_{\bar{A}} = 1 - a$):**

| Logika | Průnik (t-norma $T(a,b)$) | Sjednocení (s-norma $S(a,b)$) |
| :--- | :--- | :--- |
| **Zadehova (standardní)** | $\min(a, b)$ | $\max(a, b)$ |
| **Algebraická (součinová)** | $a \cdot b$ | $a + b - a b$ |
| **Łukasiewiczova** | $\max(0,\; a + b - 1)$ | $\min(1,\; a + b)$ |
| **Drastická** | $\min(a,b)$ pro $\max=1$, jinak $0$ | $\max(a,b)$ pro $\min=0$, jinak $1$ |

- **Princip rozšíření ($f : U \to V$):** $\mu_{f(A)}(y) = \max_{x : f(x) = y} \mu_A(x)$ *(jinak $0$)*.

### Rough sets (Hrubé množiny)
- **Nerozlišitelnost:** $R_B = \{(x,y) \in U^2 \mid \forall a \in B : a(x) = a(y)\}$; třídy $[x]_B$ tvoří rozklad $U / R_B$.
- **Aproximace a hranice:**
  $$B_* X = \{x \mid [x]_B \subseteq X\}, \qquad B^* X = \{x \mid [x]_B \cap X \neq \emptyset\}, \qquad \operatorname{BN}_B(X) = B^* X \setminus B_* X$$
- **Přesnost a hrubost:**
  $$\alpha_B(X) = \frac{|B_* X|}{|B^* X|}, \qquad \rho_B(X) = 1 - \alpha_B(X)$$
- **Pozitivní oblast a míra závislosti (rozhodovací atribut $d$):**
  $$\operatorname{POS}_B(d) = \bigcup_{X \in U/d} B_* X, \qquad \gamma_B(d) = \frac{|\operatorname{POS}_B(d)|}{|U|}$$
- **Matice a funkce rozlišitelnosti, redukty, jádro:**
  $$m_{ij} = \{a \in C \mid a(x_i) \neq a(x_j)\} \text{ pro } d(x_i) \neq d(x_j), \qquad f_d = \bigwedge_{d(x_i)\neq d(x_j)} \left(\bigvee_{a \in m_{ij}} a\right)$$
  Převod $f_d$ na minimální DNF $\to$ každý konjunkt = redukt $R \in \operatorname{RED}$; $\;\operatorname{CORE} = \bigcap_{R \in \operatorname{RED}} R$.
- **QuickReduct:** začni $R = \emptyset$, opakovaně přidej $a^* = \arg\max_{a \in C\setminus R} \gamma_{R \cup \{a\}}(d)$, dokud $\gamma_R(d) < \gamma_C(d)$.

---

## B4 — Cv. 4: Metriky, podobnosti a převody

### Axiomy
- **Metrika $d$:** (1) $d(x,y) \ge 0$, (2) $d(x,y) = 0 \iff x = y$, (3) $d(x,y) = d(y,x)$, (4) $d(x,y) \le d(x,z) + d(z,y)$.
- **Varianty:** **Pseudometrika** ($x=y \Rightarrow d=0$, bez $\Leftarrow$); **Kvazimetrika** (bez symetrie); **Nepodobnost** (bez $\triangle$-nerovnosti); **Ultrametrika** ($d(x,y) \le \max\{d(x,z), d(y,z)\}$).
- **Podobnost $s$:** $s(x,y) = s(y,x)$, $\;s(x,y) \le s(x,x)$, $\;s(x,y) = s(x,x) \iff x = y$, $\;0 \le s(x,x)$.

### Vzdálenosti (metriky)
- **Minkowského ($L_p$, $p \ge 1$):** $L_p(x,y) = \left(\sum_{i=1}^n |x_i - y_i|^p\right)^{1/p}$ *(pro $0 < p < 1$ porušuje $\triangle$-nerovnost!)*.
  - $L_1$ (Manhattan): $\sum |x_i - y_i|$; $\;L_2$ (Eukleidovská): $\sqrt{\sum (x_i - y_i)^2}$; $\;L_\infty$ (Čebyševova): $\max_i |x_i - y_i|$. Platí $L_1 \ge L_2 \ge \dots \ge L_\infty$.
- **Mahalanobisova:** $d_M(x, y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}$.
- **Jaccardova vzdálenost množin:** $d_J(A, B) = 1 - \dfrac{|A \cap B|}{|A \cup B|} = \dfrac{|A \triangle B|}{|A \cup B|}$.
- **Řetězce:** Hamming $d_H(u,v) = |\{i : u_i \neq v_i\}|$; $\;$LCS (Indel): $d_{\text{LCS}}(u,v) = |u| + |v| - 2|\operatorname{LCS}(u,v)|$; $\;$Levenshtein (insert/delete/subst). Pro stejné délky: $d_{\text{Lev}} \le d_H \le d_{\text{LCS}}$.
- **Diskrétní metrika:** $d(x,y) = 0$ pro $x=y$, jinak $1$. **Geodetická (graf):** délka nejkratší cesty.

### Podobnosti
- **Skalární součin:** $s_{\text{dot}}(x,y) = x \cdot y$.
- **Kosinová:** $s_{\cos}(x,y) = \dfrac{x \cdot y}{\|x\|_2 \|y\|_2} \in [-1, 1]$.
- **Pearsonova korelace:** $r_{x,y} = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2}\sqrt{\sum (y_i - \bar{y})^2}} = s_{\cos}(\tilde{x}, \tilde{y}) \in [-1, 1]$.
- **Jaccardova:** $s_J(A,B) = \dfrac{|A \cap B|}{|A \cup B|}$. **Diceova:** $s_{\text{Dice}}(A,B) = \dfrac{2|A \cap B|}{|A| + |B|}$ *(vektory: $\dfrac{2\sum \min(x_i,y_i)}{\sum (x_i+y_i)}$)*.
- **Růžičkova ($x,y \ge 0$):** $s_R(x,y) = \dfrac{\sum \min(x_i,y_i)}{\sum \max(x_i,y_i)}$. *(Tanimotova množin: $\frac{|A\cap B|}{|A|+|B|-|A\cap B|}$.)*

### Převody podobnost $\leftrightarrow$ vzdálenost
- **$s \in [0, 1]$ (resp. $(0,1]$) $\to d$:** $\;1 - s$, $\;\dfrac{1 - s}{s}$, $\;-\ln(s)$, $\;\sqrt{1 - s}$.
- **$s_{\cos} \in [-1, 1] \to D_{\cos} \in [0, 1]$:** $D_{\cos}(x,y) = \dfrac{1 - s_{\cos}(x,y)}{2}$.
- **$d \in [0, \infty) \to s \in (0, 1]$:** $\;e^{-d}$, $\;\dfrac{1}{1 + d}$, $\;$Gaussovo jádro (RBF): $\exp\!\left(-\dfrac{d^2}{2\sigma^2}\right)$.
- **Omezená $d \in [0, d_{\max}]$:** $d_{\text{norm}} = \dfrac{d}{d_{\max}}$, $\;s = 1 - d_{\text{norm}}$.

---

## B5 — Cv. 5: Metrické a topologické prostory *(doplněk k Příkladu 3)*

- **Koule, sféra, průměr v $(X, d)$:**
  - Otevřená koule $B(x,r) = \{y : d(x,y) < r\}$, uzavřená $K(x,r) = \{y : d(x,y) \le r\}$, sféra $S(x,r) = \{y : d(x,y) = r\}$, ryzí okolí $P(x,\varepsilon) = B(x,\varepsilon)\setminus\{x\}$, průměr $\operatorname{diam}(A) = \sup_{x,y\in A} d(x,y)$.
- **Axiomy topologie $\tau$:** (1) $\emptyset, X \in \tau$, (2) libovolné sjednocení $\in \tau$, (3) konečný průnik $\in \tau$.
- **Hromadný bod ($x \in A'$):** každé ryzí okolí $P(x)$ protíná $A$ ($P(x) \cap A \neq \emptyset$).
- **Izolovaný bod ($x \in \operatorname{Iso}(A)$):** $x \in A$ a $\exists V(x) : V(x) \cap A = \{x\}$.
- **Pawlakova topologie $\tau_R$** (báze $U/R$, vše otevřené je clopen): $\underline{R}(A) = \operatorname{int}(A)$, $\overline{R}(A) = \operatorname{cl}(A)$, $\operatorname{BN}_R(A) = \partial A$.
- **Vyšší oddělovací axiomy:** $T_4 \Rightarrow T_{3\frac{1}{2}} \Rightarrow T_3 \Rightarrow T_2 \Rightarrow T_1 \Rightarrow T_0$.
- **Spojitost $f : (X, \tau_X) \to (Y, \tau_Y)$:** $\forall V \in \tau_Y : f^{-1}(V) \in \tau_X$ *(vždy **vzory**!)*.

---

## B6 — Cv. 6: Prokletí dimenzionality *(doplněk k Příkladu 1)*

- **Eulerova Gama funkce** *(potřeba pro liché $D$)*:
  $$\Gamma(n) = (n-1)!, \qquad \Gamma(z+1) = z\Gamma(z), \qquad \Gamma\!\left(\tfrac{1}{2}\right) = \sqrt{\pi}, \qquad \Gamma\!\left(n + \tfrac{1}{2}\right) = \frac{(2n-1)!!}{2^n}\sqrt{\pi}$$
- **Maximum objemu jednotkové koule $V(K_D(1))$:** při $D = 5$; pro jakékoli pevné $r > 0$ platí $\lim_{D\to\infty} V(K_D(r)) = 0$.
- **Vzdálenost rohu krychle od středu:** pro $[-r, r]^D$ je $r\sqrt{D}$ *(pro $[-1/2, 1/2]^D$ je $\frac{\sqrt{D}}{2}$)*.
- **Koncentrace normy (Shell phenomenon):**
  - i.i.d. s $\mathbb{E}[X_i^2] = 1,\ \operatorname{Var}(X_i^2) = \sigma^2$: $\;\mathbb{E}\!\left[\frac{\|x\|_2^2}{D}\right] = 1$, $\;\operatorname{Var}\!\left(\frac{\|x\|_2^2}{D}\right) = \frac{\sigma^2}{D} \to 0 \implies \|x\|_2 \approx \sqrt{D}$.
  - Rovnoměrně na $[0, 1]^D$: $\mathbb{E}[X_i] = \frac{1}{2}$, $\mathbb{E}[X_i^2] = \frac{1}{3} \implies \|x\|_2 \approx \sqrt{\frac{D}{3}}$.
- **Úhly náhodných vektorů ($D \to \infty$):**
  - **Sféra $S^{D-1}$:** $\mathbb{E}[u^T v] = 0$, $\operatorname{Var}(u^T v) = \frac{1}{D}$, Čebyšev $P(|u^T v| > \varepsilon) \le \frac{1}{D\varepsilon^2} \to 0 \implies \cos\theta \to 0$ (**$90^\circ$**, kolmé).
  - **Kladná krychle $[0, 1]^D$:** $\cos(x,y) \xrightarrow{P} \dfrac{(1/2)^2}{1/3} = \dfrac{3}{4} = 0{,}75$ (**$\approx 41{,}4^\circ$**, NE kolmé!).
- **Koncentrace vzdáleností a mřížka:**
  $$\frac{d_{\max} - d_{\min}}{d_{\min}} \xrightarrow{P} 0, \qquad \text{počet buněk mřížky} = m^D, \qquad \text{průměrná zaplněnost} = \frac{N}{m^D}$$

---

## B7 — Cv. 7: Redukce dimenze *(doplněk k Příkladu 2)*

- **SVD a spektrální rozklad:** $X = U \Sigma V^T$; $\;X^T X = V(\Sigma^T \Sigma) V^T$, $\;X X^T = U(\Sigma \Sigma^T) U^T$.
- **Výběrová kovarianční matice (Cv. 7):**
  $$C = \frac{1}{N - 1} X_c^T X_c \implies \lambda_i(C) = \frac{\sigma_i^2}{N - 1}$$
  *(POZOR na rozdíl oproti Gramově matici $G = \tilde{X}^T \tilde{X}$ v Příkladu 2, kde je $\lambda_i(G) = \sigma_i^2$!)*
- **Rekonstrukce PCA & Eckart–Young (Frobeniova norma $\|M\|_F^2 = \sum_{i,j} M_{ij}^2$):**
  $$\hat{X}_c = Y V_d^T = U_d \Sigma_d V_d^T, \qquad \|X_c - \hat{X}_c\|_F^2 = \sum_{i=d+1}^D \sigma_i^2 = (N - 1)\sum_{i=d+1}^D \lambda_i$$
- **Vzdálenosti z objektové Gramovy matice $G_{\text{obj}} = X X^T$:**
  $$\|x_i - x_j\|_2^2 = G_{ii} + G_{jj} - 2 G_{ij}$$
- **Náhodné projekce ($R \in \mathbb{R}^{d\times D}$) & Johnson–Lindenstrauss:**
  - $\mathbb{E}[R_{ij}] = 0,\ \operatorname{Var}(R_{ij}) = \frac{1}{d} \implies \mathbb{E}\|Rz\|_2^2 = \|z\|_2^2$.
  - Achlioptas: hustá $\pm\frac{1}{\sqrt{d}}$ (pravd. $\frac{1}{2}, \frac{1}{2}$); řídká $\pm\sqrt{\frac{3}{d}}, 0$ (pravd. $\frac{1}{6}, \frac{1}{6}, \frac{2}{3}$).
  - JL lemma: $d = O\!\left(\frac{\ln N}{\varepsilon^2}\right)$ zachová $(1-\varepsilon)\|x_i-x_j\|_2^2 \le \|f(x_i)-f(x_j)\|_2^2 \le (1+\varepsilon)\|x_i-x_j\|_2^2$.
- **NMF ($X, W, H \ge 0$):**
  $$\min_{W, H \ge 0} \frac{1}{2}\|X - WH\|_F^2, \qquad \text{pro pevné } W:\; H_* = (W^T W)^{-1} W^T X$$
- **Klasické MDS:** $\Delta^{(2)} = (\delta_{ij}^2)$, centrovací matice $J = I - \frac{1}{N}\mathbf{1}\mathbf{1}^T$,
  $$B = -\frac{1}{2} J \Delta^{(2)} J, \qquad B_{ij} = -\frac{1}{2}\left(\Delta_{ij}^2 - \overline{\Delta_{i\cdot}^2} - \overline{\Delta_{\cdot j}^2} + \overline{\Delta_{\cdot\cdot}^2}\right), \qquad Y = Q_d \Lambda_d^{1/2}$$
  Minimalizuje $\operatorname{Strain}(Y) = \|B - YY^T\|_F^2$. **Metrické MDS** minimalizuje $\operatorname{Stress}(Y) = \sum_{i<j}(\delta_{ij} - \|y_i - y_j\|_2)^2$.
- **t-SNE:** $p_{j|i} \propto \exp\!\left(-\frac{\|x_i-x_j\|_2^2}{2\sigma_i^2}\right)$, $\operatorname{Perp}(P_i) = 2^{H(P_i)}$, $p_{ij} = \frac{p_{j|i}+p_{i|j}}{2N}$, $q_{ij} \propto (1+\|y_i-y_j\|_2^2)^{-1}$, minimalizuje $D_{\text{KL}}(P \| Q)$.
- **UMAP:** $w_{i\to j} = \exp\!\left(-\frac{\max\{0, \delta_{ij}-\rho_i\}}{\sigma_i}\right)$, $w_{ij} = w_{i\to j} + w_{j\to i} - w_{i\to j}w_{j\to i}$, $q_{ij} = \frac{1}{1 + a\|y_i-y_j\|_2^{2b}}$.

---

## B8 — Cv. 8: Teorie informace a komprese *(doplněk k Příkladu 4)*

- **Vlastní informace (překvapení):** $\iota(p) = -\log_2 p$ [bit]; $\;\iota(pq) = \iota(p) + \iota(q)$.
- **Binární entropie & meze:** $h(p) = -p\log_2 p - (1-p)\log_2(1-p)$; $\;0 \le H(X) \le \log_2 m$ *(pro $|\mathcal{X}| = m$)*.
- **Invariance:** $H(cY) = H(Y)$, zatímco $\operatorname{Var}(cY) = c^2 \operatorname{Var}(Y)$.
- **Křížová entropie & KL-divergence:**
  $$H_\times(P, Q) = -\sum_x P(x)\log_2 Q(x), \qquad D_{\text{KL}}(P \| Q) = H_\times(P, Q) - H(P) = \sum_{x: P(x)>0} P(x)\log_2 \frac{P(x)}{Q(x)} \ge 0$$
  *(KL-divergence není metrika — není symetrická; $Q(x) = 0$ při $P(x) > 0 \implies +\infty$.)*
- **Klasifikační log-loss:** $L = -\log_2 q_c$ *(pro skutečnou třídu $c$)*.
- **MI přes KL-divergenci & Informační zisk (stromy):**
  $$I(X; Y) = D_{\text{KL}}(P_{XY} \| P_X P_Y) = \sum_{x,y : p(x,y)>0} p(x,y)\log_2 \frac{p(x,y)}{p_X(x)p_Y(y)}, \qquad \operatorname{IG}(S, Y) = I(S; Y) = H(Y) - H(Y \mid S)$$
- **Meze MI:** $0 \le I(X; Y) \le \min\{H(X), H(Y)\}$.
- **Huffmanův kód a bezztrátová komprese:**
  - Pevná délka pro $m$ symbolů: $\lceil \log_2 m \rceil$ bitů.
  - Průměrná délka kódu: $L = \sum_{i=1}^m p_i l_i$ *(pro $N$ symbolů: $NL$)*.
  - **Shannonovy meze:** $H(X) \le L < H(X) + 1$.
  - **Úspora oproti pevné délce:** $\dfrac{L_{\text{pevné}} - L}{L_{\text{pevné}}} \cdot 100\,\%$.
