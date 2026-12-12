# 🔍 MPI – Vlastnosti a jak je poznat (Rychlý tahák)

> **Legenda:** 🟢 splňuje / správně · 🟡 pozor / podmínka · 🔴 past / porušuje · ⚡ rychlý trik
> Kompletní vzorce: [vzorce.md](vzorce.md) · Podrobná teorie: [tahak_teorie.md](tahak_teorie.md)

## 📑 Rychlý rozcestník
1. [🔷 Hasseovy diagramy, Posety a Svazy · Kap. 1](#-1-hasseovy-diagramy-posety-a-svazy--kap-1)
2. [🔗 Binární relace, ekvivalence a kongruence · Kap. 1](#-2-binární-relace-ekvivalence-a-kongruence--kap-1)
3. [🧮 Binární operace, Cayleyho tabulky a algebry · Kap. 1](#-3-binární-operace-cayleyho-tabulky-a-algebry--kap-1)
4. [🧩 FCA, uzávěrové systémy, koncepty a asociační pravidla · Kap. 2](#-4-fca-uzávěrové-systémy-koncepty-a-asociační-pravidla--kap-2)
5. [🌫️ Fuzzy množiny a Rough sets · Kap. 3](#-5-fuzzy-množiny-a-rough-sets--kap-3)
6. [📏 Metriky, ultrametriky a podobnosti · Kap. 4](#-6-metriky-ultrametriky-a-podobnosti--kap-4)
7. [🌐 Topologické prostory · Kap. 5](#-7-topologické-prostory--kap-5)
8. [🧊 Prokletí dimenzionality a redukce dimenze · Kap. 6–7](#-8-prokletí-dimenzionality-a-redukce-dimenze--kap-67)
9. [📊 Entropie, KL-divergence a vzájemná informace · Kap. 8](#-9-entropie-kl-divergence-a-vzájemná-informace--kap-8)
10. [🎯 Shlukování, dendrogramy, DBSCAN a validace · Kap. 9](#-10-shlukování-dendrogramy-dbscan-a-validace--kap-9)

<br>

---

## 🔷 1. Hasseovy diagramy, Posety a Svazy · `Kap. 1`

### 📐 Jak poznat poset $(P, \le)$ a číst Hasseův diagram
| 📌 Vlastnost / Pojem | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Poset** | Relace je **RE + AN + TR**. V diagramu: žádné smyčky, žádné cykly, hrana $a \to b$ jen pro přímé pokrytí $a \lessdot b$ ($b$ výše). | 🔴 Tranzitivní zkratka (např. $1 \to 4$ přes $2$) → špatně nakreslený diagram. |
| **Minimální / Maximální** v $A \subseteq P$ | Koukej **jen dovnitř $A$**. Prvek, pod/nad kterým v $A$ už nic neleží. | 🟡 Může jich být **více** (neporovnatelné špičky/dna). |
| **Nejmenší / Největší** v $A \subseteq P$ | Koukej **jen dovnitř $A$**. Jeden prvek pod/nad **všemi** prvky $A$. | 🟡 Max **1** (často neexistuje). Existuje-li → rovnou $\inf(A)$ / $\sup(A)$. |
| **Dolní / Horní závory** pro $A \subseteq P$ | Koukej **do celého $P$** (i mimo $A$!). Všechny prvky pod/nad celým $A$. | 🔴 Zapomenout na prvky z $P \setminus A$ nebo na samotné prvky z $A$. |
| **$\inf(A)$ / $\sup(A)$** | **Největší** dolní závora / **nejmenší** horní závora. ⚡ V $(D_n, \mid)$: $\inf = \gcd$, $\sup = \operatorname{lcm}$. | 🔴 Remíza 2 neporovnatelných kandidátů → $\inf$/$\sup$ **NEEXISTUJE**! Nikdy nepíšeš 2 prvky. |

### 🕸️ Vlastnosti svazů z Hasseova diagramu
| 📌 Vlastnost | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Svaz** | Pro **každou dvojici** $\{x,y\}$ existuje jediné $\inf$ i jediné $\sup$. | 🔴 Tvar **„motýlek / X“** (2 body pod 2 body bez společného vítěze) → **NENÍ svaz**. |
| **Podsvaz ($S \subseteq L$)** | $S$ uzavřené na operace původního svazu: $\inf_S = \inf_L$ a $\sup_S = \sup_L$ zůstanou v $S$. | 🔴 $S$ samo vypadá jako svaz, ale bližší závora v $L$ leží mimo $S$ → **NENÍ podsvaz**. |
| **Ohraničený svaz** | Celý diagram má jediné dno $0$ (nejmenší) a jediný strop $1$ (největší). | 🟡 Konečný $D_n$ má vždy $0=1, 1=n$. Svaz $\neq$ ohraničený ($(\mathbb{N}^+, \mid)$ nemá $1$). |
| **Úplný svaz** | $\inf$ i $\sup$ existuje pro **každou** $S \subseteq L$ (i $\emptyset$, i nekonečnou). ⚡ Každý konečný svaz **JE úplný**. | 🔴 Nekonečný svaz bez $0$ nebo $1$ (např. $(\mathbb{N}^+, \mid)$, $(\mathbb{R}, \le)$) → **NENÍ úplný**. |
| **Modulární svaz** | V diagramu **NEEXISTUJE** podsvaz **$N_5$** (pentagon: asymetrické větve délky 2 a 3 mezi stejným dnem a stropem). | 🔴 Stačí najít 5 prvků tvořících $N_5$ (i bez přímých hran, pokud platí $\wedge,\vee$ v $L$) → **NENÍ modulární**. |
| **Distributivní svaz** | **NEEXISTUJE** podsvaz **$N_5$** ani **$M_3$** (diamant: 3 neporovnatelné prvky mezi stejným dnem a stropem). ⚡ Každý řetězec i každé $D_n$ **JE distributivní**. | 🟡 Nedistributivní svaz je buď nemodulární ($N_5$), nebo modulární s $M_3$. |
| **Komplementární svaz** | Ohraničený + pro každé $a$ existuje $a'$: $a \wedge a' = 0$ a $a \vee a' = 1$. ⚡ **$D_n$:** komplementární $\iff n$ **bezčtvercové** (žádné $p^2 \mid n$). | 🔴 $D_{30}$ ($2\cdot3\cdot5$) → 🟢 ANO. $D_{12}$ ($2^2\cdot3$) → 🔴 NE ($2$ nemá komplement, $\gcd(2,3)=1$, ale $\operatorname{lcm}(2,3)=6 \neq 12$). |
| **Booleova algebra** | **Distributivní + Komplementární** (ohraničený) svaz. ⚡ Konečná: $\|B\| = 2^k$, diagram = $k$-krychle. | 🟡 Atomy = prvky pokrývající přímo dno $0$. Prvek $0$ sám atom **NENÍ**. |

```text
  🔴 NENÍ SVAZ ("Motýlek"):   🔴 N5 (není modulární):     🟡 M3 (modulární, NE distrib.):
       d       e                     [1]                         [1]
      / \     / \                   /   \                       / | \
     |   \   /   |                [c]    |                    [a][b][c]
      \   \ /   /                  |    [b]                     \ | /
       \   X   /                  [a]    |                       [0]
        \ / \ /                     \   /
         b   c                       [0]
  (sup(b,c) neexistuje: d||e)   (a < c, porušuje mod.)     (a ^ (b v c) != ...)
```

> [!TIP]
> **Rychlotest $D_n$:** Každé $D_n$ je 🟢 konečný úplný ohraničený distributivní svaz. Jediná věc, co se láme, je **komplementarita / Booleova algebra**: rozlož $n$ na prvočísla — žádný exponent $\ge 2$ $\implies$ 🟢 Booleova algebra!

<br>

---

## 🔗 2. Binární relace, ekvivalence a kongruence · `Kap. 1`

| 📌 Vlastnost relace $R$ na $X$ | 🟢 V párech | 🧮 V matici relace | 🕸️ V orientovaném grafu |
| :--- | :--- | :--- | :--- |
| **Reflexivní (RE)** | $\forall x: (x,x)\in R$ | Celá hlavní diagonála $= 1$ | Smyčka v **každém** vrcholu |
| **Ireflexivní (IR)** | $\forall x: (x,x)\notin R$ | Celá hlavní diagonála $= 0$ | Žádné smyčky |
| **Symetrická (SY)** | $(x,y)\in R \implies (y,x)\in R$ | Matice symetrická ($M = M^T$) | Každá hrana mezi různými obousměrná |
| **Asymetrická (AS)** | $(x,y)\in R \implies (y,x)\notin R$ | Diagonála $0$ + nikdy $M_{ij}=M_{ji}=1$ | Bez smyček a bez obousměrných hran |
| **Antisymetrická (AN)** | $(x,y),(y,x)\in R \implies x=y$ | Mimo diagonálu nikdy $M_{ij}=M_{ji}=1$ | Bez 2-cyklů (smyčky povoleny!) |
| **Tranzitivní (TR)** | $(x,y),(y,z)\in R \implies (x,z)\in R$ | $M^2 \le M$ (booleovsky) | Každá cesta délky 2 má přímou zkratku |
| **Úplná (ÚP)** | $\forall x,y: (x,y)\in R \lor (y,x)\in R$ | $M_{ij}=1$ nebo $M_{ji}=1$ (+ diag. $1$) | Každá dvojice spojena alespoň 1 směrem |

- 🟢 **Tolerance** = **RE + SY** (třídy se mohou překrývat).
- 🟢 **Ekvivalence $\varepsilon$** = **RE + SY + TR** → dělí $X$ na disjunktní třídy $[a]_\varepsilon$ (faktorová množina $X/\varepsilon$).
- 🟢 **Poset** = **RE + AN + TR**.
- 🟡 **Kongruence na algebře:** ekvivalence **+** zachovává operace: $(a_1, a_2)\in\varepsilon \land (b_1, b_2)\in\varepsilon \implies (a_1\circ b_1, a_2\circ b_2)\in\varepsilon$.

> [!WARNING]
> **⚡ Test vyvrácení kongruence:** Vezmi 2 dvojice ze stejných tříd ekvivalence, proveď operaci → spadnou výsledky do **různých** tříd? 🔴 **NENÍ kongruence** (stačí 1 protipříklad).

<br>

---

## 🧮 3. Binární operace, Cayleyho tabulky a algebry · `Kap. 1`

### 🔍 Vlastnosti operace $\circ$ (vzorec vs. Cayleyho tabulka)
| 📌 Vlastnost | 🟢 Jak poznat ze vzorce | 🧮 Jak poznat z Cayleyho tabulky |
| :--- | :--- | :--- |
| **Uzavřenost (UZ)** | Výsledek $a \circ b$ vždy $\in G$ (pozor na dělení $0$, odčítání v $\mathbb{N}$). | Každé políčko uvnitř tabulky $\in G$. |
| **Asociativita (AS)** | Rozepsat $(a\circ b)\circ c$ a $a\circ(b\circ c)$ a porovnat. | 🟡 Z tabulky okem nejde; platí u známých operací ($+,\cdot$, matice). |
| **Komutativita (KO)** | Vzorec symetrický v $a, b$. | Tabulka symetrická podle **hlavní diagonály**. |
| **Idempotence (ID)** | $a \circ a = a$ pro všechna $a$. | Na hlavní diagonále stojí přesně hlavička. |
| **Neutrální prvek ($e$)** | Vyřešit $a \circ e = a$ a $e \circ a = a$ (nesmí záviset na $a$!). | Řádek $e$ i sloupec $e$ přesně kopírují hlavičku. |
| **Agresivní prvek ($z$)** | Vyřešit $a \circ z = z$ a $z \circ a = z$. | Celý řádek $z$ i celý sloupec $z$ obsahuje jen $z$. |
| **Inverzní prvek ($a^{-1}$)** | Vyřešit $a \circ x = e$ a $x \circ a = e$ (musí existovat a být $\in G$). | V řádku $a$ najdeš $e$ (symetricky ve sloupci); v grupě je každý prvek 1× v řádku i sloupci (**latinský čtverec**). |

### 🪜 Žebříčky struktur a typické chytáky
- **1 operace $(G, \circ)$:** Grupoid (**UZ**) → Pologrupa (**+AS**) → Monoid (**+$e$**) → Grupa (**+$a^{-1}$**) → Abelova grupa (**+KO**).
- **2 operace $(R, +, \cdot)$:**
  - **Okruh:** $(R,+)$ abelova grupa + $(R,\cdot)$ pologrupa + oboustranná distributivita $\cdot$ vůči $+$.
  - **Unitární okruh:** $+\ 1 \neq 0$ pro $\cdot$.
  - **Obor integrity:** komutativní unitární okruh + **žádní dělitelé nuly** ($ab=0 \implies a=0 \lor b=0$).
  - **Těleso / Pole:** komutativní okruh ($0 \neq 1$), kde $(R \setminus \{0\}, \cdot)$ je abelova grupa.

| 📌 Struktura (častý chyták) | 🟢 Co to je | 🔴 Proč / Jak poznat |
| :--- | :--- | :--- |
| $(\mathbb{Z}_n, +, \cdot)$ | Těleso $\iff n$ **prvočíslo** | Pro složené $n$ má dělitele nuly (v $\mathbb{Z}_4$: $2\cdot 2 = 0$ 🔴). |
| $M_{2\times 2}(\mathbb{R})$ s $+, \cdot$ | Nekomutativní unitární okruh | $AB \neq BA$ + dělitelé nuly ($\det A = 0$) → 🔴 **NENÍ** obor integrity ani těleso. |
| $(\mathbb{Q}^+, :)$ | Grupoid (jen UZ) | Dělení není asociativní: $(8:4):2 = 1 \neq 8:(4:2) = 4$ 🔴. |
| Izomorfismus konečných grup | Stejné $\|G\|$, KO a **počty prvků dle řádu** | $\mathbb{Z}_8^*$ vs. $(\mathbb{Z}_4,+)$: oba $\|G\|=4$, ale v $\mathbb{Z}_8^*$ vše $x^2=1$ (max řád 2), v $\mathbb{Z}_4$ má $[1]$ řád 4 → 🔴 **NEIZOMORFNÍ**. |
| Vektorový prostor $\mathrm{GF}(2)^n$ | Dimenze $= n$, počet vektorů $= 2^n$ | Sčítání = bitový **XOR** po složkách. Každý vektor sám sobě opačný. |

> [!IMPORTANT]
> **Rozhodovací zkratka pro $(\mathbb{Z}_n, +, \cdot)$:** $n$ prvočíslo $\implies$ 🟢 **Těleso**. $n$ složené $\implies$ 🟡 **Komutativní unitární okruh s děliteli nuly** (nikdy obor integrity!).

<br>

---

## 🧩 4. FCA, uzávěrové systémy, koncepty a asociační pravidla · `Kap. 2`

| 📌 Pojem / Vlastnost | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Izotonní vs. Antitonní** | Izotonní: $x \le y \implies f(x) \le f(y)$. Antitonní: obrací směr ($\le \implies \ge$). | 🟡 Šipky $\uparrow, \downarrow$ jsou **antitonní** (větší množina objektů má menší/stejné společné atributy). |
| **Uzávěrový operátor $\operatorname{cl}$** | 3 axiomy: **Extenzivita** ($Y \subseteq \operatorname{cl}(Y)$), **Monotonie** ($Y\subseteq Z \implies \operatorname{cl}(Y)\subseteq \operatorname{cl}(Z)$), **Idempotence** ($\operatorname{cl}(\operatorname{cl}(Y))=\operatorname{cl}(Y)$). | ⚡ Složeniny $A^{\uparrow\downarrow}$ a $B^{\downarrow\uparrow}$ jsou **vždy** uzávěrové operátory. |
| **Uzávěrový systém $\mathcal{C} \subseteq 2^X$** | (1) **$X \in \mathcal{C}$**, (2) **libovolný průnik** prvků $\mathcal{C}$ je v $\mathcal{C}$ (v konečném stačí všechny dvojice $A \cap B \in \mathcal{C}$). | 🔴 Prázdná množina $\emptyset$ v $\mathcal{C}$ být **NEMUSÍ**! |
| **Uzavřená množina** | $A^{\uparrow\downarrow} = A$ (nebo $B^{\downarrow\uparrow} = B$, resp. $\operatorname{cl}(Y)=Y$). | 🔴 Pokud se po cestě tam a zpět množina zvětší → nebyla uzavřená. |
| **Formální koncept $(A, B)$** | $A^\uparrow = B$ **zároveň** $B^\downarrow = A$. V tabulce $I$: maximální obdélník plný křížků. | 🟡 V konceptuálním svazu jde **extent nahoru** ($\subseteq$), **intent dolů** ($\supseteq$). |
| **Síla asoc. pravidla $X \Rightarrow Y$** | $\operatorname{lift} > 1$ pozitivní vazba, $= 1$ nezávislost, $< 1$ negativní vazba. $\operatorname{conf} = 1$ → 100% implikace. | 🔴 $X \cap Y = \emptyset$ povinně! Prázdná $X$ nebo $Y$ se v definici nebere. |
| **Rymon tree & Apriori** | V Rymon tree: neuzavřený itemset má níže nadmnožinu (svůj uzávěr) se **stejnou $\operatorname{supp}$**. $\operatorname{supp} < \mu$ → proříznout podstrom. | ⚡ Prořezání v Apriori: nadmnožina nemůže mít nikdy větší $\operatorname{supp}$ než podmnožina (antitonie podpory). |

> [!TIP]
> **Rychlá kontrola $\mathcal{C}_1, \mathcal{C}_2, \mathcal{C}_3$:** (1) Je tam celé $X$? Ne $\implies$ 🔴 konec. (2) Vezmi každé 2 množiny v $\mathcal{C}$, udělej $A \cap B$ — chybí výsledek v $\mathcal{C}$? $\implies$ 🔴 není uzávěrový systém.

<br>

---

## 🌫️ 5. Fuzzy množiny a Rough sets · `Kap. 3`

### 🫧 Fuzzy množiny
| 📌 Vlastnost / Množina | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Normální fuzzy množina** | Výška $h(A) = \sup_{x\in U} \mu_A(x) = 1$ (dosahuje $1$). | 🟡 $h(A) < 1$ → **subnormální**. |
| **Nosič $\operatorname{supp}(A)$** | $\{x \in U \mid \mu_A(x) > 0\}$ (**ostře** $> 0$). | 🔴 Hranice s $\mu_A(x) = 0$ do nosiče nepatří! |
| **Jádro** | $\{x \in U \mid \mu_A(x) = 1\}$. | 🟡 Pro subnormální množinu je jádro prázdné. |
| **$\alpha$-řez $A_\alpha$** | $\{x \in U \mid \mu_A(x) \ge \alpha\}$ (**neostře** $\ge$). Je to **klasická** (crisp) množina. | 🔴 Nezapisuj tam stupně příslušnosti – výsledek je jen množina prvků z $U$. |
| **t-norma vs. t-konorma** | Obě kom., asoc., monotónní. **t-norma (AND):** neutrální **$1$** ($\min, ab, \max(0,a+b-1)$). **t-konorma (OR):** neutrální **$0$** ($\max, a+b-ab, \min(1,a+b)$). | 🔴 Záměna neutrálního prvku (AND: $C(a,1)=a$; OR: $D(a,0)=a$). |

### 🧱 Rough sets $(U, R_B)$ a rozhodovací tabulky
| 📌 Vlastnost | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Přesná vs. Hrubá $X$** | 🟢 **Přesná:** $B_* X = B^* X \iff BN_B(X) = \emptyset \iff \alpha_B(X) = 1 \iff \rho_B(X) = 0$. Jinak 🟡 **hrubá** ($\rho_B(X) > 0$). | 🔴 $B_* X$ bere třídy **celé uvnitř** $X$; $B^* X$ bere třídy, které $X$ **aspoň škrtnou** ($\cap \neq \emptyset$). |
| **Konzistentní systém** | $\gamma_C(D) = 1$ (každá třída $U/R_C$ má jednotné $D$). | 🔴 2 řádky se stejnými $C$, ale různým $D$ → oba jdou do $BN$, $\gamma_C(D) < 1$. |
| **Redukt ($RED \subseteq C$)** | $\gamma_{RED}(D) = \gamma_C(D)$ **A** je **minimální inkluzí** (vyhození čehokoli sníží $\gamma$). V DNF = jednotlivé konjunkce. | 🔴 Nadmnožina s vyhoditelným atributem NENÍ redukt (jen super-redukt). |
| **Jádro ($CORE$)** | Průnik všech reduktů = atributy, bez nichž $\gamma$ klesne. ⚡ **Trik:** jednoprvkové klauzule ($\|m_{ij}\|=1$) v matici rozlišitelnosti! | 🟡 Může být $\emptyset$, když jsou dva disjunktní redukty. |

> [!NOTE]
> **QuickReduct stop podmínka:** Přidávej atribut s nejvyšším nárůstem $\gamma$. Končíš ve chvíli, kdy $\gamma_{RED}(D) = \gamma_C(D)$ (pro nekonzistentní tabulku tedy nemusí být $1$, stačí rovnost $\gamma_C(D)$!).

<br>

---

## 📏 6. Metriky, ultrametriky a podobnosti · `Kap. 4`

| 📌 Typ funkce $d(x, y)$ | 🟢 Co platí / Jak poznat | 🔴 Příklad / Red flag |
| :--- | :--- | :--- |
| **Metrika** | Nezápornost ($d\ge 0$) + Totožnost ($d=0 \iff x=y$) + Symetrie + Trojúhelníková nerovnost ($d(x,y) \le d(x,z)+d(z,y)$). | 🟢 $L_1, L_2, L_\infty, d_J, d_H, d_{Lev}, d_{LCS}, d_G$ (neorientovaný graf). |
| **Pseudometrika** | Vše jako metrika, ale **povoluje $d(x,y)=0$ pro $x\neq y$**. | 🟡 $d((x_1,x_2),(y_1,y_2)) = |x_1-y_1|$ (stejné $x_1 \implies d=0$). |
| **Quasimetrika** | **Porušuje symetrii** ($d(x,y) \neq d(y,x)$). | 🟡 Nejkratší cesta v **orientovaném** grafu, $D_{\mathrm{KL}}$. |
| **Nepodobnost (Dissimilarity)** | Nezáporná, totožnost, symetrie, ale **porušuje trojúhelníkovou nerovnost**. | 🔴 Frakční $L_p$ ($0 < p < 1$, např. $p=0{,}5$), nebo $L_2^2$. |
| **Ultrametrika** | Silná troj. nerovnost: $d(x,y) \le \max(d(x,z), d(y,z))$. ⚡ **Test na 3 bodech:** seřaď vzdálenosti $a \le b \le c \implies$ **musí platit $b = c$**! | 🟢 Diskrétní metrika, kophenetická vzdálenost dendrogramu bez inverzí. 🔴 Různé 3 délky $1, 2, 3$ → NENÍ ultrametrika. |
| **Míra podobnosti $s(x, y)$** | Symetrie + $s(x,y)=s(x,x)\iff x=y$ + $s(x,y)\le s(x,x)$ + $s(x,x)\ge 0$. | 🔴 Může být $< 0$ pro $x\neq y$ (kosinus, Pearson $\in [-1,1]$). Kosinus porušuje totožnost pro rovnoběžné vektory různé délky! |

- **Tvar uzavřené jednotkové koule $K(0,1)$ v $\mathbb{R}^2$:** 🔴 $L_{1/2}$ dovnitř prohnutá hvězda (nekonvexní → není metrika) · 🟢 $L_1$ kosočtverec · 🟢 $L_2$ kruh · 🟢 $L_\infty$ čtverec $[-1,1]^2$ · 🟢 $d_{\text{diskr}}$ celá rovina $\mathbb{R}^2$ (pro $r<1$ jen bod $0$).

> [!TIP]
> **Rychlotest trojúhelníku u ultrametriky:** Vezmi libovolné 3 body, spočti 3 vzdálenosti $a \le b \le c$. Platí $b = c$? Pokud ne ($a \le b < c$) $\implies$ 🔴 **okamžitě není ultrametrika**.

<br>

---

## 🌐 7. Topologické prostory · `Kap. 5`

### 🧩 Základní charakteristiky v $(X, \tau)$
| 📌 Vlastnost / Pojem | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Je $\tau$ topologie?** | (1) $\emptyset \in \tau$ a $X \in \tau$, (2) libovolné $\bigcup U_i \in \tau$, (3) konečný $\bigcap U_i \in \tau$. | 🔴 Chybí $\emptyset$ nebo $X$, nebo vypadne sjednocení/průnik dvou množin → **NENÍ topologie**. |
| **Otevřená / Uzavřená / Clopen** | Otevřená: $A \in \tau$. Uzavřená: $X \setminus A \in \tau$. **Clopen:** platí obojí. | 🟡 Množina nemusí být ani otevřená, ani uzavřená! (Např. $(0,1]$ v $\mathbb{R}$). |
| **$\operatorname{int}(A), \operatorname{cl}(A), \partial A$** | $\operatorname{int}(A)$ = největší otevřená $\subseteq A$. $\operatorname{cl}(A)$ = nejmenší uzavřená $\supseteq A$. $\partial A = \operatorname{cl}(A)\setminus\operatorname{int}(A)$. | ⚡ V Pawlakově topologii: $\operatorname{int}=\underline{R}$, $\operatorname{cl}=\overline{R}$, $\partial=BN_R$. |
| **Hromadný vs. Izolovaný** (konečné $X$, $V_x = \bigcap\{U\in\tau : x\in U\}$) | **Hromadný** ($x\in A'$, nemusí $\in A$): $(V_x\setminus\{x\})\cap A \neq \emptyset$. **Izolovaný** ($x\in A$): $V_x \cap A = \{x\}$. | 🔴 V konečném prostoru může být bod **mimo $A$** hromadný (např. $V_b=\{a,b\}$, $A=\{a\} \implies b\in A'$). |
| **Souvislý prostor** | Jediné clopen množiny jsou $\emptyset$ a $X$ (nejde rozdělit na 2 neprázdné disjunktní otevřené). | ⚡ Pawlakova topologie: souvislá $\iff$ jen **1** třída ekvivalence ($\ge 2$ třídy → 🔴 nesouvislá). |
| **Spojité zobrazení** $f: X \to Y$ | Pro každou $V \in \tau_Y$ (stačí báze) musí **vzor** $f^{-1}(V) \in \tau_X$. | 🔴 Kontroluj **VZORY** $f^{-1}(V)$, nikdy ne obrazy $f(U)$! |

### 🚦 Oddělovací axiomy a metrizovatelnost
- **Hierarchie:** $\text{Metrizovatelný} \implies T_2 \implies T_1 \implies T_0$ (selže-li nižší, selžou i všechny vyšší!).

| 📌 Axiom / Vlastnost | 🟢 Obecný test ($\forall x \neq y$) | ⚡ Rychlý test pro **konečné $X$** |
| :--- | :--- | :--- |
| **$T_0$ (Kolmogorov)** | $\exists U \in \tau$ obsahující **právě jeden** z $x, y$. | Všechna minimální okolí $V_x$ jsou navzájem různá. |
| **$T_1$ (Fréchet)** | $\exists U, V \in \tau$: $x\in U, y\notin U$ a $y\in V, x\notin V$ ($\iff$ každé $\{x\}$ uzavřené). | Jedině **diskrétní** topologie $\tau = \mathcal{P}(X)$! |
| **$T_2$ (Hausdorff)** | $\exists U, V \in \tau$: $x\in U, y\in V, U \cap V = \emptyset$. | Jedině **diskrétní** topologie $\tau = \mathcal{P}(X)$! |
| **Metrizovatelný** | Nutná podmínka: musí být $T_2$. | **Metrizovatelný $\iff T_2 \iff T_1 \iff \tau = \mathcal{P}(X)$** (diskrétní!). |

> [!WARNING]
> **Pawlakova topologie:** Obsahuje-li jakákoliv třída ekvivalence $\ge 2$ prvky $\implies$ 🔴 **NENÍ ani $T_0$** (ani $T_1, T_2$, ani metrizovatelná). Pro body z jedné třídy platí $V_x = V_y$.

<br>

---

## 🧊 8. Prokletí dimenzionality a redukce dimenze · `Kap. 6–7`

### 📉 Geometrie při $D \to \infty$
| 📌 Jev | 🟢 Chování / Jak poznat | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Objem $K_D(1)$** | Roste do celočíselného maxima **$D = 5$**, pak $V(K_D(r)) \to 0$. | 🔴 Hyperkrychle $C_D(r)=[-r,r]^D$ má hranu **$2r$** (ne $r$!), $V=(2r)^D$. |
| **Slupka** | Podíl vnější slupky $1 - (1 - \varepsilon/r)^D \to 1$ (hmota je u stěn a v rozích). | ⚡ Stejný vzorec pro kouli i krychli. |
| **Koncentrace vzdáleností** | $d_{\max}/d_{\min} \to 1$, $\sigma/\mu \to 0$ (všechny dvojice skoro stejně daleko). | 🟡 Platí pro pevné $N$; frakční $p < 1$ může zvýšit kontrast, ale není metrika. |
| **Směry náhodných vektorů** | Na sféře $S^{D-1}$: $\cos \to 0$ (téměř kolmé, $90^\circ$). V krychli $[0,1]^D$: **$\cos \to 0{,}75$** ($\approx 41^\circ$)! | 🔴 V $[0,1]^D$ **NEJSOU** kolmé, protože leží v 1. ortantu ($\mathbb{E}[X_i]=1/2$). |

### 🧭 Matice & Výběr metody redukce dimenze
| 📌 Pojem / Metoda | 🟢 Jak poznat (vlastnost / scénář použití) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Gramova matice** ($XX^T$ nebo $X^T X$) | Vždy **symetrická** a **pozitivně semidefinitní** ($\lambda_i \ge 0$), $G_{ii} = \|x_i\|_2^2$. | 🔴 V klasickém MDS ($B = -\frac{1}{2}J\Delta^{(2)}J$): má-li $B$ záporné $\lambda$ → vzdálenosti nejsou eukleidovské. |
| **PCA** | Lineární data, max rozptyl / min chyba rekonstrukce, ortogonální směry. | 🔴 Musíš **centrovat** data; nezaručuje oddělení tříd ani zachování všech vzdáleností. |
| **Náhodná projekce (JL)** | Extrémně velké $D$, chceš rychlost bez kovariance a přibližné $L_2$ vzdálenosti. | 🟡 $d$ roste jako $\ln N / \varepsilon^2$; poloviční $\varepsilon \implies 4\times$ větší $d$. |
| **NMF** ($X \approx WH$) | Vstup $X \ge 0$, chceš aditivní interpretovatelné části/témata. | 🔴 Komponenty **nejsou ortogonální**, ani jednoznačné, ani seřazené dle rozptylu. |
| **MDS** (klas. / metr. / nemetr.) | Na vstupu máš **jen matici vzdáleností/nepodobností** $\Delta$. | ⚡ Klasické (strain) pro $L_2$ = totéž co PCA. Nemetrické zachovává jen **pořadí**. |
| **Isomap** | Zakřivená varieta (*Swiss Roll*), chceš geodetické vzdálenosti po povrchu. | 🔴 Citlivý na zkratkové hrany a nesouvislost grafu sousedů. |
| **t-SNE / UMAP** | 2D/3D vizualizace **lokálních sousedností**. | 🔴 Mezery mezi shluky, velikosti shluků ani hustoty **NEJSOU** věrné původním datům! |

> [!IMPORTANT]
> **Rychlá volba metody:** Nemáš souřadnice (jen vzdálenosti) $\to$ **MDS**. Máš $X \ge 0$ a chceš témata $\to$ **NMF**. Svinutá plocha $\to$ **Isomap**. Jen 2D shluky na koukání $\to$ **t-SNE / UMAP**.

<br>

---

## 📊 9. Entropie, KL-divergence a vzájemná informace · `Kap. 8`

| 📌 Pojem / Vlastnost | 🟢 Jak poznat (rychlý test) | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Meze $H(X)$** | $0 \le H(X) \le \log_2 m$. $H=0 \iff$ jistota ($p=1$). $H=\log_2 m \iff$ rovnoměrné rozdělení. | 🔴 Škálování ($Y'=10Y$) **nemění** $H$, ale $\operatorname{Var}$ násobí $100\times$! Sloučení hodnot $H$ snižuje. |
| **Nezávislost $X \perp Y$** | $p(x,y) = p_X(x)p_Y(y)$ všude $\iff I(X;Y)=0 \iff \operatorname{NMI}=0 \iff H(Y\mid X)=H(Y)$. | 🔴 Stačí 1 buňka, kde $p(x,y) \neq p_X(x)p_Y(y)$ → **NEJSOU** nezávislé. |
| **Deterministická vazba** | $Y = f(X) \iff H(Y\mid X)=0 \iff I(X;Y)=H(Y)$. Bijekce $\iff \operatorname{NMI}(X,Y)=1$. | 🟡 $H(Y\mid X=x)$ může být pro konkrétní $x$ větší než $H(Y)$, v průměru ale $H(Y\mid X)\le H(Y)$. |
| **$D_{\mathrm{KL}}(P \parallel Q)$** | $\ge 0$ ($=0 \iff P=Q$). **NENÍ metrika** (asymetrická, bez trojúhelníkové nerovnosti). | 🔴 Pokud někde $P(x) > 0$ a $Q(x) = 0 \implies D_{\mathrm{KL}} = +\infty$. |
| **MI vs. Pearson $r$** | $r = 0$ hlásí jen nepřítomnost **lineární** vazby; $I(X;Y)$ chytí i **nelineární** ($Y=X^2$ na $\{-1,0,1\}$: $r=0$, $I>0$). | 🟡 MI je vždy $\ge 0$, nerozlišuje znaménko vazby a horní mez je $\min(H(X), H(Y))$. |
| **Prefixový / Huffmanův kód** | Žádné kódové slovo není prefixem jiného (kódy jen v **listech** stromu). $H(X) \le L < H(X)+1$. | 🔴 Kód ve vnitřním uzlu stromu porušuje prefixovou vlastnost. |

> [!TIP]
> **Kontrola řetízkového pravidla:** Vždy ověř $H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$ a $I(X; Y) = H(X) + H(Y) - H(X, Y)$. Když sečteš sloupcové/řádkové entropie špatně, tohle tě okamžitě chytí.

<br>

---

## 🎯 10. Shlukování, dendrogramy, DBSCAN a validace · `Kap. 9`

### 🌲 Jak poznat z dendrogramu metriku a linkage (Cv. 9 Př. 2)
1. **Metrika ($L_1$ vs. $L_\infty$):** Spočti vzdálenosti nejbližších dvojic v $L_1$ i $L_\infty$ (platí $L_\infty \le L_2 \le L_1$) a srovnej je se **spodními výškami sloučení** na ose $y$.
2. **Linkage (Single vs. Complete):** Koukej na **finální sloučení** hlavních shluků (horní příčka):
   - 🟢 **Single (SL):** $\min$ vzdálenost přes mezeru → **nízká** horní příčka, sklony k **řetízkování** (nekonvexní tvary).
   - 🟢 **Complete (CL):** $\max$ vzdálenost přes oba shluky → **vysoká** horní příčka, preferuje **kompaktní** shluky.
3. **Ultrametrika z dendrogramu:** Výšky sloučení neklesající a $>0$ → 🟢 indukuje ultrametriku (SL, CL, AL, Ward, ME zaručují; 🔴 **Centroid** může mít inverzi → **NE**!).

### 🔵 DBSCAN klasifikace bodu ($N_\varepsilon(x) = \{y : d(x,y) \le \varepsilon\}$)
| 📌 Typ bodu | 🟢 Jak poznat | 🔴 Past / Red flag |
| :--- | :--- | :--- |
| **Jádrový (Core)** | $\|N_\varepsilon(x)\| \ge \mathrm{MinPts}$ | 🔴 Do $N_\varepsilon(x)$ se počítá **i samotný bod $x$**! |
| **Hraniční (Border)** | $\|N_\varepsilon(x)\| < \mathrm{MinPts}$, ale v $N_\varepsilon(x)$ leží aspoň 1 jádrový bod. | 🟡 Přiřazení hraničního bodu může záviset na pořadí zpracování. |
| **Šum (Noise)** | Ani jedno (není jádrový ani v okolí jádrového). | 🟡 Nepatří do žádného shluku. |

### 📈 Validační indexy (směr „lepší“)
| 📌 Kategorie | Index | Rozsah | 🟢 Co je lepší? | 🔴 Past / Red flag |
| :--- | :--- | :---: | :---: | :--- |
| **Interní** | **Silhouette ($SI$)** | $[-1, 1]$ | **Vyšší** ($\to 1$) | 🔴 $SI < 0$: bod blíž cizímu shluku; špatně hodnotí nekonvexní tvary. |
| **Interní** | **Dunn ($DI$)** | $[0, \infty)$ | **Vyšší** | 🟡 Citlivý na jediný outlier ($\min$ vzdálenost / $\max$ průměr). |
| **Interní** | **Calinski–Harabasz ($CH$)** | $[0, \infty)$ | **Vyšší** | 🟡 Preferuje kulové (konvexní) shluky. |
| **Interní** | **Davies–Bouldin ($DB$)** | $[0, \infty)$ | 🔴 **NIŽŠÍ** ($\to 0$)! | ⚡ Jediný z velkých interních indexů, kde je **menší = lepší**. |
| **Externí** | **RI, Prec, Rec, $F_1$, FM, Jaccard, ACC, NMI** | $[0, 1]$ | **Vyšší** ($\to 1$) | 🔴 **Purity** $\in (0, 1]$ roste s počtem shluků (pro $K=n$ dá $1{,}0$). |
| **Externí** | **ARI** | $\le 1$ | **Vyšší** ($\to 1$) | 🟡 $0$ = náhodné rozdělení; může být i **záporný**! |

> [!WARNING]
> **Dvě pasti z testu Kap. 9:** (1) U DBSCAN nezapomeň započítat **bod sám do sebe** při kontrole $\mathrm{MinPts}$. (2) U Davies–Bouldin ($DB$) je lepší **nižší** hodnota, ne vyšší!
