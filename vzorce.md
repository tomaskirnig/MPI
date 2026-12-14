# 📐 MPI — Kompletní přehled vzorců (Kap. 1–9)

> Řazeno chronologicky podle přednášek a cvičení (`prednasky_cvika/INDEX.md`). Sekce označené `🔴 PP2` obsahují postupy pro **Písemnou práci 2** (`test_priprava/`).

## 📑 Obsah
1. [Algebry a uspořádané množiny](#1-algebry-a-uspořádané-množiny-kap-1--cv-1) (`Kap. 1` · `Cv. 1`)
2. [Formální konceptuální analýza (FCA) a asociační pravidla](#2-formální-konceptuální-analýza-fca-a-asociační-pravidla-kap-2--cv-2) (`Kap. 2` · `Cv. 2`)
3. [Fuzzy množiny a hrubé množiny (Rough sets)](#3-fuzzy-množiny-a-hrubé-množiny-rough-sets-kap-3--cv-3) (`Kap. 3` · `Cv. 3`)
4. [Metriky, ultrametriky a míry podobnosti](#4-metriky-ultrametriky-a-míry-podobnosti-kap-4--cv-4) (`Kap. 4` · `Cv. 4`)
5. [Metrické a topologické prostory](#5-metrické-a-topologické-prostory-kap-5--cv-5--pp2-př-3) (`Kap. 5` · `Cv. 5` · 🔴 PP2 Př. 3)
6. [Dimenze, prokletí dimenzionality a geometrie vysokých rozměrů](#6-dimenze-prokletí-dimenzionality-a-geometrie-vysokých-rozměrů-kap-6--cv-6--pp2-př-1) (`Kap. 6` · `Cv. 6` · 🔴 PP2 Př. 1)
7. [Metody redukce dimenze](#7-metody-redukce-dimenze-kap-7--cv-7--pp2-př-2) (`Kap. 7` · `Cv. 7` · 🔴 PP2 Př. 2)
8. [Entropie a vzájemná informace](#8-entropie-a-vzájemná-informace-kap-8--cv-8--pp2-př-4) (`Kap. 8` · `Cv. 8` · 🔴 PP2 Př. 4)
9. [Matematické základy shlukování a validace](#9-matematické-základy-shlukování-a-validace-kap-9--cv-9) (`Kap. 9` · `Cv. 9`)

---

## 1. Algebry a uspořádané množiny (`Kap. 1` · `Cv. 1`)

### 1.1 Relace, ekvivalence a uzávěry relací
- **Vlastnosti binární relace $R$ na $X$:** RE ($xRx$), IR ($\neg xRx$), SY ($xRy \Rightarrow yRx$), AS ($xRy \Rightarrow \neg yRx$), AN ($xRy \land yRx \Rightarrow x=y$), TR ($xRy \land yRz \Rightarrow xRz$), ÚP ($xRy \lor yRx$).
- **Uzávěry:** $\operatorname{Re}(R) = R \cup \operatorname{id}_X$, $\operatorname{Sy}(R) = R \cup R^{-1}$, $\operatorname{Tr}(R) = \bigcup_{i=1}^{|X|} R^i$.
- **Tolerance** = RE + SY; **Ekvivalence $\varepsilon$** = RE + SY + TR; třída $[a]_\varepsilon = \{x \mid (a,x)\in\varepsilon\}$, faktorová množina $X/\varepsilon$.
- **Složení:** $(x, z) \in R_1 \circ R_2 \iff \exists y : x R_1 y \land y R_2 z$.

### 1.2 Posety, Hasseův diagram, svazy a Booleova algebra
- **Poset $(P, \le)$:** RE + AN + TR. **Pokrývání (hrany Hasseova diagramu):** $a \lessdot b \iff a < b \land \nexists c \in P : a < c < b$.
- **Význačné prvky v $A \subseteq P$ a závory v $P$:**
  - **Minimální** $x \in A$: $\forall y \in A : y \le x \Rightarrow y = x$; **Maximální** $x \in A$: $\forall y \in A : x \le y \Rightarrow y = x$.
  - **Nejmenší** $x \in A$: $\forall y \in A : x \le y$; **Největší** $x \in A$: $\forall y \in A : y \le x$.
  - **Dolní závora** $x \in P$: $\forall a \in A : x \le a$; **Horní závora** $x \in P$: $\forall a \in A : a \le x$.
  - $\inf A = \max\{\text{dolní závory } A\}$, $\sup A = \min\{\text{horní závory } A\}$ *(v ohraničeném svazu platí vakuově $\inf \emptyset = 1$, $\sup \emptyset = 0$)*.
- **Svaz dělitelů $(D_n, \mid)$:** $a \wedge b = \gcd(a,b)$, $a \vee b = \operatorname{lcm}(a,b)$; komplementární $\iff n$ je bezčtvercové.
- **Svaz $(L, \wedge, \vee)$:** komutativní, asociativní, idempotentní + **absorpce**: $a \wedge (a \vee b) = a$, $a \vee (a \wedge b) = a$. Propojení: $a \le b \iff a \wedge b = a \iff a \vee b = b$.
- **Klasifikace svazů a princip duality:**
  - **Modulární:** $a \le c \implies a \vee (b \wedge c) = (a \vee b) \wedge c$ $\iff$ neobsahuje podsvaz $N_5$ (pentagon).
  - **Distributivní:** $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$ a duálně $a \vee (b \wedge c) = (a \vee b) \wedge (a \vee c)$ $\iff$ neobsahuje $N_5$ ani $M_3$ (diamant).
  - **Komplementární:** $\forall a\ \exists a': a \wedge a' = 0 \land a \vee a' = 1$.
  - **Booleova algebra:** distributivní + komplementární (ohraničený) svaz. **Princip duality:** záměna $\wedge \leftrightarrow \vee$ a $0 \leftrightarrow 1$ zachovává platnost identit. **Atom:** $a > 0$ bez $x \in B : 0 < x < a$.

### 1.3 Binární operace, grupy, okruhy, tělesa, homomorfismy a vektorový prostor
- **Vlastnosti binární operace $\circ$ na $G$:** UZ ($a\circ b \in G$), AS ($(a\circ b)\circ c = a\circ(b\circ c)$), KO ($a\circ b = b\circ a$), ID ($a\circ a = a$), neutrální prvek $e$ ($a\circ e = e\circ a = a$), agresivní/nulový prvek $z$ ($a\circ z = z\circ a = z$), inverzní prvek $a^{-1}$ ($a\circ a^{-1} = a^{-1}\circ a = e$).
- **Hierarchie 1 operace $(G, \circ)$:** Grupoid (UZ) $\to$ Pologrupa (+AS) $\to$ Monoid (+EJ $e$) $\to$ Grupa (+IN $a^{-1}$) $\to$ Abelova grupa (+KO).
- **Podgrupa $H \subseteq G$ ($H \neq \emptyset$):** $\forall a,b \in H : a \circ b^{-1} \in H$ *(pro konečné $H$ stačí UZ $a\circ b \in H$)*.
- **Lagrangeova věta:** $\operatorname{ord}(a) \mid |G|$ a $|H| \mid |G|$, kde $\operatorname{ord}(a) = \min\{n \ge 1 : a^n = e\}$.
- **Hierarchie 2 operací $(R, +, \cdot)$:**
  - **Okruh:** $(R,+)$ Abelova grupa, $(R,\cdot)$ pologrupa, oboustranná distributivita: $a\cdot(b+c) = a\cdot b + a\cdot c$ a $(b+c)\cdot a = b\cdot a + c\cdot a$. **Unitární:** má $1 \neq 0$.
  - **Dělitel nuly:** $a \neq 0, b \neq 0 : a\cdot b = 0 \lor b\cdot a = 0$ *(v nekomutativním okruhu stačí z jedné strany)*.
  - **Obor integrity:** komutativní unitární okruh bez dělitelů nuly.
  - **Těleso / Pole:** $(F,+)$ a $(F\setminus\{0\}, \cdot)$ jsou Abelovy grupy + distributivita $\cdot$ vůči $+$. **Pravidlo $\mathbb{Z}_n$:** těleso $\mathbb{F}_p \iff n = p$ prvočíslo.
  - **Charakteristika tělesa:** $\operatorname{char}(F) = \min\{k \in \mathbb{N}^+ \mid k \cdot 1 = 0\}$ *(jinak $0$; pro konečné $\mathbb{Z}_p$: $\operatorname{char}(\mathbb{Z}_p) = p$)*.
- **Homomorfismus, izomorfismus a kongruence:**
  - Obecný ($n$-ární): $h(\omega_A(a_1, \dots, a_n)) = \omega_B(h(a_1), \dots, h(a_n))$. Grupový navíc splňuje $h(e_M) = e_N$, $h(a^{-1}) = (h(a))^{-1}$. **Izomorfismus ($A \cong B$):** bijektivní homomorfismus.
  - **Kongruence $\varepsilon$:** ekvivalence zachovávající operace: unárně $(a, b)\in\varepsilon \Rightarrow (f(a), f(b))\in\varepsilon$; binárně $(a_1, a_2)\in\varepsilon \land (b_1, b_2)\in\varepsilon \Rightarrow (a_1\circ b_1, a_2\circ b_2)\in\varepsilon$. Příklad: $a \equiv b \pmod p \iff p \mid (a-b)$.
- **Vektorový prostor $(V, +, \cdot)$ nad tělesem $T$:** $(V,+)$ Abelova grupa + skalární axiomy: $a(u+v) = au + av$, $(a+b)v = av + bv$, $a(bv) = (ab)v$, $1\cdot v = v$.
  - **Podprostor $U \subseteq V$:** $U \neq \emptyset$, $u+v \in U$, $\alpha \cdot u \in U$. Binární VP $\mathrm{GF}(2)^n$: $|\mathrm{GF}(2)^n| = 2^n$, $\dim = n$.

---

## 2. Formální konceptuální analýza (FCA) a asociační pravidla (`Kap. 2` · `Cv. 2`)

- **Izotonní vs. antitonní zobrazení:** izotonní $x \le_P y \Rightarrow f(x) \le_Q f(y)$; antitonní $x \le_P y \Rightarrow f(y) \le_Q f(x)$.
- **Antitonní Galoisova konexe:** $y \le_Q f(x) \iff x \le_P g(y)$.
- **Uzávěrový systém $\mathcal{C} \subseteq 2^X$:** $X \in \mathcal{C}$ a uzavřenost na libovolné průniky ($\bigcap \mathcal{S} \in \mathcal{C}$).
- **Uzávěrový operátor $\operatorname{cl}$:** extenzivita ($Y \subseteq \operatorname{cl}(Y)$), monotonie ($Y \subseteq Z \Rightarrow \operatorname{cl}(Y) \subseteq \operatorname{cl}(Z)$), idempotence ($\operatorname{cl}(\operatorname{cl}(Y)) = \operatorname{cl}(Y)$).
- **Převod systém $\leftrightarrow$ operátor a FCA uzávěry:**
  $$\operatorname{cl}_{\mathcal{C}}(Y) = \bigcap \{Z \in \mathcal{C} \mid Y \subseteq Z\}, \qquad \mathcal{C}_{\operatorname{cl}} = \{Y \subseteq X \mid \operatorname{cl}(Y) = Y\}, \qquad \operatorname{cl}(A) = A^{\uparrow\downarrow},\quad \operatorname{cl}(B) = B^{\downarrow\uparrow}$$
- **Šipkové (derivační) operátory v kontextu $(G, M, I)$:**
  $$A^\uparrow = \{m \in M \mid \forall g \in A : (g, m) \in I\}, \qquad B^\downarrow = \{g \in G \mid \forall m \in B : (g, m) \in I\}$$
  $$A \subseteq B^\downarrow \iff A \times B \subseteq I \iff B \subseteq A^\uparrow, \qquad A_1 \subseteq A_2 \Rightarrow A_2^\uparrow \subseteq A_1^\uparrow,\quad B_1 \subseteq B_2 \Rightarrow B_2^\downarrow \subseteq B_1^\downarrow$$
- **Formální koncept & konceptuální svaz $\mathcal{B}(K)$:** $(A, B)$ s $A^\uparrow = B$ a $B^\downarrow = A$; uspořádání $(A_1, B_1) \le (A_2, B_2) \iff A_1 \subseteq A_2 \iff B_2 \subseteq B_1$. Horní mez počtu konceptů: $|\mathcal{B}(K)| \le 2^{\min(|G|, |M|)}$.
- **Infimum a supremum v konceptuálním svazu:**
  $$\bigwedge_{j} (A_j, B_j) = \left(\bigcap_j A_j,\; \left(\bigcup_j B_j\right)^{\downarrow\uparrow}\right), \qquad \bigvee_{j} (A_j, B_j) = \left(\left(\bigcup_j A_j\right)^{\uparrow\downarrow},\; \bigcap_j B_j\right)$$
- **Next-Closure krok (výčet intentů $B$):** $A = \bigl((B \cap \{1, \dots, i-1\}) \cup \{i\}\bigr)^{\downarrow\uparrow}$, přijmi první největší $i \notin B$, kdy žádný prvek $j < i$ nepřibude mimo $B$.
- **Asociační pravidlo $X \Rightarrow Y$ ($X \cap Y = \emptyset$):**
  $$\operatorname{supp}(X) = \frac{|X^\downarrow|}{|G|}, \quad \operatorname{supp}(X \Rightarrow Y) = \operatorname{supp}(X \cup Y) = \frac{|(X \cup Y)^\downarrow|}{|G|}$$
  $$\operatorname{conf}(X \Rightarrow Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X)} = \frac{|(X \cup Y)^\downarrow|}{|X^\downarrow|}, \quad \operatorname{lift}(X \Rightarrow Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X)\operatorname{supp}(Y)} = \frac{\operatorname{conf}(X \Rightarrow Y)}{\operatorname{supp}(Y)}$$
  *($\operatorname{lift} > 1$ pozitivní vazba, $= 1$ nezávislost, $< 1$ negativní vazba.)*
- **Apriori, Rymon tree & Guigues–Duquenneova báze (Stem Base):**
  - Antitonie podpory: $X \subseteq Y \implies \operatorname{supp}(Y) \le \operatorname{supp}(X)$ *(je-li $\operatorname{supp}(X) < \mu$, prořež podvětev)*.
  - Rymon tree: uzel $B_N = \{m_1, \dots, m_k\}$ ($m_1 <_M \dots <_M m_k$) má potomky $B_N \cup \{m\}$ pro $m >_M m_k$.
  - Uzavřené množiny a podpora: $\operatorname{supp}(X) = \operatorname{supp}(X^{\downarrow\uparrow})$. Stem Base ($\operatorname{conf} = 1$): implikace $P \Rightarrow P^{\downarrow\uparrow} \setminus P$, kde $P \subseteq M$ je **pseudo-intent** ($P \neq P^{\downarrow\uparrow}$ a pro každý pseudo-intent $Q \subset P$ platí $Q^{\downarrow\uparrow} \subseteq P$).

---

## 3. Fuzzy množiny a hrubé množiny (Rough sets) (`Kap. 3` · `Cv. 3`)

### 3.1 Fuzzy množiny ($\mu_A : U \to [0, 1]$)
- **Nosič / Jádro / Výška / Normálnost / $\alpha$-řez ($\alpha \in (0, 1]$):**
  $$\operatorname{supp}(A) = \{x \in U \mid \mu_A(x) > 0\}, \quad \operatorname{core}(A) = \{x \in U \mid \mu_A(x) = 1\}, \quad h(A) = \sup_{x \in U} \mu_A(x), \quad A_\alpha = \{x \in U \mid \mu_A(x) \ge \alpha\}$$
  *(Normální fuzzy množina: $h(A) = 1$; subnormální: $h(A) < 1$.)*
- **Lichoběžníková funkce $(a, b, c, d)$ (pro $\alpha \in (0, 1]$):**
  $$\mu_A(x) = \begin{cases} 0 & x < a \text{ nebo } x > d \\ \frac{x-a}{b-a} & a \le x < b \\ 1 & b \le x \le c \\ \frac{d-x}{d-c} & c < x \le d \end{cases}, \qquad A_\alpha = \bigl[a + \alpha(b-a),\; d - \alpha(d-c)\bigr]$$
- **Axiomy t-normy (konjunkce $C$) a s-normy (disjunkce $D$):** obě komutativní, asociativní, monotónní; neutrální prvek pro $C$ je **$1$** ($C(a, 1) = a$), pro $D$ je **$0$** ($D(a, 0) = a$). Množinově: $\mu_{A\cap B}(x) = C(\mu_A(x), \mu_B(x))$, $\mu_{A\cup B}(x) = D(\mu_A(x), \mu_B(x))$.
- **Operace ($a = \mu_A(x),\; b = \mu_B(x)$, doplněk $\mu_{\bar{A}} = 1 - a$):**

| Logika | Průnik (t-norma $T(a,b)$) | Sjednocení (s-norma $S(a,b)$) |
| :--- | :--- | :--- |
| **Zadehova (standardní)** | $\min(a, b)$ | $\max(a, b)$ |
| **Algebraická (součinová)** | $a \cdot b$ | $a + b - a b$ |
| **Łukasiewiczova** | $\max(0,\; a + b - 1)$ | $\min(1,\; a + b)$ |
| **Drastická** | $\min(a,b)$ pro $\max=1$, jinak $0$ | $\max(a,b)$ pro $\min=0$, jinak $1$ |

- **Zadehův princip rozšíření ($f : U \to V$):**
  $$\mu_{f(A)}(y) = \begin{cases} \sup_{x \in f^{-1}(y)} \mu_A(x) & f^{-1}(y) \neq \emptyset \\ 0 & f^{-1}(y) = \emptyset \end{cases}$$

### 3.2 Rough sets (Hrubé množiny)
- **Informační & rozhodovací systém:** $I = (U, A, V, f)$, kde $V = \bigcup_{a\in A} V_a$, $f : U \times A \to V$; rozhodovací systém $I = (U, C \cup D, V, f)$ ($C \cap D = \emptyset$), rozklad $U/D = \{X_1, \dots, X_k\}$.
- **Nerozlišitelnost:** $R_B = \{(x,y) \in U^2 \mid \forall a \in B : a(x) = a(y)\}$; třídy $[x]_B$ tvoří rozklad $U / R_B$.
- **Aproximace a hranice** *(alternativní značení $\underline{B}(X) = B_* X$, $\overline{B}(X) = B^* X$)*:
  $$B_* X = \{x \mid [x]_B \subseteq X\}, \qquad B^* X = \{x \mid [x]_B \cap X \neq \emptyset\}, \qquad \operatorname{BN}_B(X) = B^* X \setminus B_* X$$
- **Přesnost, hrubost a kritérium přesné množiny ($X \neq \emptyset$):**
  $$\alpha_B(X) = \frac{|B_* X|}{|B^* X|}, \qquad \rho_B(X) = 1 - \alpha_B(X)$$
  *($X$ je přesná $\iff \alpha_B(X) = 1 \iff \rho_B(X) = 0 \iff \operatorname{BN}_B(X) = \emptyset$; jinak hrubá.)*
- **Pozitivní oblast a míra závislosti (rozhodovací atribut $d$, $U/D = \{X_1, \dots, X_k\}$):**
  $$\operatorname{POS}_B(d) = \bigcup_{X \in U/d} B_* X, \qquad \gamma_B(d) = \frac{|\operatorname{POS}_B(d)|}{|U|} = \frac{\sum_{i=1}^k |B_* X_i|}{|U|} \in [0, 1]$$
  *($\gamma_B(d) = 1 \iff$ úplná deterministická závislost / konzistentní tabulka.)*
- **Matice a funkce rozlišitelnosti, redukty, jádro:**
  $$m_{ij} = \{a \in C \mid a(x_i) \neq a(x_j)\} \text{ pro } d(x_i) \neq d(x_j), \qquad f_d(C) = \bigwedge_{m_{ij} \neq \emptyset} \left(\bigvee_{a \in m_{ij}} a\right)$$
  *(Podmínka $m_{ij} \neq \emptyset$ je nutná pro nekonzistentní tabulky!)* Převod $f_d$ na minimální DNF $\to$ každý konjunkt = redukt $R \in \operatorname{RED}$ (inkluzí minimální podmnožina s $\gamma_R(d) = \gamma_C(d)$); $\operatorname{CORE} = \bigcap_{R \in \operatorname{RED}} R = \{a \in C \mid \gamma_{C \setminus \{a\}}(d) < \gamma_C(d)\}$.
- **QuickReduct:** začni $R = \emptyset$, opakovaně přidej $a^* = \arg\max_{a \in C\setminus R} \gamma_{R \cup \{a\}}(d)$, dokud $\gamma_R(d) < \gamma_C(d)$.

---

## 4. Metriky, ultrametriky a míry podobnosti (`Kap. 4` · `Cv. 4`)

### 4.1 Axiomy
- **Metrika $d : X \times X \to \mathbb{R}$:** (1) $d(x,y) \ge 0$, (2) $d(x,y) = 0 \iff x = y$, (3) $d(x,y) = d(y,x)$, (4) $d(x,y) \le d(x,z) + d(z,y)$.
- **Varianty:** **Pseudometrika** ($x=y \Rightarrow d=0$, bez $\Leftarrow$); **Kvazimetrika** (bez symetrie); **Nepodobnost** (bez $\triangle$-nerovnosti); **Ultrametrika** ($d(x,y) \le \max\{d(x,z), d(y,z)\}$).
- **Podobnost $s$:** $s(x,y) = s(y,x)$, $s(x,y) \le s(x,x)$, $s(x,y) = s(x,x) \iff x = y$, $0 \le s(x,x)$.

### 4.2 Vzdálenosti (metriky a nepodobnosti)
- **Minkowského ($L_p$, $p \ge 1$):** $L_p(x,y) = \left(\sum_{i=1}^n |x_i - y_i|^p\right)^{1/p}$ *(pro $0 < p < 1$ porušuje $\triangle$-nerovnost!)*.
  - $L_1$ (Manhattan): $\sum |x_i - y_i|$; $L_2$ (Eukleidovská): $\sqrt{\sum (x_i - y_i)^2}$; $L_\infty$ (Čebyševova): $\max_i |x_i - y_i|$. Platí $L_1 \ge L_2 \ge \dots \ge L_\infty$.
- **Kvadrát Eukleidovské vzdálenosti** *(pouze nepodobnost!)*: $d(x, y) = \|x - y\|_2^2 = \sum_{i=1}^n (x_i - y_i)^2$ *(porušuje $\triangle$-nerovnost)*.
- **Mahalanobisova:** $d_M(x, y) = \sqrt{(x - y)^T \Sigma^{-1} (x - y)}$.
- **Jaccardova vzdálenost množin:** $d_J(A, B) = 1 - \dfrac{|A \cap B|}{|A \cup B|} = \dfrac{|A \triangle B|}{|A \cup B|}$, konvence $d_J(\emptyset, \emptyset) = 0$.
- **Sørensen–Diceova nepodobnost** *(porušuje $\triangle$-nerovnost)*: $d_{\text{Dice}}(A, B) = 1 - s_{\text{Dice}}(A, B)$.
- **Řetězce:** Hamming $d_H(u,v) = |\{i : u_i \neq v_i\}|$; LCS (Indel): $d_{\text{LCS}}(u,v) = |u| + |v| - 2|\operatorname{LCS}(u,v)|$; Levenshtein (insert/delete/subst). Pro stejné délky: $d_{\text{Lev}} \le d_H$ a současně $d_{\text{Lev}} \le d_{\text{LCS}} \le 2\,d_H$ *(mezi $d_H$ a $d_{\text{LCS}}$ neplatí obecné uspořádání)*.
- **Diskrétní metrika:** $d(x,y) = 0$ pro $x=y$, jinak $1$.
- **Geodetická (grafová) vzdálenost:** $d_G(u, v) = \min\{|P| \mid P \text{ je cesta mezi } u \text{ a } v \text{ v } G\}$ *(neexistuje-li cesta: $d_G(u, v) = \infty$, což na nesouvislém grafu porušuje konečnost reálné metriky)*.

### 4.3 Podobnosti a převody $s \leftrightarrow d$
- **Skalární součin:** $s_{\text{dot}}(x,y) = x \cdot y$.
- **Kosinová:** $s_{\cos}(x,y) = \dfrac{x \cdot y}{\|x\|_2 \|y\|_2} \in [-1, 1]$.
- **Pearsonova korelace:**
  $$\tilde{x} = x - \bar{x}\mathbf{1}, \qquad r_{x,y} = \frac{\operatorname{Cov}(x, y)}{\sigma_x \sigma_y} = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2}\sqrt{\sum (y_i - \bar{y})^2}} = s_{\cos}(\tilde{x}, \tilde{y}) \in [-1, 1]$$
- **Jaccardova:** $s_J(A,B) = \dfrac{|A \cap B|}{|A \cup B|}$ ($s_J(\emptyset, \emptyset) = 1$). **Diceova:** $s_{\text{Dice}}(A,B) = \dfrac{2|A \cap B|}{|A| + |B|}$ *(pro vektory $x,y \in \mathbb{R}^n_{\ge 0}$: $\dfrac{2\sum \min(x_i,y_i)}{\sum (x_i+y_i)}$)*.
- **Růžičkova ($x,y \ge 0$):** $s_R(x,y) = \dfrac{\sum \min(x_i,y_i)}{\sum \max(x_i,y_i)}$. *(Tanimotova množin: $\frac{|A\cap B|}{|A|+|B|-|A\cap B|}$.)*
- **Převody $s \to d$:**
  - $s \in [0, 1] \to d \in [0, 1]$: $1 - s$, $\sqrt{1 - s}$.
  - $s \in (0, 1] \to d \in [0, \infty)$: $\dfrac{1 - s}{s}$, $-\ln(s)$.
  - $s_{\cos} \in [-1, 1] \to D_{\cos} \in [0, 1]$: $D_{\cos}(x,y) = \dfrac{1 - s_{\cos}(x,y)}{2}$.
- **Převody $d \to s$:**
  - $d \in [0, \infty) \to s \in (0, 1]$: $e^{-d}$, $\dfrac{1}{1 + d}$, Gaussovo jádro (RBF): $\exp\!\left(-\dfrac{d^2}{2\sigma^2}\right)$.
  - Omezená $d \in [0, d_{\max}]$: $d_{\text{norm}} = \dfrac{d}{d_{\max}}$, $s = 1 - d_{\text{norm}}$.

---

## 5. Metrické a topologické prostory (`Kap. 5` · `Cv. 5` · 🔴 PP2 Př. 3)

### 5.1 Metrický prostor $(X, d)$
- Otevřená koule $B(x,r) = \{y : d(x,y) < r\}$, uzavřená $K(x,r) = \{y : d(x,y) \le r\}$, sféra $S(x,r) = \{y : d(x,y) = r\} = K(x,r) \setminus B(x,r)$, ryzí okolí $P(x,\varepsilon) = B(x,\varepsilon)\setminus\{x\}$, průměr $\operatorname{diam}(A) = \sup_{x,y\in A} d(x,y)$.

### 5.2 Topologie, báze a indukovaná metrická topologie
- **Axiomy topologie $\tau$:** (1) $\emptyset, X \in \tau$, (2) libovolné sjednocení $\in \tau$, (3) konečný průnik $\in \tau$.
- **Báze topologie $\mathcal{B} \subseteq \tau$:** každá $U \in \tau$ je sjednocením prvků z $\mathcal{B}$. **Minimální báze konečné topologie:** $\mathcal{B}_{\min} = \{V_x \mid x \in X\}$.
- **Indukovaná metrická topologie $\tau_d$ a metrizovatelnost:** $U \in \tau_d \iff \forall x \in U\,\exists \varepsilon > 0 : B(x,\varepsilon) \subseteq U$; $(X, \tau)$ metrizovatelný $\iff \exists d : \tau = \tau_d$.
- **Standardní testovací topologie:** indiskrétní $\tau_{\text{ind}} = \{\emptyset, X\}$; Sierpińského $\tau = \{\emptyset, \{1\}, \{0,1\}\}$; kofinitní $\tau_{\text{kof}} = \{\emptyset\} \cup \{U \subseteq X \mid X \setminus U \text{ konečná}\}$.

### 5.3 Základní operace a body v $(X, \tau)$ *(🔴 PP2 Př. 3)*
- **Uzavřené množiny:** $\mathcal{F} = \{X \setminus U \mid U \in \tau\}$ *(doplňky všech otevřených)*.
- **Vnitřek:** $\operatorname{int}(A) = \bigcup \{U \in \tau \mid U \subseteq A\}$ *(největší otevřená podmnožina uvnitř $A$)*.
- **Uzávěr:** $\operatorname{cl}(A) = \bigcap \{F \in \mathcal{F} \mid A \subseteq F\}$ *(nejmenší uzavřená nadmnožina obsahující $A$)*.
- **Hranice:**
  $$\partial A = \operatorname{cl}(A) \setminus \operatorname{int}(A), \qquad x \in \partial A \iff \forall V(x):\; V(x) \cap A \neq \emptyset \;\land\; V(x) \cap (X \setminus A) \neq \emptyset$$
- **Okolí a minimální otevřené okolí bodu $x$:**
  - Obecné okolí: $V$ je okolí $x \iff \exists U \in \tau : x \in U \subseteq V$.
  - Minimální otevřené okolí:
    $$V_x = \bigcap \{U \in \tau \mid x \in U\} \qquad \text{(nejmenší otevřená obsahující } x\text{)}$$
- **Hromadný bod ($x \in A'$):** každé ryzí okolí $P(x)$ protíná $A$ ($P(x) \cap A \neq \emptyset$).
- **Izolovaný bod ($x \in \operatorname{Iso}(A)$):** $x \in A$ a $\exists V(x) : V(x) \cap A = \{x\}$.

### 5.4 Pawlakova topologie $\tau_R$
- Generovaná bází $U/R$ (vše otevřené je clopen): $\underline{R}(A) = \operatorname{int}(A)$, $\overline{R}(A) = \operatorname{cl}(A)$, $\operatorname{BN}_R(A) = \partial A$.
- **Souvislá** $\iff |U/R| = 1$ *(indiskrétní; pro $\ge 2$ třídy nesouvislá)*.
- **$T_0 \iff T_1 \iff T_2 \iff \text{metrizovatelná} \iff \forall x \in U : |[x]_R| = 1$** *(diskrétní)*.

### 5.5 Souvislost, oddělovací axiomy ($T_0$–$T_4$) a spojitost *(🔴 PP2 Př. 3)*
- **Souvislý:** neexistují neprázdné disjunktní $U, V \in \tau$ s $U \cup V = X$ *(ekvivalentně: jediné clopen množiny jsou $\emptyset$ a $X$)*.
- **Oddělovací axiomy (pro všechna $x \neq y$):**
  - **$T_0$:** $\exists U \in \tau$ obsahující přesně jeden z $x, y$ *(v konečném $X \iff V_x \neq V_y$)*.
  - **$T_1$:** $\forall x \neq y\ \exists U \in \tau : x \in U \land y \notin U$ *(ekvivalentně: každé $\{x\}$ je uzavřené)*.
  - **$T_2$ (Hausdorff):** $\forall x \neq y\ \exists U, V \in \tau : x \in U,\; y \in V,\; U \cap V = \emptyset$.
  - **$T_3$ (regulární $+ T_1$):** $\forall x \notin F$ ($F$ uzavř.) $\exists U,V \in \tau : x\in U,\; F\subseteq V,\; U\cap V = \emptyset$.
  - **$T_{3\frac{1}{2}}$ (Tichonovův $+ T_1$):** $\forall x \notin F$ ($F$ uzavř.) $\exists f : X \to [0,1]$ spojitá $: f(x) = 0 \land f(F) = \{1\}$.
  - **$T_4$ (normální $+ T_1$):** $\forall E,F$ uzavř. ($E\cap F = \emptyset$) $\exists U,V \in \tau : E\subseteq U,\; F\subseteq V,\; U\cap V = \emptyset$.
- **Hierarchie a metrizovatelnost:** obecně $T_4 \Rightarrow T_{3\frac{1}{2}} \Rightarrow T_3 \Rightarrow \text{metrizovatelný} \text{ (resp. metrika} \Rightarrow T_2\text{)} \Rightarrow T_1 \Rightarrow T_0$. Pro **konečné** $X$ platí: $\text{metrizovatelný} \iff T_2 \iff T_1 \iff \tau = \mathcal{P}(X)$ *(diskrétní topologie)*.
- **Spojitost $f : (X, \tau_X) \to (Y, \tau_Y)$:** $\forall V \in \tau_Y : f^{-1}(V) \in \tau_X$ *(vždy **vzory**!)*. Metrický ekvivalent: $\forall x \in X\,\forall \varepsilon > 0\,\exists \delta > 0 : f(B_X(x,\delta)) \subseteq B_Y(f(x),\varepsilon)$.

---

## 6. Dimenze, prokletí dimenzionality a geometrie vysokých rozměrů (`Kap. 6` · `Cv. 6` · 🔴 PP2 Př. 1)

### 6.1 Definice koule, $L_p$ normalizace a Eulerova Gama funkce
- $K_D(r) = \{\mathbf{x} \in \mathbb{R}^D : \|\mathbf{x}\|_2 \le r\}$, $d_p(\mathbf{x}, \mathbf{y}) = \|\mathbf{x} - \mathbf{y}\|_p$, $\mathbf{x}^{(p)} = \dfrac{\mathbf{x}}{\|\mathbf{x}\|_p} \implies \|\mathbf{x}^{(p)}\|_p = 1$.
- **Eulerova Gama funkce** *(potřeba pro liché $D$)*:
  $$\Gamma(z) = \int_0^\infty t^{z-1} e^{-t}\,dt\ (z>0), \quad \Gamma(n) = (n-1)!, \quad \Gamma(z+1) = z\Gamma(z), \quad \Gamma\!\left(\tfrac{1}{2}\right) = \sqrt{\pi}, \quad \Gamma\!\left(n + \tfrac{1}{2}\right) = \frac{(2n-1)!!}{2^n}\sqrt{\pi}$$
  *(kde $m!! = m\cdot(m-2)\cdots 1$)*.

### 6.2 Objem hyperkoule $K_D(r)$ a hyperkrychle $C_D(r) = [-r, r]^D$ *(🔴 PP2 Př. 1)*
- **Objem hyperkoule** (pro sudé $D$ zadané v testu; obecně přes $\Gamma$):
  $$V(K_D(r)) = \frac{\pi^{D/2}}{(D/2)!}\, r^D = \frac{\pi^{D/2}}{\Gamma\!\left(\frac{D}{2} + 1\right)}\, r^D$$
  *(Maximum objemu jednotkové koule $V(K_D(1))$ je při $D = 5$; pro jakékoli pevné $r > 0$ platí $\lim_{D\to\infty} V(K_D(r)) = 0$.)*
- **Objem hyperkrychle $C_D(r) = [-r, r]^D$** *(POZOR: délka hrany je $2r$, ne $r$!)*:
  $$V(C_D(r)) = (2r)^D, \qquad \text{vzdálenost rohu od středu} = r\sqrt{D} \quad \left(\text{pro } [-1/2, 1/2]^D : \frac{\sqrt{D}}{2}\right)$$
- **Poměr koule / krychle** *($r^D$ se zkrátí; pro liché $D$ použij $\Gamma$)*:
  $$\frac{V(K_D(r))}{V(C_D(r))} = \frac{\pi^{D/2}}{(D/2)!\, 2^D} = \frac{\pi^{D/2}}{\Gamma\!\left(\frac{D}{2} + 1\right)\, 2^D}$$

### 6.3 Koncentrace objemu u povrchu a koncentrace normy (Shell phenomenon) *(🔴 PP2 Př. 1)*
- **Podíl vnitřního jádra** *(stejný vzorec pro kouli $K_D$ i krychli $C_D$!)*:
  $$\frac{V(K_D(r-\varepsilon))}{V(K_D(r))} = \frac{V(C_D(r-\varepsilon))}{V(C_D(r))} = \left(\frac{r - \varepsilon}{r}\right)^D = \left(1 - \frac{\varepsilon}{r}\right)^D$$
- **Podíl vnější slupky tloušťky $\varepsilon$** *(pro kouli i krychli)*:
  $$\frac{V(K_D(r)) - V(K_D(r-\varepsilon))}{V(K_D(r))} = \frac{V(C_D(r)) - V(C_D(r-\varepsilon))}{V(C_D(r))} = 1 - \left(1 - \frac{\varepsilon}{r}\right)^D$$
- **Koncentrace normy (LLN pro i.i.d. složky $X_i$):**
  - Obecně: $\dfrac{\|\mathbf{x}\|_2^2}{D} \xrightarrow{P} \mathbb{E}[X_i^2] \implies \dfrac{\|\mathbf{x}\|_2}{\sqrt{D}} \xrightarrow{P} \sqrt{\mathbb{E}[X_i^2]}$.
  - Při $\mathbb{E}[X_i^2] = 1,\ \operatorname{Var}(X_i^2) = \sigma^2$: $\operatorname{Var}\!\left(\frac{\|x\|_2^2}{D}\right) = \frac{\sigma^2}{D} \to 0 \implies \|x\|_2 \approx \sqrt{D}$.
  - Rovnoměrně na $[0, 1]^D$: $\mathbb{E}[X_i] = \frac{1}{2}$, $\mathbb{E}[X_i^2] = \frac{1}{3} \implies \|x\|_2 \approx \sqrt{\frac{D}{3}}$.
  - Centrovaná krychle $[-1, 1]^D$: $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = \frac{1}{3} \implies \|x\|_2 \approx \sqrt{\frac{D}{3}}$.
  - Jednotková koule $K_D(0, 1)$ (uniformní): $\|\mathbf{x}\|_2 \xrightarrow{P} 1$.

### 6.4 Úhly náhodných vektorů, koncentrace vzdáleností a mřížka ($D \to \infty$)
- **Obecný limit kosinu (i.i.d.):** $\cos(\mathbf{x}, \mathbf{y}) \xrightarrow{P} \dfrac{\mathbb{E}[X_i]\,\mathbb{E}[Y_i]}{\sqrt{\mathbb{E}[X_i^2]\,\mathbb{E}[Y_i^2]}}$.
- **Sféra $S^{D-1}$:** $\mathbb{E}[u_i^2] = \frac{1}{D}$, $\mathbb{E}[u^T v] = 0$, $\operatorname{Var}(u^T v) = \mathbb{E}[(u^T v)^2] = \frac{1}{D}$, Čebyšev $P(|u^T v| > \varepsilon) \le \frac{1}{D\varepsilon^2} \to 0 \implies \cos\theta \to 0$ (**$90^\circ$**, kolmé; totéž pro $[-1, 1]^D$ a $K_D(0, 1)$).
- **Kladná krychle $[0, 1]^D$:** $\cos(x,y) \xrightarrow{P} \dfrac{(1/2)^2}{1/3} = \dfrac{3}{4} = 0{,}75$ (**$\approx 41{,}4^\circ$**, NE kolmé!).
- **Koncentrace vzdáleností a mřížka:**
  $$\frac{\sqrt{\operatorname{Var}(\|\mathbf{x}_a - \mathbf{x}_b\|_2)}}{\mathbb{E}[\|\mathbf{x}_a - \mathbf{x}_b\|_2]} \xrightarrow[D\to\infty]{} 0, \qquad \frac{d_{\max} - d_{\min}}{d_{\min}} \xrightarrow{P} 0, \qquad \frac{d_{\max}}{d_{\min}} \xrightarrow{P} 1, \qquad \text{buňky mřížky} = m^D,\quad \text{zaplněnost} = \frac{N}{m^D}$$

---

## 7. Metody redukce dimenze (`Kap. 7` · `Cv. 7` · 🔴 PP2 Př. 2)

### 7.1 Spektrální rozklad, SVD, Gramovy matice a Eckart–Youngova věta
- **Spektrální rozklad a SVD:** $Av = \lambda v$ ($v \neq 0$); pro reálnou symetrickou $A = V\Lambda V^T$ ($V^T V = I$). SVD: $X = U \Sigma V^T$; $X^T X = V(\Sigma^T \Sigma) V^T$, $X X^T = U(\Sigma \Sigma^T) U^T$.
- **Eckart–Youngova věta (Frobeniova norma $\|M\|_F^2 = \sum_{i,j} M_{ij}^2$):**
  $$X_d = U_d \Sigma_d V_d^T = \sum_{i=1}^d \sigma_i u_i v_i^T, \qquad \min_{\operatorname{rank}(B) \le d} \|X - B\|_F = \|X - X_d\|_F = \sqrt{\sum_{i=d+1}^{\min(N,D)} \sigma_i^2}$$
  *(Pro centrovanou PCA matici $X_c$: $\|X_c - \hat{X}_c\|_F^2 = \sum_{i=d+1}^{\min(N,D)} \sigma_i^2 = (N - 1)\sum_{i=d+1}^D \lambda_i$.)*
- **Gramovy matice ($G_{\text{obj}} = X X^T \in \mathbb{R}^{N\times N}$, $G_{\text{atr}} = X^T X \in \mathbb{R}^{D\times D}$):**
  - $(G_{\text{obj}})_{ij} = \langle x_i, x_j \rangle$, $(G_{\text{obj}})_{ii} = \|x_i\|_2^2$, $\operatorname{rank}(XX^T) = \operatorname{rank}(X^T X) = \operatorname{rank}(X)$.
  - Vzdálenost objektů / atributů: $\|x_i - x_j\|_2^2 = (G_{\text{obj}})_{ii} + (G_{\text{obj}})_{jj} - 2(G_{\text{obj}})_{ij}$, $\|a_i - a_j\|_2^2 = (G_{\text{atr}})_{ii} + (G_{\text{atr}})_{jj} - 2(G_{\text{atr}})_{ij}$.
  - Rekonstrukce souřadnic z $G = Q\Lambda Q^T$: $Y = Q\Lambda^{1/2}$ ($YY^T = G$), redukce $Y_d = Q_d \Lambda_d^{1/2}$.

### 7.2 PCA — obecná teorie (výběrová kovarianční matice, Cv. 7)
- **Výběrová kovarianční matice:**
  $$C = \frac{1}{N - 1} X_c^T X_c \implies \lambda_i(C) = \frac{\sigma_i^2}{N - 1}$$
  *(POZOR na rozdíl oproti Gramově matici $G = \tilde{X}^T \tilde{X}$ v PP2 níže, kde je $\lambda_i(G) = \sigma_i^2$!)*
- **Optimalizace, projekce do $d$ dimenzí a CEVR:**
  - $v_1 \in \arg\max_{\|v\|_2 = 1} v^T C v$ *(pro $v = Va$, $\sum a_i^2 = 1$ je $v^T C v = \sum_{i=1}^D \lambda_i a_i^2$)*.
  - Projekce & rekonstrukce: $Y = X_c V_d = U_d \Sigma_d \in \mathbb{R}^{N\times d}$ ($V_d^T V_d = I_d$), $\hat{X}_c = Y V_d^T = X_c V_d V_d^T = U_d \Sigma_d V_d^T$.
  - $\operatorname{CEVR}(d) = \dfrac{\sum_{i=1}^d \lambda_i}{\sum_{i=1}^D \lambda_i} = \dfrac{\sum_{i=1}^d \sigma_i^2}{\sum_{i=1}^D \sigma_i^2}$.

### 7.3 PCA přes Gramovu matici $G = \tilde{X}^T \tilde{X}$ *(🔴 PP2 Př. 2 — pouze centrovaná data)*
1. **Sloupcové průměry:**
   $$\mu_j = \frac{1}{N}\sum_{i=1}^N X_{ij}$$
2. **Centrovaná matice $\tilde{X}$:** $\tilde{X}_{ij} = X_{ij} - \mu_j$ *(od každého sloupce odečti jeho průměr)*.
3. **Gramova matice:**
   $$G = \tilde{X}^T \tilde{X} \qquad \text{(v Písemné práci 2 BEZ dělení } N-1\text{)}$$
4. **Vlastní čísla $\lambda_1 \ge \lambda_2 \ge 0$:**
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

### 7.4 Náhodné projekce, NMF, MDS, t-SNE a UMAP
- **Náhodné projekce ($R \in \mathbb{R}^{d\times D}$) & Johnson–Lindenstrauss:**
  - $\mathbb{E}[R_{ij}] = 0,\ \operatorname{Var}(R_{ij}) = \frac{1}{d} \implies \mathbb{E}\|Rz\|_2^2 = \|z\|_2^2$ *(Gaussovská: $R_{ij} \sim \mathcal{N}(0, 1/d)$, pro $\mathcal{N}(0,\sigma^2)$ platí $\mathbb{E}\|Rz\|_2^2 = d\sigma^2\|z\|_2^2$)*.
  - Achlioptas: hustá $\pm\frac{1}{\sqrt{d}}$ (pravd. $\frac{1}{2}, \frac{1}{2}$); řídká $\pm\sqrt{\frac{3}{d}}, 0$ (pravd. $\frac{1}{6}, \frac{1}{6}, \frac{2}{3}$).
  - JL lemma ($0 < \varepsilon < 1, N \ge 2$): $d \le \min\!\left\{D, \left\lceil C\dfrac{\ln N}{\varepsilon^2}\right\rceil\right\}$ zachová $(1-\varepsilon)\|x_i-x_j\|_2^2 \le \|f(x_i)-f(x_j)\|_2^2 \le (1+\varepsilon)\|x_i-x_j\|_2^2$.
- **NMF ($X, W, H \ge 0$):**
  $$\min_{W, H \ge 0} \frac{1}{2}\|X - WH\|_F^2, \qquad \text{pro pevné } W:\; H_* = (W^T W)^{-1} W^T X$$
- **Klasické MDS:** $\Delta^{(2)} = (\delta_{ij}^2)$, centrovací matice $J = I - \frac{1}{N}\mathbf{1}\mathbf{1}^T$,
  $$B = -\frac{1}{2} J \Delta^{(2)} J, \qquad B_{ij} = -\frac{1}{2}\left(\Delta_{ij}^2 - \overline{\Delta_{i\cdot}^2} - \overline{\Delta_{\cdot j}^2} + \overline{\Delta_{\cdot\cdot}^2}\right), \qquad Y = Q_d \Lambda_d^{1/2}$$
  *(Jsou-li $\delta_{ij}$ eukleidovské, pak $B = X_c X_c^T \succeq 0$; pro ne-eukleidovské $\Delta$ ber jen $d$ největších **kladných** $\lambda_i > 0$.)* Minimalizuje $\operatorname{Strain}(Y) = \|B - YY^T\|_F^2$. **Metrické MDS** minimalizuje $\operatorname{Stress}(Y) = \sum_{i<j}(\delta_{ij} - \|y_i - y_j\|_2)^2$.
- **t-SNE:**
  $$p_{j \mid i} = \frac{\exp\!\bigl(-\|x_i - x_j\|_2^2 / (2\sigma_i^2)\bigr)}{\sum_{\ell \neq i} \exp\!\bigl(-\|x_i - x_\ell\|_2^2 / (2\sigma_i^2)\bigr)}, \quad H(P_i) = -\sum_{j \neq i} p_{j \mid i}\log_2 p_{j \mid i}, \quad \operatorname{Perp}(P_i) = 2^{H(P_i)}, \quad p_{ij} = \frac{p_{j\mid i} + p_{i\mid j}}{2N}$$
  $$q_{ij} = \frac{(1 + \|y_i - y_j\|_2^2)^{-1}}{\sum_{k \neq \ell}(1 + \|y_k - y_\ell\|_2^2)^{-1}}\quad (i \neq j), \qquad \text{minimalizuje } D_{\text{KL}}(P \parallel Q) = \sum_{i \neq j} p_{ij} \log \frac{p_{ij}}{q_{ij}}$$
- **UMAP:** $w_{i\to j} = \exp\!\left(-\frac{\max\{0, \delta_{ij}-\rho_i\}}{\sigma_i}\right)$, $w_{ij} = w_{i\to j} + w_{j\to i} - w_{i\to j}w_{j\to i}$, $q_{ij} = \frac{1}{1 + a\|y_i-y_j\|_2^{2b}}$ ($a, b > 0$).

---

## 8. Entropie a vzájemná informace (`Kap. 8` · `Cv. 8` · 🔴 PP2 Př. 4)

*(Základ vždy $\log_2$ [bit], konvence $0\log_2 0 = 0$; na kalkulačce $\log_2 p = \frac{\ln p}{\ln 2}$.)*

### 8.1 Vlastní informace, Shannonova entropie, meze a variance
- **Vlastní informace (překvapení):** $\iota(p) = -\log_2 p$ [bit]; $\iota(pq) = \iota(p) + \iota(q)$.
- **Binární entropie & meze:** $h(p) = -p\log_2 p - (1-p)\log_2(1-p)$; $0 \le H(X) \le \log_2 m$ *(pro $|\mathcal{X}| = m$)*.
- **Invariance vs. rozptyl/korelace:**
  - $H(cY) = H(Y)$, zatímco $\operatorname{Var}(cY) = c^2 \operatorname{Var}(Y)$.
  - $\operatorname{Var}(Y) = \mathbb{E}[Y^2] - (\mathbb{E}[Y])^2$, $\operatorname{Cov}(W, Y) = \mathbb{E}[WY] - \mathbb{E}[W]\mathbb{E}[Y]$, $\rho_{W, Y} = \dfrac{\operatorname{Cov}(W, Y)}{\sqrt{\operatorname{Var}(W)\operatorname{Var}(Y)}}$.

### 8.2 Kontingenční tabulka, sdružená a podmíněná entropie *(🔴 PP2 Př. 4)*
- **Tabulky pravděpodobností (orientace PP2 / `cv08`: $Y$ v řádcích, $X$ ve sloupcích):**
  - **Celkový počet:** $N = \sum_{x, y} n_{y, x}$ · **Sdružená:** $p(x, y) = \dfrac{n_{y, x}}{N}$.
  - **Marginální:** $p_X(x) = \sum_y p(x, y)$ *(součet sloupce)*, $p_Y(y) = \sum_x p(x, y)$ *(součet řádku)*, roh $= 1$ *(v orientaci $Y$ v řádcích, $X$ ve sloupcích; při prohození orientace viz sčítání dle proměnné)*.
  - **Podmíněná:** $p(y \mid x) = \dfrac{p(x, y)}{p_X(x)}$ *(každý sloupec se sčítá do $1$)*.
  - **Empirické odhady ($X$ v řádcích $i$, $Y$ ve sloupcích $j$, značení přednášky):**
    $$\widehat{p}(x_i, y_j) = \frac{n_{ij}}{N}, \quad \widehat{p}_X(x_i) = \frac{n_{i\cdot}}{N}, \quad \widehat{p}_Y(y_j) = \frac{n_{\cdot j}}{N}, \quad \widehat{p}(y_j \mid x_i) = \frac{n_{ij}}{n_{i\cdot}}, \quad \widehat{p}(x_i \mid y_j) = \frac{n_{ij}}{n_{\cdot j}}$$
- **Marginální entropie:**
  $$H(X) = -\sum_x p_X(x)\log_2 p_X(x), \qquad H(Y) = -\sum_y p_Y(y)\log_2 p_Y(y)$$
- **Podmíněná a sdružená entropie** *(v testech PP2 se objevují OBĚ cesty — A i B)*:
  - **Cesta A — přes tabulku $p(y \mid x)$** *(varianta `t2`)*:
    $$H(Y \mid X = x) = -\sum_y p(y \mid x)\log_2 p(y \mid x), \qquad H(Y \mid X) = \sum_x p_X(x)\, H(Y \mid X = x)$$
  - **Cesta B — přes sdruženou entropii a řetízkové pravidlo** *(varianty `test1`, `petr1`)*:
    $$H(X, Y) = -\sum_{x, y} p(x, y)\log_2 p(x, y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$$
    $$\implies H(Y \mid X) = H(X, Y) - H(X), \qquad H(X \mid Y) = H(X, Y) - H(Y)$$

### 8.3 Křížová entropie, KL-divergence a klasifikační log-loss
- **Křížová entropie & KL-divergence:**
  $$H_\times(P, Q) = -\sum_x P(x)\log_2 Q(x), \qquad D_{\text{KL}}(P \| Q) = H_\times(P, Q) - H(P) = \sum_{x: P(x)>0} P(x)\log_2 \frac{P(x)}{Q(x)} \ge 0$$
  *(Není metrika — porušuje symetrii i $\triangle$-nerovnost; $D_{\text{KL}}(P\parallel Q) = 0 \iff P = Q$; $H_\times(P,P) = H(P)$; při $Q(x) = 0$ a $P(x) > 0 \implies +\infty$.)*
- **Klasifikační log-loss:** $L = -\log_2 q_c$ *(pro skutečnou třídu $c$)*. Průměrný log-loss podmíněného modelu $q(y\mid x) = p(y\mid x)$ je $H(Y \mid X)$, marginálního $q(y) = p_Y(y)$ je $H(Y)$; zlepšení $= H(Y) - H(Y \mid X) = I(X; Y)$.

### 8.4 Vzájemná informace (MI), NMI, nezávislost a determinace *(🔴 PP2 Př. 4)*
- **Vzájemná informace (MI) & Informační zisk (stromy):**
  $$I(X; Y) = H(Y) - H(Y \mid X) = H(X) - H(X \mid Y) = H(X) + H(Y) - H(X, Y) = D_{\text{KL}}(P_{XY} \| P_X P_Y) = \sum_{x,y : p(x,y)>0} p(x,y)\log_2 \frac{p(x,y)}{p_X(x)p_Y(y)}$$
  $$\operatorname{IG}(S, Y) = I(S; Y) = H(Y) - H(Y \mid S), \qquad 0 \le I(X; Y) \le \min\{H(X), H(Y)\}$$
- **Normalizovaná vzájemná informace (NMI — kurzový vzorec, pro $H(X) + H(Y) > 0$):**
  $$\operatorname{NMI}(X, Y) = \frac{2\, I(X; Y)}{H(X) + H(Y)} \in [0, 1]$$
- **Test nezávislosti & deterministická vazba:**
  - $X \perp Y \iff I(X; Y) = 0 \iff \forall x, y:\; p(x, y) = p_X(x)\, p_Y(y) \implies H(Y \mid X) = H(Y),\; H(X, Y) = H(X) + H(Y)$.
  - $Y = f(X) \implies H(Y \mid X) = 0$ a $I(X; Y) = H(Y)$. **$\operatorname{NMI}(X, Y) = 1$** vyžaduje **oboustrannou** determinaci ($H(Y\mid X) = H(X\mid Y) = 0$); pro jednosměrnou $Y = f(X)$ s $H(X) > H(Y)$ platí $\operatorname{NMI} = \frac{2H(Y)}{H(X)+H(Y)} < 1$.

### 8.5 Huffmanův kód a bezztrátová komprese
- **Pevná délka pro $m$ symbolů:** $\lceil \log_2 m \rceil$ bitů. **Průměrná délka kódu:** $L = \sum_{i=1}^m p_i l_i$ *(pro $N$ symbolů: $NL$)*.
- **Shannonovy meze:** $H(X) \le L < H(X) + 1$. **Úspora oproti pevné délce:** $\dfrac{L_{\text{pevné}} - L}{L_{\text{pevné}}} \cdot 100\,\%$.

---

## 9. Matematické základy shlukování a validace (`Kap. 9` · `Cv. 9`)

### 9.1 Základní typy shlukování ($X = \{x_1, \dots, x_n\}$, $\mathcal{C} = \{C_1, \dots, C_K\}$, $C_i \neq \emptyset$)
- **Rozklad (partition):** $C_i \cap C_j = \emptyset$ ($i \neq j$), $\bigcup_{i=1}^K C_i = X$. **Pokrytí:** $\bigcup_{i=1}^K C_i = X$ *(překryvy povoleny)*. **Se šumem:** $\bigcup_i C_i \subseteq X$, šum $= X \setminus \bigcup_i C_i$.

### 9.2 Rozdělovací metody: k-means a k-medoids
- **k-means — účelová funkce (WCSS / SSE) a centroid:**
  $$J(\mathcal{C}) = \mathrm{WCSS} = \sum_{j=1}^K \sum_{x \in C_j} \|x - c_j\|_2^2, \qquad c_j = \frac{1}{|C_j|}\sum_{x \in C_j} x$$
  - **Optimalita průměru (rozklad čtverců):** $\sum_{x\in C}\|x - z\|_2^2 = \sum_{x\in C}\|x - c\|_2^2 + |C|\,\|z - c\|_2^2$.
  - **Voronoiova buňka:** $S_j = \{x : \|x - c_j\|_2 \le \|x - c_i\|_2\ \forall i\}$. Složitost: $O(tnKD)$ ($t$ iterací).
- **k-medoids (PAM):** $m_j = \arg\min_{y \in C_j} \sum_{x \in C_j} d(x, y)$, $J_{\text{med}}(\mathcal{C}) = \sum_{j=1}^K \sum_{x \in C_j} d(x, m_j)$. *(PAM: čas $O(n^2D + Kn^2 + tK(n-K)^2)$, paměť $O(n^2)$.)*

### 9.3 Hierarchické shlukování (HAC), linkage a ultrametrika
- **Hierarchie $\mathcal{H} \subseteq 2^X$:** $X \in \mathcal{H}$, $\forall i: \{x_i\} \in \mathcal{H}$, a $A, B \in \mathcal{H} \implies A \cap B \in \{\emptyset, A, B\}$.
- **Linkage kritéria:**
  - **Single (SL):** $d_{\mathrm{SL}}(C_i, C_j) = \min_{x\in C_i, y\in C_j} d(x, y)$
  - **Complete (CL):** $d_{\mathrm{CL}}(C_i, C_j) = \max_{x\in C_i, y\in C_j} d(x, y)$
  - **Average (AL):** $d_{\mathrm{AL}}(C_i, C_j) = \dfrac{1}{|C_i||C_j|}\sum_{x\in C_i, y\in C_j} d(x, y)$
  - **Centroid (Ce):** $d_{\mathrm{Ce}}(C_i, C_j) = d(c_i, c_j)$ *(pozor: může mít inverze $\implies$ nemusí indukovat ultrametriku!)*
  - **Ward (W — nárůst WCSS):** $d_W(C_i, C_j) = \dfrac{|C_i||C_j|}{|C_i| + |C_j|}\,\|c_i - c_j\|_2^2 = |C_i|\,\|c_i - c_{ij}\|_2^2 + |C_j|\,\|c_j - c_{ij}\|_2^2$, $c_{ij} = \dfrac{|C_i|c_i + |C_j|c_j}{|C_i| + |C_j|}$.
  - **Minimum energy (ME):** $d_{\mathrm{ME}}(C_i, C_j) = \dfrac{|C_i||C_j|}{|C_i| + |C_j|}\bigl(2d_{\mathrm{AL}}(C_i, C_j) - d_{\mathrm{AL}}(C_i, C_i) - d_{\mathrm{AL}}(C_j, C_j)\bigr)$ *(včetně párů $(x,x)$)*.
- **Ultrametrika dendrogramu:** $d_U(x, z) \le \max\{d_U(x, y), d_U(y, z)\}$ *(zaručeno bez inverzí pro SL, CL, AL, Ward, ME)*.
- **Složitosti HAC:** naivní $O(n^3 + n^2D)$ čas / $O(n^2)$ paměť; SL/CL/AL/Ward $O(n^2 + n^2D)$; rekurzivní binární k-means $O(tnDh)$.

### 9.4 Fuzzy c-means, GMM/EM, DBSCAN a Spektrální shlukování
- **Fuzzy c-means:** $u_{ij} \in [0, 1]$, $\sum_{j=1}^K u_{ij} = 1$, váhy centroidů $u_{ij}^m$ ($m > 1$), složitost $O(tnKD)$.
- **GMM a EM algoritmus:**
  - **Směs & log-věrohodnost:** $p(x) = \sum_{j=1}^K \pi_j \mathcal{N}(x \mid c_j, \Sigma_j)$ ($\pi_j \ge 0$, $\sum_j \pi_j = 1$), $\ell = \sum_{i=1}^n \log p(x_i)$.
  - **E-krok:** $\gamma_{ij} = \dfrac{\pi_j \mathcal{N}(x_i \mid c_j, \Sigma_j)}{\sum_{\ell=1}^K \pi_\ell \mathcal{N}(x_i \mid c_\ell, \Sigma_\ell)}$.
  - **M-krok** ($n_j = \sum_{i=1}^n \gamma_{ij}$): $\pi_j = \dfrac{n_j}{n}$, $c_j = \dfrac{1}{n_j}\sum_{i=1}^n \gamma_{ij} x_i$, $\Sigma_j = \dfrac{1}{n_j}\sum_{i=1}^n \gamma_{ij}(x_i - c_j)(x_i - c_j)^T$.
  - **Ostré přiřazení:** $C_j = \{x_i : j = \arg\max_\ell \gamma_{i\ell}\}$ *(pro stejná $\pi_j$ a $\Sigma_j = \sigma^2 I$ při $\sigma^2 \to 0$ přechází v k-means)*.
- **DBSCAN:** $N_\varepsilon(x) = \{y \in X : d(x, y) \le \varepsilon\}$ *(včetně samotného $x$!)*. **Jádrový:** $|N_\varepsilon(x)| \ge \mathrm{MinPts}$; **hraniční:** $|N_\varepsilon(x)| < \mathrm{MinPts}$ a $x \in N_\varepsilon(y)$ jádrového $y$; **šum:** ostatní. *(Složitost: $O(n\log n)$ s indexem v nízké dim., nejhůře $O(n^2)$.)*
- **Spektrální shlukování:** matice podobnosti $W$ (Gaussova $W_{ij} = \exp(-d(x_i,x_j)^2/(2\sigma^2))$ pro $i \neq j$, $W_{ii}=0$, nebo $k$-NN), stupňová $D_g = \operatorname{diag}(\sum_j W_{ij})$, Laplacián $L = D_g - W$, normalizovaný $L_{\text{sym}} = I - D_g^{-1/2} W D_g^{-1/2}$. Postup: $K$ vl. vektorů k $K$ **nejmenším** vl. číslům $L_{\text{sym}} \to$ normalizace řádků $\to$ k-means. *(Složitost hustý graf: $O(n^2D) + O(n^3) + O(tnK^2)$.)*

### 9.5 Interní validační indexy
- **Silhouette index (SI)** *(vyšší lepší, $[-1,1]$, $O(n^2D)$)* pro $x_i \in C_j$:
  $$a_i = \frac{1}{|C_j| - 1}\sum_{y \in C_j \setminus \{x_i\}} d(x_i, y), \qquad b_i = \min_{p \neq j}\frac{1}{|C_p|}\sum_{y \in C_p} d(x_i, y), \qquad s_i = \frac{b_i - a_i}{\max\{a_i, b_i\}}, \qquad SI = \frac{1}{n}\sum_{i=1}^n s_i$$
- **Dunnův index (DI)** *(vyšší lepší, $O(n^2D)$)*:
  $$DI = \frac{\min_{1 \le i < j \le K} d_{\mathrm{SL}}(C_i, C_j)}{\max_{1 \le i \le K} \operatorname{diam}(C_i)}, \qquad \operatorname{diam}(C) = \max_{x, y \in C} d(x, y)$$
- **Daviesův–Bouldinův index (DB)** *(**NIŽŠÍ lepší $\to 0$!**, $O(nD + K^2D)$)*:
  $$DB = \frac{1}{K}\sum_{i=1}^K \max_{j \neq i}\frac{\sigma_i + \sigma_j}{d(c_i, c_j)}, \qquad \sigma_i = \frac{1}{|C_i|}\sum_{x \in C_i} d(x, c_i)$$
- **Calinskiho–Harabaszův index (CH)** *(vyšší lepší, $O(nD)$)*:
  $$CH = \frac{\sum_{j=1}^K |C_j|\,\|c_j - c\|_2^2}{\mathrm{WCSS}} \cdot \frac{n - K}{K - 1}, \qquad c = \frac{1}{n}\sum_{i=1}^n x_i$$

### 9.6 Externí validační indexy ($\mathcal{C}=\{C_1,\dots,C_K\}$ vs. reference $\mathcal{P}=\{P_1,\dots,P_q\}$, $n_{ij} = |C_i \cap P_j|$)
- **Párové počty ($a=\mathrm{TP}, b=\mathrm{FP}, c=\mathrm{FN}, d=\mathrm{TN}$, $M = \binom{n}{2} = a+b+c+d$):**
  $$a = \sum_{i=1}^K \sum_{j=1}^q \binom{n_{ij}}{2}, \qquad b = \sum_{i=1}^K \binom{n_{i\cdot}}{2} - a, \qquad c = \sum_{j=1}^q \binom{n_{\cdot j}}{2} - a$$
- **Indexy z dvojic:**
  $$RI = \frac{a + d}{\binom{n}{2}}, \quad \mathrm{Precision} = \frac{a}{a + b}, \quad \mathrm{Recall} = \frac{a}{a + c}, \quad F_1 = \frac{2a}{2a + b + c}, \quad FM = \frac{a}{\sqrt{(a+b)(a+c)}}, \quad J = \frac{a}{a + b + c}$$
  $$ARI = \frac{a - AB / M}{(A + B)/2 - AB / M}, \qquad \text{kde } M = \binom{n}{2},\; A = a + b,\; B = a + c$$
- **Přiřazení objektů & informační indexy** *(vše kromě ACC v $O(n+Kq)$)*:
  $$ACC = \frac{1}{n}\max_{\pi \in S_K}\sum_{i=1}^K n_{i, \pi(i)} \quad (\text{maďarský alg. } O(n + \max(K,q)^3)), \qquad \mathrm{Purity} = \frac{1}{n}\sum_{i=1}^K \max_{1 \le j \le q} n_{ij}$$
  $$I(\mathcal{C}; \mathcal{P}) = \sum_{i, j : p_{ij} > 0} p_{ij}\log_2\frac{p_{ij}}{p_{i\cdot} p_{\cdot j}}, \qquad NMI = \frac{2\, I(\mathcal{C}; \mathcal{P})}{H(\mathcal{C}) + H(\mathcal{P})} \qquad \left(p_{ij} = \frac{n_{ij}}{n}\right)$$
