# 1 Algebry a uspořádané množiny

> Zdroj: MI56-1C.pdf

V této kapitole zavedeme základní pojmy algebry a teorie uspořádaných množin. Cílem je ukázat konstrukci algebraických struktur od grupoidů až po vektorové prostory a zároveň vysvětlit vlastnosti uspořádání, svazů a Booleových algeber, které nám umožní matematicky uchopit a strukturovat data.

## 1.1 Základní pojmy

### Definice 1.1 (Kartézský součin, relace, funkce a operace)

Nechť $A, B, A_1, \dots, A_n$ jsou množiny:

- **Kartézský součin:** $A_1 \times \dots \times A_n = \{(a_1, \dots, a_n) \mid a_i \in A_i \text{ pro } i \in \{1, \dots, n\}\}$. Pro $n$ kopií téže množiny píšeme $A^n$.
- **Relace:** $n$-ární relace $R$ je podmnožina $R \subseteq A_1 \times \dots \times A_n$. Pro $n = 2$ jde o binární relaci. Je-li $A = B$, jde o homogenní binární relaci a píšeme $aRb \iff (a, b) \in R$.
- **Funkce (Zobrazení):** Zobrazení $f : A \to B$ je binární relace $f \subseteq A \times B$ splňující $\forall a \in A\ \exists! b \in B : (a, b) \in f$ (značíme $f(a) = b$).
- **Operace:** $n$-ární operace $\omega$ na množině $A$ je zobrazení $\omega : A^n \to A$. Speciálně: unární ($n = 1$), binární ($n = 2$), nulární ($n = 0$, odpovídá výběru konstantního prvku z $A$).

### Definice 1.2 (Vlastnosti binární operace)

Nechť $G$ je neprázdná množina a $\circ : G \times G \to G$ je binární operace na $G$. Řekneme, že operace $\circ$ je:

- **Uzavřená na $G$:** $\forall a, b \in G : a \circ b \in G$.
- **Asociativní:** $\forall a, b, c \in G : (a \circ b) \circ c = a \circ (b \circ c)$.
- **Komutativní:** $\forall a, b \in G : a \circ b = b \circ a$.
- **Idempotentní:** $\forall a \in G : a \circ a = a$.
- **S jednotkovým (neutrálním) prvkem:** Existuje prvek $e \in G$ takový, že $\forall a \in G : a \circ e = e \circ a = a$.
- **S nulovým (agresivním) prvkem:** Existuje prvek $z \in G$ takový, že $\forall a \in G : a \circ z = z \circ a = z$.
- **S inverzními prvky:** Ke každému prvku $a \in G$ existuje prvek $a^{-1} \in G$ takový, že $a \circ a^{-1} = a^{-1} \circ a = e$, kde $e$ je neutrální prvek operace $\circ$.

Dále pro dvě binární operace $+$ a $\cdot$ na téže množině $G$ definujeme:

- **Oboustrannou distributivitu** operace $\cdot$ vůči operaci $+$, pokud pro všechny $a, b, c \in G$ platí:

$$a \cdot (b + c) = (a \cdot b) + (a \cdot c) \quad \text{a} \quad (b + c) \cdot a = (b \cdot a) + (c \cdot a).$$

### Definice 1.3 (Relační a algebraická struktura)

Nechť $M$ je neprázdná množina (tzv. **nosič**):

- **Relační struktura:** Je dvojice $(M, \mathcal{R})$, kde $\mathcal{R} = \{R_1, R_2, \dots\}$ je množina relací na $M$ (např. uspořádaná množina $(P, \le)$ nebo graf $(V, E)$).
- **Algebraická struktura (Algebra):** Je dvojice $(M, \Omega)$, kde $\Omega = \{\omega_1, \omega_2, \dots\}$ je množina operací na $M$ (např. grupa $(G, \cdot, {}^{-1}, e)$ nebo svaz $(L, \wedge, \vee)$).

Typ struktury (tzv. **signatura**) určuje počty a arity jednotlivých relací a operací.

### Definice 1.4 (Ekvivalence, kongruence a faktorová množina)

**Relace ekvivalence** $\epsilon$ na množině $A$ je binární relace tvořící relační strukturu $(A, \epsilon)$, která je:

- **reflexivní:** $\forall a \in A : (a, a) \in \epsilon$,
- **symetrická:** $\forall a, b \in A : (a, b) \in \epsilon \implies (b, a) \in \epsilon$,
- **tranzitivní:** $\forall a, b, c \in A : ((a, b) \in \epsilon \wedge (b, c) \in \epsilon) \implies (a, c) \in \epsilon$.

Relace $\epsilon$ dělí množinu $A$ na disjunktní třídy ekvivalence $[a] = \{x \in A \mid (a, x) \in \epsilon\}$, které tvoří faktorovou množinu $A/\epsilon$.

Ekvivalence $\epsilon$ na algebře se nazývá **kongruence**, pokud zachovává její operace, tj. pro všechna $a, b, a_1, a_2, b_1, b_2 \in A$ platí:

- pro unární operaci $f$: $(a, b) \in \epsilon \implies (f(a), f(b)) \in \epsilon$,
- pro binární operaci $\circ$: $((a_1, a_2) \in \epsilon \wedge (b_1, b_2) \in \epsilon) \implies (a_1 \circ b_1, a_2 \circ b_2) \in \epsilon$.

### Příklad 1.1 (Kongruence modulo $p$)

Relace $a \equiv b \pmod{p} \iff p \mid (a - b)$ je kongruence na algebře $(\mathbb{Z}, +, \cdot)$. Faktorová množina $\mathbb{Z}_p = \mathbb{Z}/\equiv_p = \{[0], [1], \dots, [p-1]\}$ tvoří množinu zbytkových tříd. V $\mathbb{Z}_5$ platí $[3] + [4] = [7] = [2]$ a $[3] \cdot [4] = [12] = [2]$.

### Definice 1.5 (Podalgebra, homomorfismus a izomorfismus)

Nechť $A = (M, \Omega_A)$ a $B = (N, \Omega_B)$ jsou algebraické struktury stejného typu.

- **Podalgebra:** Podmnožina $P \subseteq M$ tvoří podalgebru, je-li uzavřená vůči všem operacím z $\Omega_A$ (např. podsvaz, podgrupa, podprostor).
- **Homomorfismus:** Zobrazení $h : M \to N$ zachovávající operace. Pro každou $n$-ární operaci $\omega \in \Omega$ a prvky $a_1, \dots, a_n \in M$ platí:

$$h(\omega_A(a_1, \dots, a_n)) = \omega_B(h(a_1), \dots, h(a_n)).$$

Speciálně pro dvě grupy $A = (M, e_M, {}^{-1}, \circ_M)$ a $B = (N, e_N, {}^{-1}, \circ_N)$ je zobrazení $h : M \to N$ homomorfismem, pokud platí:
1. $h(e_M) = e_N$,
2. $\forall a \in M : h(a^{-1}) = (h(a))^{-1}$,
3. $\forall a, b \in M : h(a \circ_M b) = h(a) \circ_N h(b)$.

- **Izomorfismus:** Bijektivní homomorfismus. Existuje-li izomorfismus mezi algebrami $A$ a $B$, říkáme, že jsou izomorfní ($A \cong B$).

## 1.2 Částečně uspořádaná množina (Poset)

### Definice 1.6 (Poset, porovnatelnost, závory, infimum a supremum)

**Částečně uspořádaná množina** neboli **poset** (z angl. *partially ordered set*) je relační struktura $(P, \le)$, kde $P$ je neprázdná množina a $\le \subseteq P \times P$ je homogenní binární relace částečného uspořádání, tj. relace:

- **reflexivní:** $\forall a \in P : a \le a$,
- **antisymetrická:** $\forall a, b \in P : (a \le b \wedge b \le a) \implies a = b$,
- **tranzitivní:** $\forall a, b, c \in P : (a \le b \wedge b \le c) \implies a \le c$.

V posetu $(P, \le)$ zavádíme následující pojmy:

- Prvky $a, b \in P$ jsou **porovnatelné**, pokud $a \le b$ nebo $b \le a$; jinak jsou neporovnatelné (značíme $a \parallel b$).
- Nechť $A \subseteq P$. Prvek $x \in A$ je:
  - minimální ($\forall y \in A : y \le x \implies y = x$),
  - maximální ($\forall y \in A : x \le y \implies y = x$),
  - nejmenší ($\forall y \in A : x \le y$),
  - největší ($\forall y \in A : y \le x$).
- Prvek $x \in P$ je **dolní závora** množiny $A$, pokud $\forall a \in A : x \le a$. Prvek $x \in P$ je **horní závora** množiny $A$, pokud $\forall a \in A : a \le x$.
- Největší dolní závora množiny $A$ v $P$ (pokud existuje) se nazývá **infimum** množiny $A$ a značí se $\inf A$.
- Nejmenší horní závora množiny $A$ v $P$ (pokud existuje) se nazývá **supremum** množiny $A$ a značí se $\sup A$.

### Definice 1.7 (Pokrývání a Hasseův diagram)

Řekneme, že prvek $b \in P$ **pokrývá** prvek $a \in P$ (značíme $a \lessdot b$), pokud $a < b$ a neexistuje žádný prvek $c \in P$ takový, že $a < c < b$.

**Hasseův diagram** konečného posetu $(P, \le)$ je orientovaný graf, jehož vrcholy jsou prvky množiny $P$ a hrana vede od $a$ k $b$ právě tehdy, když $a \lessdot b$. Graf se kreslí tak, že prvek $b$ je umístěn výše než prvek $a$.

### Příklad 1.2

Vlastnosti a struktura posetů:

1. $(\mathbb{N}, \le)$ je poset přirozených čísel s běžným uspořádáním.
2. $(\mathcal{P}(M), \subseteq)$ je potenční množina uspořádaná množinovou inkluzí. V $(\mathcal{P}(\{1, 2\}), \subseteq)$ tvoří Hasseův diagram čtverec, kde $\{1\} \parallel \{2\}$, $\emptyset$ je nejmenší a $\{1, 2\}$ největší prvek.
3. Pro $A = \{2, 3\}$ v $(\mathbb{N}^+, \mid)$ je množinou dolních závor $\{1\}$ ($\inf A = 1 = \gcd(2, 3)$) a množinou horních závor $\{6, 12, 18, \dots\}$ ($\sup A = 6 = \operatorname{lcm}(2, 3)$).

## 1.3 Svaz (Lattice)

### Definice 1.8 (Svaz)

**Svaz** $L$ lze definovat dvěma ekvivalentními způsoby:

- **Relačně:** Jako uspořádanou množinu $(L, \le)$, ve které pro každé dva prvky $a, b \in L$ existuje infimum $a \wedge b = \inf\{a, b\}$ (průsek) a supremum $a \vee b = \sup\{a, b\}$ (spojení).
- **Algebraicky:** Jako algebru $(L, \wedge, \vee)$ se dvěma binárními operacemi, které jsou komutativní, asociativní, idempotentní a splňují zákony absorpce ($a \wedge (a \vee b) = a$, $a \vee (a \wedge b) = a$).

Oba přístupy jsou ekvivalentní, přičemž uspořádání a svazové operace jsou svázány vztahem:

$$a \le b \iff a \wedge b = a \iff a \vee b = b.$$

### Definice 1.9 (Speciální typy svazů)

Nechť $L$ je svaz. Rozlišujeme následující speciální typy svazů:

- **Ohraničený svaz:** Obsahuje nejmenší prvek $0_L$ (**svazová nula**) a největší prvek $1_L$ (**svazová jednotka**).
- **Úplný svaz:** Pro libovolnou podmnožinu $S \subseteq L$ (i prázdnou či nekonečnou) existuje infimum $\bigwedge S$ a supremum $\bigvee S$. Každý úplný svaz je ohraničený.
- **Modulární svaz:** Pro všechny $a, b, c \in L$ splňuje podmínku: $a \le c \implies a \vee (b \wedge c) = (a \vee b) \wedge c$.
- **Distributivní svaz:** Pro všechny $a, b, c \in L$ splňuje identitu $a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c)$ (a duálně $a \vee (b \wedge c) = (a \vee b) \wedge (a \vee c)$).
- **Komplementární svaz:** Je ohraničený svaz $(L, \wedge, \vee, 0, 1)$, ve kterém ke každému prvku $a \in L$ existuje alespoň jeden prvek $a' \in L$ (tzv. **komplement** nebo doplňkový prvek) takový, že:

$$a \wedge a' = 0 \quad \text{a} \quad a \vee a' = 1.$$

### Příklad 1.3

Konkrétní algebry jako svazy a podsvazy:

1. $(\mathcal{P}(M), \cap, \cup)$ je úplný, ohraničený a distributivní svaz s nejmenším prvkem $0 = \emptyset$ a největším prvkem $1 = M$.
2. Množina dělitelů $D_{12} = \{1, 2, 3, 4, 6, 12\}$ s operacemi $(\gcd, \operatorname{lcm})$ tvoří ohraničený podsvaz svazu $(\mathbb{N}^+, \gcd, \operatorname{lcm})$.
3. Svaz podprostorů $(L(V), \cap, +)$ vektorového prostoru $V$ je modulární, ale není obecně distributivní.
4. V libovolném ohraničeném svazu $L$ s prvkem $0$ a $1$ platí pro prázdnou množinu $\inf \emptyset = 1$ a $\sup \emptyset = 0$ (vakuová platnost závor).
5. Protipříklady nedistributivních svazů: Svaz $N_5$ (pětiúhelník) je nejmenší svaz, který není modulární. Svaz $M_3$ (diamant) je modulární, ale není distributivní. Svaz je distributivní právě tehdy, když neobsahuje podsvaz izomorfní s $N_5$ ani $M_3$.

## 1.4 Booleova algebra

### Definice 1.10 (Booleova algebra, atomy a princip duality)

Booleova algebra je struktura $(B, \wedge, \vee, \neg, 0, 1)$, kde $(B, \wedge, \vee, 0, 1)$ je distributivní ohraničený svaz a unární operace komplementu $\neg$ splňuje $a \wedge \neg a = 0$ a $a \vee \neg a = 1$. Platí De Morganovy zákony.

**Princip duality:** Záměnou operací $\wedge \iff \vee$ a prvků $0 \iff 1$ v libovolné platné identitě Booleovy algebry získáme identitu, která je rovněž platná.

Prvek $a > 0$ je **atom**, pokud neexistuje $x \in B$ takové, že $0 < x < a$. Booleova algebra je **atomická**, pokud je každý její prvek supremem atomů, které pod ním leží.

### Příklad 1.4

Příklady Booleových algeber:

1. Dvouprvková Booleova algebra $\mathbb{B} = (\{0, 1\}, \wedge, \vee, \neg, 0, 1)$.
2. Potenční algebra $(\mathcal{P}(M), \cap, \cup, \setminus, \emptyset, M)$, kde atomy tvoří jednoprvkové množiny $\{m\}$ pro $m \in M$.

## 1.5 Od algeber s jednou operací po vektorové prostory

### Definice 1.11 (Algebraické struktury)

Nechť $G$ je neprázdná množina a $\circ$ je binární operace na $G$:

- **Grupoid:** Struktura $(G, \circ)$, kde operace $\circ$ je uzavřená na $G$.
- **Pologrupa (semigrupa):** Asociativní grupoid.
- **Monoid:** Semigrupa s neutrálním prvkem $e$.
- **Grupa:** Monoid, kde ke každému $a \in G$ existuje inverzní prvek $a^{-1}$. Je-li operace $\circ$ komutativní, jde o abelovskou grupu.
- **Okruh:** Struktura $(R, +, \cdot)$, kde $(R, +)$ je abelovská grupa, $(R, \cdot)$ je pologrupa a operace $\cdot$ je oboustranně distributivní vůči $+$.
- **Unitární okruh** je okruh s jednotkovým prvkem $1 \ne 0$ vzhledem k násobení.
- **Dělitelé nuly:** Prvek $a \ne 0$ okruhu $(R, +, \cdot)$ se nazývá netriviální dělitel nuly, pokud existuje prvek $b \ne 0$ takový, že $a \cdot b = 0$ nebo $b \cdot a = 0$.
- **Obor integrity** je komutativní unitární okruh bez dělitelů nuly, kde pro každé $a, b \in R$ platí:

$$a \cdot b = 0 \implies a = 0 \vee b = 0.$$

- **Těleso / Pole (Field):** Komutativní okruh $(F, +, \cdot)$ s $0 \ne 1$, kde $(F \setminus \{0\}, \cdot)$ tvoří abelovskou grupu. (V české terminologii se někdy rozlišuje nekomutativní těleso a komutativní těleso neboli pole).
- **Charakteristika tělesa:** Nejmenší číslo $k \in \mathbb{N}^+$ takové, že $k \cdot 1 = \underbrace{1 + 1 + \dots + 1}_{k\text{-krát}} = 0$. Pokud takové $k$ neexistuje, je charakteristika $0$ (např. v $\mathbb{R}, \mathbb{Q}$). Pro těleso zbytkových tříd $\mathbb{Z}_p$ platí $\operatorname{char}(\mathbb{Z}_p) = p$.

### Příklad 1.5

Uvažujme množinu zbytkových tříd po dělení číslem $5$: $\mathbb{Z}_5 = \{[0], [1], [2], [3], [4]\}$.

**Tabulka 1: Cayleyho tabulky pro $(\mathbb{Z}_5, +)$ a $(\mathbb{Z}_5 \setminus \{[0]\}, \cdot)$**

Aditivní grupa $(\mathbb{Z}_5, +)$:

| $+$ | $[0]$ | $[1]$ | $[2]$ | $[3]$ | $[4]$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $[0]$ | $[0]$ | $[1]$ | $[2]$ | $[3]$ | $[4]$ |
| $[1]$ | $[1]$ | $[2]$ | $[3]$ | $[4]$ | $[0]$ |
| $[2]$ | $[2]$ | $[3]$ | $[4]$ | $[0]$ | $[1]$ |
| $[3]$ | $[3]$ | $[4]$ | $[0]$ | $[1]$ | $[2]$ |
| $[4]$ | $[4]$ | $[0]$ | $[1]$ | $[2]$ | $[3]$ |

Multiplikativní grupa $(\mathbb{Z}_5 \setminus \{[0]\}, \cdot)$:

| $\cdot$ | $[1]$ | $[2]$ | $[3]$ | $[4]$ |
| :---: | :---: | :---: | :---: | :---: |
| $[1]$ | $[1]$ | $[2]$ | $[3]$ | $[4]$ |
| $[2]$ | $[2]$ | $[4]$ | $[1]$ | $[3]$ |
| $[3]$ | $[3]$ | $[1]$ | $[4]$ | $[2]$ |
| $[4]$ | $[4]$ | $[3]$ | $[2]$ | $[1]$ |

Struktura $(\mathbb{Z}_5, +)$ tvoří abelovskou grupu:

- *Uzavřenost a asociativita:* Operace je definována předpisem $[a] + [b] = [a + b]$ na třídách ekvivalence celých čísel.
- *Komutativita:* Tabulka je symetrická podle hlavní diagonály.
- *Neutrální prvek:* Prvek $[0]$, neboť $\forall x \in \mathbb{Z}_5 : x + [0] = x$.
- *Inverzní prvky:* Množina opačných prvků: $-[0] = [0]$, $-[1] = [4]$, $-[2] = [3]$, $-[3] = [2]$, $-[4] = [1]$.

Struktura $\mathbb{Z}_5^* = (\mathbb{Z}_5 \setminus \{[0]\}, \cdot)$ tvoří abelovskou grupu:

- *Uzavřenost a asociativita:* Násobení $[a] \cdot [b] = [a \cdot b]$ nemá pro prvočíslo $5$ dělitele nuly mimo $[0]$.
- *Komutativita:* Tabulka je symetrická podle hlavní diagonály.
- *Neutrální prvek:* Jednotkový prvek $[1]$, neboť $\forall x \in \mathbb{Z}_5^* : x \cdot [1] = x$.
- *Inverzní prvky:* $[1]^{-1} = [1]$, $[2]^{-1} = [3]$, $[3]^{-1} = [2]$, $[4]^{-1} = [4]$.
- *Cykličnost:* Grupa je generována např. prvkem $[2]$, jelikož $[2]^1 = [2]$, $[2]^2 = [4]$, $[2]^3 = [3]$, $[2]^4 = [1]$.

### Příklad 1.6 (Ověření kongruence na $\mathbb{Z}_5^*$)

Mějme algebru $G = (\mathbb{Z}_5^*, \cdot)$. Ověřujeme podmínku kongruence pro dvě relace ekvivalence:

$$(a_1, a_2) \in \epsilon \wedge (b_1, b_2) \in \epsilon \implies (a_1 \cdot b_1, a_2 \cdot b_2) \in \epsilon.$$

- **První ekvivalence:** Relace $\epsilon_1$ indukuje rozklad $G/\epsilon_1 = \{\{[1], [3]\}, \{[2], [4]\}\}$. Volme ekvivalentní dvojice $([1], [3]) \in \epsilon_1$ a $([1], [3]) \in \epsilon_1$. Pro jejich součiny platí $[1] \cdot [1] = [1]$ a $[3] \cdot [3] = [9] = [4]$. Jelikož $([1], [4]) \notin \epsilon_1$, relace $\epsilon_1$ *není kongruencí*.
- **Druhá ekvivalence:** Relace $\epsilon_2$ indukuje rozklad $G/\epsilon_2 = \{\{[1], [4]\}, \{[2], [3]\}\}$. Tato relace je kongruencí, neboť součin libovolných prvků z tříd splňuje: $T_1 \cdot T_1 \subseteq T_1$, $T_1 \cdot T_2 \subseteq T_2$ a $T_2 \cdot T_2 \subseteq T_1$.

### Definice 1.12 (Vektorový prostor)

Vektorový prostor nad tělesem $T$ (např. $\mathbb{R}$ nebo $\mathbb{Z}_p$) je abelovská grupa $(V, +)$ spojená s operací skalárního násobení $\cdot : T \times V \to V$, splňující pro všechny $\mathbf{u}, \mathbf{v} \in V$ a $a, b \in T$:

- $a \cdot (\mathbf{u} + \mathbf{v}) = a \cdot \mathbf{u} + a \cdot \mathbf{v}$,
- $(a + b) \cdot \mathbf{v} = a \cdot \mathbf{v} + b \cdot \mathbf{v}$,
- $a \cdot (b \cdot \mathbf{v}) = (a \cdot b) \cdot \mathbf{v}$,
- $1 \cdot \mathbf{v} = \mathbf{v}$.

### Příklad 1.7

Přehled příkladů algebraických struktur:

1. Množina slov $\Sigma^*$ s operací konkatenace tvoří monoid s neutrálním prvkem $\varepsilon$.
2. Množina přirozených čísel s operací maxima $(\mathbb{N}, \max)$ tvoří komutativní idempotentní monoid s neutrálním prvkem $0$.
3. Množina $n$-tých odmocnin z jedničky $C_n = \left\{e^{i\frac{2k\pi}{n}} \mid k \in \{0, 1, \dots, n - 1\}\right\} \subset \mathbb{C}$ s operací násobení tvoří cyklickou abelovskou grupu.
4. **Nekomutativní grupa:** Množina reálných regulárních matic $\operatorname{GL}_n(\mathbb{R})$ řádu $n$ s operací násobení matic tvoří nekomutativní grupu.
5. $(\mathbb{N}, +)$ je monoid, $(\mathbb{Z}, +)$ je abelovská grupa, $(\mathbb{Z}, \cdot)$ je komutativní monoid a $(\mathbb{Z}, +, \cdot)$ tvoří komutativní okruh.
6. Racionální čísla $(\mathbb{Q}, +, \cdot)$ a faktorový okruh zbytkových tříd $(\mathbb{Z}_p, +, \cdot)$ modulo prvočíslo $p$ tvoří tělesa.
7. Množina uspořádaných $n$-tic reálných čísel $V = \mathbb{R}^n$ s operacemi sčítání vektorů po složkách a násobení reálným skalárem tvoří standardní vektorový prostor nad $T = \mathbb{R}$.
8. Množina polynomů $\mathbb{R}_n[x]$ stupně nejvýše $n$ s běžným sčítáním polynomů a násobení reálným číslem tvoří vektorový prostor nad $T = \mathbb{R}$.
9. Množina $V = \mathbb{Z}_2^n$ binárních vektorů délky $n$ s operací sčítání modulo $2$ (XOR) po složkách tvoří vektorový prostor nad tělesem $\mathbb{Z}_2$.
