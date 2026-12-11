# 2 Formální konceptuální analýza, uzávěry a asociační pravidla

> Zdroj: FCA_AR_2.pdf

Formální konceptuální analýza (FCA) je matematická metoda analýzy dat, která slouží k odhalování skrytých struktur, vazeb a přirozených shluků (konceptů) v tabulkových binárních datech. Na základě datového rozhraní propojujícího objekty a jejich atributy umožňuje FCA vytvářet přehledné hierarchické struktury – tzv. konceptuální svazy – a generovat asociační pravidla.

Tato metoda nachází uplatnění v oblastech jako dobývání znalostí z dat (data mining), sémantický web, klasifikace dokumentů či strojové učení. V softwarovém inženýrství se FCA využívá především při rearchitektuře a refaktorování kódu, analýze závislostí, rekonstrukci softwarové architektury, identifikaci návrhových vzorů a detekci duplicitního kódu (code clones).

## 2.1 Teoretické definice FCA

### Definice 2.1 (Formální kontext)

**Formální kontext** je trojice $K = (G, M, I)$, kde $G$ je neprázdná množina objektů, $M$ je neprázdná množina atributů a $I \subseteq G \times M$ je binární relace incidence. Zápis $(g, m) \in I$ značí, že objekt $g$ má atribut $m$.

### Definice 2.2 (Izotonní a antitonní zobrazení)

Nechť $(P, \le_P)$ a $(Q, \le_Q)$ jsou částečně uspořádané množiny. Zobrazení $f : P \to Q$ se nazývá:

- **izotonní** (zachovávající uspořádání, též monotonně rostoucí), pokud pro každou dvojici $x, y \in P$ platí:

$$x \le_P y \implies f(x) \le_Q f(y).$$

- **antitonní** (obracející uspořádání, též monotonně klesající), pokud pro každou dvojici $x, y \in P$ platí:

$$x \le_P y \implies f(y) \le_Q f(x).$$

### Definice 2.3 (Galoisova konexe)

Nechť $(P, \le_P)$ a $(Q, \le_Q)$ jsou částečně uspořádané množiny. **Antitonní Galoisova konexe** mezi $P$ a $Q$ je dvojice zobrazení $f : P \to Q$ a $g : Q \to P$ splňující podmínku:

$$y \le_Q f(x) \iff x \le_P g(y)$$

pro všechna $x \in P$ a $y \in Q$. Obě zobrazení jsou antitonní (obracejí uspořádání), tedy $x_1 \le_P x_2 \implies f(x_2) \le_Q f(x_1)$ a $y_1 \le_Q y_2 \implies g(y_2) \le_P g(y_1)$.

### Definice 2.4 (Derivační operátory)

Nechť $K = (G, M, I)$ je formální kontext. Pro podmnožiny objektů $A \subseteq G$ a podmnožiny atributů $B \subseteq M$ definujeme derivační operátory (často nazývané jako *šipková zobrazení*) $(\cdot)^\uparrow : 2^G \to 2^M$ a $(\cdot)^\downarrow : 2^M \to 2^G$ předpisy:

$$A^\uparrow = \{m \in M \mid \forall g \in A : (g, m) \in I\}$$
$$B^\downarrow = \{g \in G \mid \forall m \in B : (g, m) \in I\}$$

Tato dvojice zobrazení tvoří antitonní Galoisovu konexi mezi potenčními svazy $(2^G, \subseteq)$ a $(2^M, \subseteq)$, pro niž platí základní ekvivalence:

$$A \subseteq B^\downarrow \iff A \times B \subseteq I \iff B \subseteq A^\uparrow.$$

Operátory splňují vlastnost antitonie: $A_1 \subseteq A_2 \implies A_2^\uparrow \subseteq A_1^\uparrow$ a $B_1 \subseteq B_2 \implies B_2^\downarrow \subseteq B_1^\downarrow$.

### Definice 2.5 (Uzávěrový operátor)

Zobrazení $cl : 2^X \to 2^X$ je **uzávěrový operátor** na množině $X$, pokud pro všechna $Y, Z \subseteq X$ splňuje:

1. **Extenzivitu:** $Y \subseteq cl(Y)$
2. **Monotonii (izotonii):** $Y \subseteq Z \implies cl(Y) \subseteq cl(Z)$
3. **Idempotentnost:** $cl(cl(Y)) = cl(Y)$

Složením $A^{\uparrow\downarrow}$ resp. $B^{\downarrow\uparrow}$ získáváme uzávěrové operátory na $G$ resp. $M$. Množina $Y$ je **uzavřená**, pokud $cl(Y) = Y$.

### Definice 2.6 (Uzávěrový systém a Dualita)

Systém podmnožin $\mathcal{C} \subseteq 2^X$ se nazývá **uzávěrový systém** na $X$, pokud:

1. $X \in \mathcal{C}$
2. Pro libovolný podsystém $\mathcal{S} \subseteq \mathcal{C}$ platí $\bigcap \mathcal{S} \in \mathcal{C}$ (uzavřenost na libovolný průnik).

**Dualita:** Pro každý uzávěrový operátor $cl$ tvoří množina jeho pevných bodů (tedy uzavřených množin) $\mathcal{C}_{cl} = \{Y \subseteq X \mid cl(Y) = Y\}$ uzávěrový systém. Naopak, každý uzávěrový systém $\mathcal{C}$ jednoznačně definuje uzávěrový operátor předpisem $cl_{\mathcal{C}}(Y) = \bigcap \{Z \in \mathcal{C} \mid Y \subseteq Z\}$.

### Definice 2.7 (Formální koncept a Konceptuální svaz)

**Formální koncept** kontextu $K = (G, M, I)$ je dvojice $(A, B)$, kde $A \subseteq G$, $B \subseteq M$, $A^\uparrow = B$ a $B^\downarrow = A$. $A$ se nazývá **extent**, $B$ **intent**. Množina všech konceptů $\mathcal{B}(K)$ tvoří spolu s uspořádáním $(A_1, B_1) \le (A_2, B_2) \iff A_1 \subseteq A_2$ ($\iff B_2 \subseteq B_1$) úplný svaz $L = (\mathcal{B}(K), \le)$.

### Věta 2.1 (Základní věta konceptuálních svazů)

Nechť $K = (G, M, I)$ je formální kontext. Množina všech jeho formálních konceptů $\mathcal{B}(K)$ spolu s uspořádáním $\le$ tvoří úplný svaz, nazývaný **konceptuální svaz** kontextu $K$, ve kterém jsou infima a suprema libovolného systému konceptů $\{(A_j, B_j) \mid j \in J\} \subseteq \mathcal{B}(K)$ definována jako:

$$\bigwedge_{j \in J} (A_j, B_j) = \left( \bigcap_{j \in J} A_j, \left( \bigcup_{j \in J} B_j \right)^{\downarrow\uparrow} \right)$$

$$\bigvee_{j \in J} (A_j, B_j) = \left( \left( \bigcup_{j \in J} A_j \right)^{\uparrow\downarrow}, \bigcap_{j \in J} B_j \right)$$

## 2.2 Algoritmy pro konstrukci konceptuálních svazů

Proces výpočtu konceptuálního svazu pro daný formální kontext $K = (G, M, I)$ zahrnuje dva hlavní úkoly:

1. **Generování všech formálních konceptů** (množiny $\mathcal{B}(K)$).
2. **Konstrukce uspořádání $\le$** (nalezení hran Hasseova diagramu / pokrytí svazu).

Vzhledem k tomu, že počet konceptů může být v nejhorším případě až $2^{\min(|G|, |M|)}$, hraje efektivita algoritmů klíčovou roli. Následující přehled shrnuje nejvýznamnější přístupy:

- **Algoritmus jedinečných průniků (All-Intersections):**
  - *Princip:* Slouží primárně jako didaktický a demonstrativní algoritmus vycházející ze Základní věty o konceptuálních svazech. Množina všech konceptuálních extenzí tvoří uzávěrový systém uzavřený na množinové průniky. Algoritmus začíná se základními extenzemi jednotlivých atributů ($\{m\}^\downarrow$ pro $m \in M$) a rekurzivně tvoří všechny jejich vzájemné průniky, dokud nevznikají žádné nové množiny. Ke každé unikátní extenzi $A$ se následně dopočítá její intent jako $A^\uparrow$.
  - *Uspořádání:* Nechává uspořádání nevytvořené, musí se dopočítat dodatečně testováním množinové inkluze $A_1 \subseteq A_2$.
  - *Nevýhoda a paměťový problém:* Generuje obrovské množství duplicitních průniků. Pro každý nový průnik musí prohledat dosavadní paměť nalezených konceptů, což vede k extrémní režii.
  - *Časová složitost:* $O(|M| \cdot |G| \cdot |\mathcal{B}(K)|^2)$ v nejhorším případě (kvůli kvadratickému testování duplicit vůči již nalezeným konceptům).
  - *Paměťová složitost:* $O(|G| \cdot |\mathcal{B}(K)|)$ – musí držet v paměti všechny dosud vygenerované koncepty.

- **Next-Closure (Ganterův algoritmus):**
  - *Princip:* Jedná se o kanonický algoritmus využívající lektické prohledávání. Generuje konceptové intenty postupně v lektickém uspořádání uzavřených množin pomocí uzávěrového operátoru $(\cdot)^{\uparrow\downarrow}$. Pro daný intent $B \subseteq M$ a atribut $i \in M$ hledá nejbližší lekticky větší uzavřenou množinu $A = ((B \cap \{1, \dots, i - 1\}) \cup \{i\})^{\uparrow\downarrow}$, přičemž ověřuje kanonicitu ($A$ nesmí obsahovat atributy $j < i$, které nebyly v $B$). Zaručuje, že každý koncept je vygenerován právě jednou, aniž by bylo nutné uchovávat nalezené koncepty v paměti.
  - *Uspořádání:* Algoritmus primárně generuje pouze seznam konceptů. Uspořádání svazu se musí dopočítat dodatečně.
  - *Časová složitost:* $O(|M| \cdot |G| \cdot |\mathcal{B}(K)|)$, paměťová složitost je díky absenci potřeby ukládat seznam konceptů pouhé $O(|G| + |M|)$.

- **Close-by-One (CbO) / In-Close:**
  - *Princip:* Prohledává stavový prostor do hloubky (DFS). Postupně přidává atributy k aktuálnímu intentu a aplikuje uzávěrový operátor. Pro zabránění duplicitám využívá kanonický test (zda nově přidané atributy nepřepsaly již dříve zpracované atributy s nižším indexem). Moderní varianty (jako algoritmus In-Close) využívají silné prořezávání (pruning) nepodstatných větví a inkrementální výpočty průniků.
  - *Uspořádání:* V průběhu generování lze přirozeně (ze stromu volání rekurze) získat část relace uspořádání konceptů.
  - *Časová složitost:* $O(|M| \cdot |G| \cdot |\mathcal{B}(K)|)$, v praxi (zejména verze In-Close) patří k nejrychlejším algoritmům vůbec.

- **Bordatův algoritmus:**
  - *Princip:* Využívá přístup založený na přímých sousedech (bottom-up / top-down). Vyjde z nejnižšího konceptu $(\emptyset^{\downarrow\uparrow}, \emptyset^\downarrow)$ a pro každý koncept generuje jeho přímé nadřazené koncepty (upper covers) pomocí hledání maximálních podmnožin objektů.
  - **Uspořádání:** Tento algoritmus konstruuje současně s koncepty přímo i kompletní hranovou strukturu svazu, tedy Hasseův diagram.
  - *Časová složitost:* $O(|G| \cdot |M|^2 \cdot |\mathcal{B}(K)|)$.

## 2.3 Asociační pravidla a jejich vazba na FCA

### Definice 2.8 (Asociační pravidlo a jeho základní míry)

Nechť $K = (G, M, I)$ je formální kontext. Podmnožina $X \subseteq M$ se nazývá **množina položek** (itemset). **Asociační pravidlo** je implikace tvaru $X \implies Y$, kde $X, Y \subseteq M$ a $X \cap Y = \emptyset$. Pro asociační pravidlo definujeme následující míry:

- **Podpora (Support):** Vyjadřuje relativní frekvenci výskytu množiny $X \cup Y$ ve formálním kontextu:

$$\operatorname{supp}(X \implies Y) = \operatorname{supp}(X \cup Y) = \frac{|(X \cup Y)^\downarrow|}{|G|}$$

- **Spolehlivost (Confidence):** Vyjadřuje podmíněnou pravděpodobnost výskytu $Y$ za předpokladu výskytu $X$:

$$\operatorname{conf}(X \implies Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X)} = \frac{|(X \cup Y)^\downarrow|}{|X^\downarrow|}$$

- **Zdvih (Lift):** Měří míru závislosti mezi $X$ a $Y$. Zjišťuje, kolikrát je výskyt $X$ a $Y$ častější než při jejich statistické nezávislosti:

$$\operatorname{lift}(X \implies Y) = \frac{\operatorname{supp}(X \cup Y)}{\operatorname{supp}(X) \cdot \operatorname{supp}(Y)} = \frac{\operatorname{conf}(X \implies Y)}{\operatorname{supp}(Y)}$$

Hodnota $\operatorname{lift} > 1$ značí pozitivní korelaci, $\operatorname{lift} = 1$ nezávislost a $\operatorname{lift} < 1$ negativní korelaci.

### Algoritmy pro detekci frekventovaných množin položek

K nalezení všech množin položek $X \subseteq M$, jejichž podpora dosahuje alespoň požadované minimální hranice ($\operatorname{supp}(X) \ge \mu$), se nejčastěji používají tři základní algoritmické přístupy:

- **Apriori (Prohledávání do šířky – BFS):** Stavový prostor prohledává po úrovních (nejprve hledá jednopoložkové množiny, z nich vytváří dvoupoložkové kandidáty atd.). K zásadnímu zrychlení využívá vlastnost apriori (monotonii podpory): pokud jakákoliv množina nedosahuje minimální podpory, nemůže ji dosáhnout ani žádná její nadmnožina. Díky tomu dokáže předem odseknout rozsáhlé větve neperspektivních kandidátů.
  - *Časová složitost:* $O(2^{|M|} \cdot |G|)$ v nejhorším případě, kde $|M|$ je počet atributů a $|G|$ je počet objektů. V praxi je limitována počtem generovaných kandidátů a vyžaduje $k$ průchodů celým kontextem (kde $k$ je délka nejdelší frekventované množiny).
  - *Paměťová složitost:* $O(C_k)$, kde $C_k$ představuje maximální počet generovaných kandidátů v dané úrovni $k$.

- **FP-Growth (Metoda rozděl a panuj):** Na rozdíl od Apriori negeneruje žádné kandidátské množiny, což výrazně šetří paměť i čas. Celý kontext nejprve zkomprimuje do kompaktní stromové struktury (*FP-Tree*), která uchovává sdílené prefixy objektů. Hledání frekventovaných množin pak probíhá rekurzivním rozkladem problému na menší podúlohy nad tzv. podmíněnými stromy. Vyžaduje pouze $2$ průchody kontextem.
  - *Časová složitost:* Pro tvoření FP-Stromu $O(|G| \cdot |M|)$, celková časová složitost závisí na výšce a hustotě stromu, typicky $O(2^{|M_{\text{freq}}|})$ v nejhorším případě, v praxi je však výrazně rychlejší než Apriori.
  - *Paměťová složitost:* $O(|\text{FP-Tree}|)$, která je v nejhorším případě úměrná velikosti kontextu $O(|G| \cdot |M|)$, ale při vysoké překrývatelnosti atributů klesá na $O(|M|)$.

- **Eclat (Vertikální prohledávání do hloubky – DFS):** Pracuje s vertikálním formátem dat: místo seznamu objektů a v nich obsažených atributů si pro každý atribut pamatuje seznam všech objektů, ve kterých se vyskytuje (tj. extenze $B^\downarrow$). Podpora spojení dvou množin atributů se pak počítá velmi rychle jako pouhý množinový průnik těchto seznamů objektů.
  - *Časová složitost:* $O(2^{|M|} \cdot |G|)$ v nejhorším případě. Doba výpočtu je dána počtem prováděných množinových průniků a jejich délkou (průnik dvou seznamů zabere $O(|G|)$).
  - *Paměťová složitost:* $O(|M| \cdot |G|)$ pro uložení vertikálního formátu kontextu plus paměť pro rekurzivní zásobník DFS v závislosti na hloubce stromu.

### Definice 2.9 (Rymon tree / Prefixový strom kandidátů)

Nechť $<_M$ je pevné lineární uspořádání atributů $M$. **Rymon tree** (též lexikografický strom) je kořenový strom $\mathcal{T}$, který splňuje:

1. Kořen stromu reprezentuje prázdnou množinu $\emptyset$.
2. Uzel $N$ na úrovni $k$ reprezentuje množinu $B_N = \{m_1, m_2, \dots, m_k\}$, kde $m_1 <_M m_2 <_M \dots <_M m_k$.
3. Potomek uzlu $N$ spojený hranou $m$ reprezentuje množinu $B_N \cup \{m\}$, přičemž $m >_M m_k$.

**Kde a proč se Rymon tree používá:** Používá se v prohledávacích algoritmech typu Apriori, Eclat či algoritmech pro generování podsvazů v FCA.

- **Unikátnost vygenerování:** Každá množina položek má díky lexikografickému uspořádání právě jednu jednoznačnou cestu od kořene, což zabraňuje duplicitnímu zpracování téže množiny.
- **Efektivní prořezávání (Pruning):** Pokud uzel $N$ nesplňuje prahovou hodnotu podpory, celá jeho podstromová větev může být okamžitě odříznuta.
- **Sdílení paměti:** Prefixy množin položek jsou sdíleny, což výrazně šetří RAM.

### Vazba mezi FCA a asociačními pravidly

Hledání všech platných asociačních pravidel s minimální podporou a spolehlivostí vede k výpočetní explozi ($2^{|M|}$ možných množin položek). FCA poskytuje teoretický rámec pro jejich redukci bez ztráty informace:

1. **Uzavřené frekventované množiny (Closed Frequent Itemsets):** Množina položek $X \subseteq M$ je uzavřená, pokud se rovná svému uzávěru ($X = X^{\downarrow\uparrow}$). FCA dokazuje, že stačí generovat podporu pouze pro intenty formálních konceptů, neboť pro libovolné $X$ platí $\operatorname{supp}(X) = \operatorname{supp}(X^{\downarrow\uparrow})$. Tím se zásadně redukuje počet vyhodnocovaných množin i paměťová složitost.
2. **Báze asociačních pravidel (Redukce redundantních pravidel):** Místo generování všech možných kombinací umožňuje konceptuální svaz vytvořit minimální neredundantní báze:
   - **Guigues-Duquenneova báze (Stem Base):** Tvoří minimální (kanonickou) bázi implikací se 100% spolehlivostí ($\operatorname{conf} = 1$). Je tvořena pravidly ve tvaru:

   $$P \implies P^{\downarrow\uparrow} \setminus P$$

   kde $P$ je tzv. **pseudo-intent**. Množina $P \subseteq M$ je pseudo-intentem, pokud není uzavřená ($P \ne P^{\downarrow\uparrow}$) a zároveň obsahuje uzávěry všech svých podmnožinových pseudo-intentů ($Q^{\downarrow\uparrow} \subseteq P$ pro všechna $Q \subset P$). Slovně jde o minimální množiny, které nesou novou, z menších pravidel neodvoditelnou informaci o uzávěru. Všechny ostatní platné implikace lze z této báze odvodit.
   - **Luxenburgerova báze:** Tvoří bázi pro asociační pravidla s neúplnou spolehlivostí ($\operatorname{conf} < 1$, resp. $\operatorname{conf} \ge \text{min\_conf}$). Tato pravidla se konstruují přímo z hran konceptuálního svazu mezi podřazenými a nadřazenými koncepty.

## 2.4 Demonstrační příklady pro FCA a asociační pravidla

### Příklad 2.1

Uvažujme formální kontext $K = (G, M, I)$ s objekty $G = \{g_1, g_2, g_3, g_4, g_5\}$ a atributy $M = \{\text{káva}, \text{mléko}, \text{cukr}, \text{pečivo}\}$.

**Tabulka 2: Formální kontext reprezentovaný tabulkou**

| $I$ | káva | mléko | cukr | pečivo |
| :---: | :---: | :---: | :---: | :---: |
| $g_1$ | $\times$ | $\times$ | | |
| $g_2$ | $\times$ | | $\times$ | |
| $g_3$ | $\times$ | $\times$ | $\times$ | |
| $g_4$ | | $\times$ | | $\times$ |
| $g_5$ | $\times$ | $\times$ | | $\times$ |

1. **Uzávěr na množině atributů $B = \{\text{pečivo}\}$:**
   - Derivace: $B^\downarrow = \{\text{pečivo}\}^\downarrow = \{g_4, g_5\}$.
   - Uzávěr: $cl(B) = B^{\downarrow\uparrow} = \{g_4, g_5\}^\uparrow = \{\text{mléko}, \text{pečivo}\}$.
   - Jelikož $B^{\downarrow\uparrow} \ne B$, množina $\{\text{pečivo}\}$ není uzavřená.

2. **Uzávěr na množině objektů $A = \{g_2, g_3\}$:**
   - Derivace: $A^\uparrow = \{g_2, g_3\}^\uparrow = \{\text{káva}, \text{cukr}\}$.
   - Uzávěr: $cl(A) = A^{\uparrow\downarrow} = \{\text{káva}, \text{cukr}\}^\downarrow = \{g_2, g_3\}$.
   - Jelikož $A^{\uparrow\downarrow} = A$, množina $\{g_2, g_3\}$ je uzavřená.

### Příklad 2.2 (Generování všech formálních konceptů)

Pro výše uvedený kontext $K = (G, M, I)$ existuje právě $9$ formálních konceptů $(A_i, B_i)$, kde $A_i = B_i^\downarrow$ a $B_i = A_i^\uparrow$ (viz Tabulka 3, kde jsou postupně generovány všechny koncepty pomocí algoritmu jedinečných průniků – počínaje koncepty s co největšími extenty). Tyto největší extenty jsou derivace co nejmenších neprázdných podmnožin množiny atributů – derivace jednoprvkových podmnožin. Výsledný uspořádaný svaz, který musí obsahovat i svazovou jednotku – tedy koncept, kde extent odpovídá celé množině objektů – je pak znázorněn na Obrázku 1. Zdůraznění směru uspořádání poukazuje na antitonii šipkových zobrazení (koncepty jsou uspořádány v souladu s extenty a opačně vůči intentům).

**Tabulka 3: Tabulka reprezentující postup algoritmu jedinečných průniků pro vytvoření všech konceptů z formálního kontextu.**

| $ext_i$ | $int_i$ |
| :--- | :--- |
| $ext_1 = k^\downarrow = \{g_1, g_2, g_3, g_5\}$ | $int_1 = \{g_1, g_2, g_3, g_5\}^\uparrow = \{k\}$ |
| $ext_2 = m^\downarrow = \{g_1, g_3, g_4, g_5\}$ | $int_2 = \{m\}$ |
| $ext_3 = c^\downarrow = \{g_2, g_3\}$ | $int_3 = \{k, c\}$ |
| $ext_4 = p^\downarrow = \{g_4, g_5\}$ | $int_4 = \{m, p\}$ |
| $ext_5 = ext_1 \cap ext_2 = \{g_1, g_3, g_5\}$ | $int_5 = \{k, m\}$ |
| $ext_6 = ext_1 \cap ext_4 = \{g_5\}$ | $int_6 = \{k, m, p\}$ |
| $ext_7 = ext_2 \cap ext_3 = \{g_3\}$ | $int_7 = \{k, m, c\}$ |
| $ext_8 = ext_3 \cap ext_4 = \emptyset$ | $int_8 = \{k, m, c, p\}$ |
| $ext_9 = \{g_1, g_2, g_3, g_4, g_5\}$ | $int_9 = \emptyset$ |

[Obr. 1: Hasseův diagram reprezentující výsledný konceptuální svaz pro nalezenou sadu 9 konceptů. Vrchol svazu tvoří jednotkový koncept $(\{g_1, g_2, g_3, g_4, g_5\}, \emptyset)$, pod ním leží $(\{g_1, g_2, g_3, g_5\}, \{k\})$ a $(\{g_1, g_3, g_4, g_5\}, \{m\})$. Níže jsou $(\{g_2, g_3\}, \{k, c\})$ (pokrytý konceptem s intentem $\{k\}$), $(\{g_1, g_3, g_5\}, \{k, m\})$ (pokrytý oběma koncepty s intenty $\{k\}$ a $\{m\}$) a $(\{g_4, g_5\}, \{m, p\})$ (pokrytý konceptem s intentem $\{m\}$). Pod nimi leží $(\{g_5\}, \{k, m, p\})$ (pokrytý koncepty s intenty $\{k, m\}$ a $\{m, p\}$) a $(\{g_3\}, \{k, m, c\})$ (pokrytý koncepty s intenty $\{k, c\}$ a $\{k, m\}$). Dno svazu tvoří nulový koncept $(\emptyset, \{k, m, c, p\})$ pokrytý oběma předchozími. Doprovodné svislé šipky ukazují směr uspořádání konceptů a extentů nahoru, zatímco směr uspořádání intentů míří dolů.]

### Příklad 2.3

Rymon tree (předponový strom) pro ukládání kandidátů v algoritmu Apriori pro práh $\mu = 0$ je na Obrázku 2. Zeleně zvýrazněné podmnožiny položek jsou intenty konceptů z dříve nalezeného konceptuálního svazu. Podtržené podmnožiny položek jsou kandidátské podmnožiny (algoritmus Apriori), pro výpočet jejichž podpory se prochází databáze. Barevně jsou uvedeny podpory podmnožin, kde ve vyšší úrovni jsou neuzavřené množiny a v nižší úrovni je pak jejich uzávěr se stejnou podporou.

[Obr. 2: Rymon Tree pro uložení kandidátních množin položek (Apriori) spolu s velikostí podpory dané podmnožiny. Kořen $\emptyset$ se větví na úroveň 1: $\underline{k}\ (\frac{4}{5})$ [intent], $\underline{m}\ (\frac{4}{5})$ [intent], $\underline{c}\ (\frac{2}{5})$ [červeně, neuzavřená], $\underline{p}\ (\frac{2}{5})$ [modře, neuzavřená]. Úroveň 2: pod $k$ jsou $\underline{k, m}\ (\frac{3}{5})$ [intent], $\underline{k, c}\ (\frac{2}{5})$ [intent, uzávěr $\{c\}$ – červeně], $\underline{k, p}\ (\frac{1}{5})$ [hnědě, neuzavřená]; pod $m$ jsou $\underline{m, c}\ (\frac{1}{5})$ [zlatavě, neuzavřená], $\underline{m, p}\ (\frac{2}{5})$ [intent, uzávěr $\{p\}$ – modře]; pod $c$ je $\underline{c, p}\ (0)$. Úroveň 3: pod $k, m$ jsou $\underline{k, m, c}\ (\frac{1}{5})$ [intent, uzávěr $\{m, c\}$ – zlatavě] a $\underline{k, m, p}\ (\frac{1}{5})$ [intent, uzávěr $\{k, p\}$ – hnědě]; pod $k, c$ je $k, c, p\ (0)$ [nepodtržené]; pod $m, c$ je $m, c, p\ (0)$ [nepodtržené]. Úroveň 4: pod $k, m, c$ je $k, m, c, p\ (0)$ [nepodtržené].]

### Příklad 2.4

Výpočet podpory, spolehlivosti a liftu je uveden v Tabulce 4 pro všechna pravidla s nenulovou podporou nad podmnožinou položek, která je uzavřená (tj. je to intent konceptu).

**Tabulka 4: Tabulka asociačních pravidel s nenulovou podporou.**

| Pravidlo $X \Rightarrow Y$ | $X \cup Y$ (Intent) | $\operatorname{supp}(X)$ | $\operatorname{supp}(Y)$ | $\operatorname{supp}(X \cup Y)$ | $\operatorname{conf}(X \Rightarrow Y)$ | $\operatorname{lift}(X \Rightarrow Y)$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| $\{k\} \Rightarrow \{m\}$ | $int_5 = \{k, m\}$ | $0{,}8$ | $0{,}8$ | $0{,}6$ | $0{,}75\ (75\%)$ | $0{,}9375$ |
| $\{m\} \Rightarrow \{k\}$ | $int_5 = \{k, m\}$ | $0{,}8$ | $0{,}8$ | $0{,}6$ | $0{,}75\ (75\%)$ | $0{,}9375$ |
| $\{k\} \Rightarrow \{c\}$ | $int_3 = \{k, c\}$ | $0{,}8$ | $0{,}4$ | $0{,}4$ | $0{,}50\ (50\%)$ | $1{,}2500$ |
| $\{c\} \Rightarrow \{k\}$ | $int_3 = \{k, c\}$ | $0{,}4$ | $0{,}8$ | $0{,}4$ | $1{,}00\ (100\%)$ | $1{,}2500$ |
| $\{m\} \Rightarrow \{p\}$ | $int_4 = \{m, p\}$ | $0{,}8$ | $0{,}4$ | $0{,}4$ | $0{,}50\ (50\%)$ | $1{,}2500$ |
| $\{p\} \Rightarrow \{m\}$ | $int_4 = \{m, p\}$ | $0{,}4$ | $0{,}8$ | $0{,}4$ | $1{,}00\ (100\%)$ | $1{,}2500$ |
| $\{k\} \Rightarrow \{m, p\}$ | $int_6 = \{k, m, p\}$ | $0{,}8$ | $0{,}4$ | $0{,}2$ | $0{,}25\ (25\%)$ | $0{,}6250$ |
| $\{m\} \Rightarrow \{k, p\}$ | $int_6 = \{k, m, p\}$ | $0{,}8$ | $0{,}2$ | $0{,}2$ | $0{,}25\ (25\%)$ | $1{,}2500$ |
| $\{p\} \Rightarrow \{k, m\}$ | $int_6 = \{k, m, p\}$ | $0{,}4$ | $0{,}6$ | $0{,}2$ | $0{,}50\ (50\%)$ | $0{,}8333$ |
| $\{k, m\} \Rightarrow \{p\}$ | $int_6 = \{k, m, p\}$ | $0{,}6$ | $0{,}4$ | $0{,}2$ | $0{,}3333\ (33{,}33\%)$ | $0{,}8333$ |
| $\{k, p\} \Rightarrow \{m\}$ | $int_6 = \{k, m, p\}$ | $0{,}2$ | $0{,}8$ | $0{,}2$ | $1{,}00\ (100\%)$ | $1{,}2500$ |
| $\{m, p\} \Rightarrow \{k\}$ | $int_6 = \{k, m, p\}$ | $0{,}4$ | $0{,}8$ | $0{,}2$ | $0{,}50\ (50\%)$ | $0{,}6250$ |
| $\{k\} \Rightarrow \{m, c\}$ | $int_7 = \{k, m, c\}$ | $0{,}8$ | $0{,}2$ | $0{,}2$ | $0{,}25\ (25\%)$ | $1{,}2500$ |
| $\{m\} \Rightarrow \{k, c\}$ | $int_7 = \{k, m, c\}$ | $0{,}8$ | $0{,}4$ | $0{,}2$ | $0{,}25\ (25\%)$ | $0{,}6250$ |
| $\{c\} \Rightarrow \{k, m\}$ | $int_7 = \{k, m, c\}$ | $0{,}4$ | $0{,}6$ | $0{,}2$ | $0{,}50\ (50\%)$ | $0{,}8333$ |
| $\{k, m\} \Rightarrow \{c\}$ | $int_7 = \{k, m, c\}$ | $0{,}6$ | $0{,}4$ | $0{,}2$ | $0{,}3333\ (33{,}33\%)$ | $0{,}8333$ |
| $\{k, c\} \Rightarrow \{m\}$ | $int_7 = \{k, m, c\}$ | $0{,}4$ | $0{,}8$ | $0{,}2$ | $0{,}50\ (50\%)$ | $0{,}6250$ |
| $\{m, c\} \Rightarrow \{k\}$ | $int_7 = \{k, m, c\}$ | $0{,}2$ | $0{,}8$ | $0{,}2$ | $1{,}00\ (100\%)$ | $1{,}2500$ |
