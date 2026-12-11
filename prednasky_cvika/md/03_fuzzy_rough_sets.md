# 3 Fuzzy množiny a hrubé množiny (rough sets)

> Zdroj: FuzzyRS_3.pdf

Tradiční matematické a počítačové modely pracují s exaktní binární logikou, kde každý prvek do množiny buď striktně patří, nebo nepatří. Reálný svět je však plný neúplných, nepřesných a subjektivně zabarvených dat, se kterými si klasické přístupy nedokážou bezeztrátově poradit. Zatímco fuzzy množiny umožňují modelovat vágnost a neostré hranice lidského uvažování (např. pojmy jako „vysoký tlak“ nebo „teplá voda“) pomocí odstupňované příslušnosti na intervalu $[0, 1]$, hrubé množiny (rough sets) se vypořádávají s nedostatkem informací a nerozlišitelností objektů způsobenou omezenou rozlišovací schopností měření či chybějícími údaji v databázi. Společně tyto dva systémy tvoří algebraický rámec, který počítačům umožňuje efektivně rozhodovat, redukovat nadbytečná data a nacházet skryté znalosti v komplexních datových souborech i v podmínkách reálné neurčitosti.

## 3.1 Fuzzy množiny

Zatímco v klasické množině $A \subseteq U$ prvek do množiny buď patří, nebo nepatří (s charakteristickou funkcí $\chi_A : U \to \{0, 1\}$), **fuzzy množina** dovoluje spojitou míru příslušnosti prvku do množiny.

### Definice 3.1 (Fuzzy množina)

Fuzzy množina $A$ na univerzu $U$ je charakterizována funkcí příslušnosti $\mu_A : U \to [0, 1]$. Hodnota $\mu_A(x)$ vyjadřuje míru příslušnosti prvku $x \in U$ do fuzzy množiny $A$.

Formálně zapisujeme fuzzy množinu pro diskrétní univerzum $U = \{x_1, \dots, x_n\}$ jako množinu uspořádaných dvojic:

$$A = \{(x, \mu_A(x)) \mid x \in U\}.$$

### Definice 3.2 (Charakteristiky a $\alpha$-řez)

Nechť $A$ je fuzzy množina na univerzu $U$:

- **Nosič (Support):** Klasická množina $\operatorname{supp}(A) = \{x \in U \mid \mu_A(x) > 0\}$.
- **Výška (Height):** $h(A) = \sup_{x \in U} \mu_A(x)$. Pokud $h(A) = 1$, jde o **normální** fuzzy množinu.
- **$\alpha$-řez ($\alpha$-cut):** Pro $\alpha \in (0, 1]$ je $\alpha$-řez klasická (crisp) množina:

$$A_\alpha = \{x \in U \mid \mu_A(x) \ge \alpha\}$$

### Definice 3.3 (Princip extenze (Zadehův princip))

Umožňuje rozšířit běžnou funkci $f : U \to V$ na zobrazení nad fuzzy množinami. Pro fuzzy množinu $A$ na $U$ je obraz $f(A)$ fuzzy množina na $V$ s funkcí příslušnosti:

$$\mu_{f(A)}(y) = \begin{cases} \sup_{x \in f^{-1}(y)} \mu_A(x) & \text{pokud } f^{-1}(y) \ne \emptyset \\ 0 & \text{jinak} \end{cases}$$

### 3.1.1 Fuzzy operace

Základní logické operace se ve fuzzy logice zobecňují z dvouhodnotové Booleovy algebry na spojitý interval $[0, 1]$:

- **Fuzzy konjunkce:** Je operátor $C : [0, 1] \times [0, 1] \to [0, 1]$, který určuje míru pravdivosti současné platnosti dvou fuzzy výroků. Musí splňovat vlastnosti komutativity, asociativity, monotónnosti a mít neutrální prvek $1$.
- **Fuzzy disjunkce:** Je operátor $D : [0, 1] \times [0, 1] \to [0, 1]$, který určuje míru pravdivosti platnosti alespoň jednoho ze dvou fuzzy výroků. Musí splňovat stejné vlastnosti jako konjunkce, avšak s neutrálním prvkem $0$.
- **Fuzzy negace:** Zobrazuje stupeň pravdivosti na jeho doplňkový stupeň, standardně jako $N(a) = 1 - a$.

Podle konkrétního předpisu pro fuzzy konjunkci a disjunkci rozlišujeme různé logické systémy:

- **Standardní Zadehova / Gödelova logika (min / max):**

$$C(a, b) = \min(a, b), \quad D(a, b) = \max(a, b)$$

- **Algebraická (součinová) logika:**

$$C(a, b) = a \cdot b, \quad D(a, b) = a + b - a \cdot b$$

- **Łukasiewiczova logika:**

$$C(a, b) = \max(0, a + b - 1), \quad D(a, b) = \min(1, a + b)$$

#### Množinové operace na fuzzy množinách

Pomocí výše definovaných operátorů aplikovaných po prvcích na funkce příslušnosti definujeme základní operace s fuzzy množinami na univerzu $U$:

- **Průnik fuzzy množin ($A \cap B$):**

$$\mu_{A \cap B}(x) = C(\mu_A(x), \mu_B(x))$$

- **Sjednocení fuzzy množin ($A \cup B$):**

$$\mu_{A \cup B}(x) = D(\mu_A(x), \mu_B(x))$$

- **Doplněk (komplement) fuzzy množiny ($\bar{A}$):**

$$\mu_{\bar{A}}(x) = 1 - \mu_A(x)$$

### Příklad 3.1 (Fuzzy operace a princip extenze)

Uvažujme univerzum pacientů $U = \{p_1, p_2, p_3, p_4\}$ a fuzzy množiny reprezentující zdravotní ukazatele:

$$A = \{(p_1, 0.1), (p_2, 0.4), (p_3, 0.8), (p_4, 1.0)\} \quad (\text{vysoká teplota})$$
$$B = \{(p_1, 0.6), (p_2, 0.4), (p_3, 0.9), (p_4, 0.2)\} \quad (\text{vysoký tlak})$$

1. **$\alpha$-řez pro $\alpha = 0.5$:** Vybereme prvky s mírou příslušnosti $\mu_A(p_i) \ge 0.5$, tedy $A_{0.5} = \{p_3, p_4\}$.
2. **Průnik fuzzy množin podle Zadeha:** Určíme $A \cap B$ pomocí fuzzy konjunkce typu minimum:

$$A \cap B = \{(p_1, 0.1), (p_2, 0.4), (p_3, 0.8), (p_4, 0.2)\}$$

3. **Princip extenze:** Pro zobrazení pacienta do diagnostické třídy $f : U \to V$, kde $f(p_1) = v_1$, $f(p_2) = v_1$, $f(p_3) = v_2$, $f(p_4) = v_2$, určíme obraz fuzzy množiny $f(A)$ sloučením vzorů se stejným obrazem pomocí fuzzy disjunkce (operátoru maximum):

$$f(A) = \{(v_1, \max(0.1, 0.4)), (v_2, \max(0.8, 1.0))\} = \{(v_1, 0.4), (v_2, 1.0)\}$$

## 3.2 Rough Sets

Teorie drsných (hrubých) množin, kterou v roce 1982 formuloval polský matematik Zdzisław Pawlak, řeší nedostatek informací a nerozlišitelnost objektů způsobenou omezenou rozlišovací schopností dostupných atributů. Místo neexistujících přesných hranic popisuje zkoumaný koncept pomocí dolní a horní aproximace, čímž umožňuje objektivně klasifikovat data bez nutnosti zadávat vnější pravděpodobnosti či vnášet subjektivní odhady.

### Definice 3.4 (Informační systém)

Informační systém podle Pawlaka je uspořádaná čtveřice $I = (U, A, V, f)$, kde:

- $U$ je neprázdná konečná množina objektů (univerzum),
- $A$ je neprázdná konečná množina atributů,
- $V = \bigcup_{a \in A} V_a$ je množina všech hodnot atributů ($V_a$ je obor hodnot atributu $a$),
- $f : U \times A \to V$ je funkce splňující $f(x, a) \in V_a$ pro každý objekt $x \in U$ a atribut $a \in A$.

### Definice 3.5 (Aproximační prostor)

Nechť $I = (U, A, V, f)$ je informační systém a $B \subseteq A$. Relace nerozlišitelnosti $R_B$ je ekvivalence na $U$ definovaná jako:

$$(x, y) \in R_B \iff \forall a \in B : f(x, a) = f(y, a)$$

Uspořádaná dvojice $(U, R_B)$ se nazývá **aproximační prostor**.

### Definice 3.6 (Aproximace množiny)

Pro množinu $X \subseteq U$ a atributy $B$ definujeme:

- **Dolní aproximace:** $B_* X = \{x \in U \mid [x]_B \subseteq X\}$ (jistě patří do $X$).
- **Horní aproximace:** $B^* X = \{x \in U \mid [x]_B \cap X \ne \emptyset\}$ (možná patří do $X$).
- **Hraniční oblast:** $BN_B(X) = B^* X \setminus B_* X$.

### Definice 3.7 (Přesnost a hrubost množiny)

Nechť $(U, R_B)$ je aproximační prostor a $X \subseteq U$, kde $X \ne \emptyset$.

- **Přesnost aproximace (Accuracy of approximation):**

$$\alpha_B(X) = \frac{|B_* X|}{|B^* X|}$$

Hodnota $\alpha_B(X) \in [0, 1]$ vyjadřuje poměr objektů, které jistě patří do $X$, vůči objektům, které do $X$ patří pouze s možností.

- **Hrubost množiny (Roughness of set):**

$$\rho_B(X) = 1 - \alpha_B(X) = 1 - \frac{|B_* X|}{|B^* X|}$$

Pokud $\alpha_B(X) = 1$ (resp. $\rho_B(X) = 0$), je množina $X$ vzhledem k atributům $B$ **přesná** (hraniční oblast je prázdná: $BN_B(X) = \emptyset$). Pokud $\alpha_B(X) < 1$ (resp. $\rho_B(X) > 0$), je množina $X$ **hrubá** (drsná).

### Poznámka 3.1

Míra hrubosti $\rho_B(X)$ (resp. přesnosti $\alpha_B(X)$) slouží jako kvantitativní ukazatel míry neurčitosti a neúplnosti znalostí:

1. **Hodnocení rozlišovací schopnosti atributů:** Udává, jak dobře vybraná množina atributů $B$ dokáže popsat cílový koncept $X$. Čím nižší hrubost $\rho_B(X)$ je, tím lépe atributy daný koncept popisují.
2. **Výběr atributů a redukce dimenzionality:** Srovnáním přesnosti $\alpha_B(X)$ pro různé podmnožiny $B \subseteq A$ lze identifikovat nadbytečné atributy a hledat minimální podmnožiny atributů (redukty), které zachovávají stejnou míru hrubosti jako celá množina $A$.
3. **Měření kvality klasifikace:** V rozhodovacích tabulkách udává limitní úspěšnost, se kterou lze rozhodnutí $D$ jednoznačně rekonstruovat z popisných atributů $B$.

### Příklad 3.2 (Aproximace v rozhodovací tabulce)

Mějme tabulku objektů $U = \{x_1, x_2, x_3, x_4, x_5, x_6\}$ s atributy $T$ (Teplota), $K$ (Kašel) a rozhodnutím $D$ (Chřipka):

| Pacient | Teplota ($T$) | Kašel ($K$) | Chřipka ($D$) |
| :---: | :---: | :---: | :---: |
| $x_1$ | Vysoká | Ano | Ano |
| $x_2$ | Vysoká | Ano | Ne |
| $x_3$ | Normální | Ne | Ne |
| $x_4$ | Vysoká | Ne | Ano |
| $x_5$ | Normální | Ano | Ne |
| $x_6$ | Vysoká | Ne | Ano |

Chceme aproximovat množinu $X = \{x \in U \mid D(x) = \text{Ano}\} = \{x_1, x_4, x_6\}$ pomocí atributů $B = \{T, K\}$.

**Řešení:** Rozklad $U/R_B$: $[x_1]_B = \{x_1, x_2\}$, $[x_3]_B = \{x_3\}$, $[x_4]_B = \{x_4, x_6\}$, $[x_5]_B = \{x_5\}$.

- **Dolní aproximace:** $B_* X = \{x_4, x_6\}$ ($|B_* X| = 2$)
- **Horní aproximace:** $B^* X = \{x_1, x_2, x_4, x_6\}$ ($|B^* X| = 4$)
- **Hranice:** $BN_B(X) = \{x_1, x_2\}$
- **Přesnost aproximace:**

$$\alpha_B(X) = \frac{|B_* X|}{|B^* X|} = \frac{2}{4} = 0.5$$

- **Hrubost množiny:**

$$\rho_B(X) = 1 - \alpha_B(X) = 1 - 0.5 = 0.5$$

**Závěr:** Množina $X$ je vzhledem k atributům $T$ a $K$ hrubá s mírou hrubosti $0.5$. Důvodem je rozporuplná informace u pacientů $x_1$ a $x_2$, kteří mají identické symptomy (vysoká teplota, kašel), ale odlišné rozhodnutí.

## 3.3 Redukce atributů v rozhodovacích systémech

### Definice 3.8 (Rozhodovací systém)

Nechť $I = (U, A, V, f)$ je informační systém. Pokud množinu atributů $A$ rozložíme na dvě disjunktní podmnožiny $A = C \cup D$ (kde $C \cap D = \emptyset$), nazýváme tento systém **rozhodovacím systémem** (rozhodovací tabulkou) a zapisujeme jej jako:

$$I = (U, C \cup D, V, f)$$

Kde:

- $C$ je neprázdná konečná množina **podmínkových atributů** (condition attributes),
- $D$ je neprázdná konečná množina **rozhodovacích atributů** (decision attributes) reprezentujících cílovou klasifikaci.

Rozklad univerza podle hodnot rozhodovacích atributů z $D$ značíme $U/D = \{X_1, X_2, \dots, X_k\}$, kde každá množina $X_i \subseteq U$ představuje jednu rozhodovací třídu.

### Definice 3.9 (Pozitivní oblast a míra závislosti)

Nechť $I = (U, C \cup \{D\}, V, f)$ je rozhodovací systém, kde $C$ je množina podmínkových atributů a $D$ je rozhodovací atribut. Nechť $U/D = \{X_1, X_2, \dots, X_k\}$ je rozklad univerza na disjunktní třídy podle hodnot rozhodnutí $D$. Pro podmnožinu atributů $B \subseteq C$ definujeme:

- **Pozitivní oblast ($\operatorname{POS}_B(D)$):** Množina všech objektů z $U$, které lze na základě atributů $B$ jednoznačně klasifikovat do tříd rozhodnutí $D$. Je tvořena sjednocením dolních aproximací jednotlivých rozhodovacích tříd:

$$\operatorname{POS}_B(D) = \bigcup_{i=1}^k B_* X_i$$

- **Míra závislosti ($\gamma_B(D)$):** Udává podíl objektů univerza, které lze pomocí atributů $B$ deterministicky (bez rozporu) zařadit do správné rozhodovací třídy:

$$\gamma_B(D) = \frac{|\operatorname{POS}_B(D)|}{|U|} = \frac{\sum_{i=1}^k |B_* X_i|}{|U|}$$

Platí $\gamma_B(D) \in [0, 1]$. Hodnota $\gamma_B(D) = 1$ značí úplnou deterministickou závislost rozhodnutí $D$ na atributech z $B$.

### Definice 3.10 (Redukt a jádro)

Nechť $C$ je množina podmínkových atributů a $D$ je rozhodovací atribut.

- **Redukt ($RED \subseteq C$):** Minimální podmnožina atributů vzhledem k množinové inkluzi, která zachovává původní míru závislosti celé sady atributů $C$:

$$\gamma_{RED}(D) = \gamma_C(D)$$

- **Jádro ($CORE$):** Průnik všech reduktů $CORE = \bigcap RED$. Obsahuje kritické atributy, jejichž odstranění z $C$ způsobí pokles míry závislosti ($\gamma_{C \setminus \{a\}}(D) < \gamma_C(D)$).

Nalezení všech reduktů přímým prohledáváním všech podmnožin atributů $2^{|C|}$ je výpočetně velmi náročné (NP-těžký problém). Abychom redukty získali efektivněji, převedeme tento problém na problém ve výrokové logice. Konstruujeme matici rozlišitelnosti, která pro každou dvojici objektů s odlišným rozhodnutím eviduje atributy schopné tyto dva objekty od sebe odlišit. Z matice následně sestavíme funkci rozlišitelnosti jako výrokovou formuli v konjunktivní normální formě (KNF). Její úpravou do disjunktivní normální formy (DNF) pomocí pravidel Booleovy algebry (především absorpce a distributivity) pak systémově vygenerujeme všechny platné redukty.

### Definice 3.11 (Matice a funkce rozlišitelnosti)

Prvky matice rozlišitelnosti $M = (m_{ij})_{n \times n}$ jsou definovány pro objekty s různým rozhodnutím ($D(x_i) \ne D(x_j)$) jako:

$$m_{ij} = \{a \in C \mid a(x_i) \ne a(x_j)\}$$

Funkce rozlišitelnosti $f_D(C)$ je konjunkce disjunkcí vytvořených z neprázdných prvků $m_{ij}$:

$$f_D(C) = \bigwedge_{m_{ij} \ne \emptyset} \left( \bigvee_{a \in m_{ij}} a \right)$$

Převedením $f_D(C)$ z konjunktivní normální formy (KNF) do disjunktivní normální formy (DNF) pomocí pravidel Booleovy algebry získáme v jednotlivých elementárních konjunkcích DNF všechny redukty.

V případech, kdy má rozhodovací tabulka velký počet atributů, je přesný výpočet všech reduktů pomocí převodu na SAT neefektivní kvůli exponenciální časové složitosti. Proto se v praxi využívají hladové (greedy) heuristické algoritmy, z nichž nejznámější je QuickReduct.

### Definice 3.12 (QuickReduct Algoritmus)

QuickReduct vyhledává jediný (lokálně optimální) redukt tak, že začíná s prázdnou množinou atributů $RED = \emptyset$ a v iterativních krocích k ní postupně přidává ten atribut $x \in C \setminus RED$, který přinese největší nárůst míry závislosti $\gamma_{RED \cup \{x\}}(D)$. Algoritmus končí, jakmile dosažená míra závislosti odpovídá míře závislosti celého systému:

$$\gamma_{RED}(D) = \gamma_C(D)$$

### Příklad 3.3 (Výpočet Reduktů pomocí SAT a Heuristiky QuickReduct)

Mějme rozhodovací tabulku s objekty $U = \{x_1, x_2, x_3, x_4\}$, podmínkovými atributy $C = \{a, b, c, d\}$ a rozhodnutím $D$:

| Objekt | $a$ | $b$ | $c$ | $d$ | $D$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $x_1$ | $1$ | $1$ | $0$ | $0$ | **$1$** |
| $x_2$ | $0$ | $0$ | $1$ | $0$ | **$0$** |
| $x_3$ | $1$ | $0$ | $1$ | $1$ | **$1$** |
| $x_4$ | $1$ | $0$ | $0$ | $0$ | **$0$** |

Celková míra závislosti systému pro všechny atributy $C$ je plná: $\gamma_C(D) = \frac{|\{x_1, x_2, x_3, x_4\}|}{4} = 1{,}0$.

#### Metoda 1: Přesný výpočet pomocí SAT

1. **Porovnání dvojic s různým rozhodnutím $D$:** Hledáme množiny atributů $m_{ij}$, které odlišují objekty s $D = 1$ ($x_1, x_3$) od objektů s $D = 0$ ($x_2, x_4$):
   - Pro $x_1$ ($D = 1$): $m_{12} = \{a, b, c\}$, $m_{14} = \{b\}$
   - Pro $x_3$ ($D = 1$): $m_{32} = \{a, d\}$, $m_{34} = \{c, d\}$
2. **Sestavení a úprava funkce rozlišitelnosti:**

$$f_D(a, b, c, d) = (a \vee b \vee c) \wedge (b) \wedge (a \vee d) \wedge (c \vee d)$$

Po aplikaci absorpce klauzulí $(b)$ a roznásobení do DNF dostáváme:

$$f_D(a, b, c, d) = (b \wedge a \wedge c) \vee (b \wedge d)$$

3. **Výsledek METODY SAT:** Získáváme dva redukty $RED_1 = \{a, b, c\}$, $RED_2 = \{b, d\}$ a jádro $CORE = \{b\}$.

#### Metoda 2: Heuristika QuickReduct

Začínáme s $RED = \emptyset$ a cílem $\gamma_C(D) = 1{,}0$.

1. **1. Krok — Výpočet míry závislosti pro jednotlivé atributy:** Testujeme každý atribut samostatně:
   - $\gamma_{\{a\}}(D) = \frac{|\{x_2\}|}{4} = 0{,}25$ (jednoznačně určen pouze $x_2$)
   - $\gamma_{\{b\}}(D) = \frac{|\{x_1\}|}{4} = 0{,}25$ (jednoznačně určen pouze $x_1$)
   - $\gamma_{\{c\}}(D) = \frac{|\emptyset|}{4} = 0{,}00$ (žádný objekt nelze určit bez rozporu)
   - $\gamma_{\{d\}}(D) = \frac{|\{x_3\}|}{4} = 0{,}25$ (jednoznačně určen pouze $x_3$)
   Všechny atributy $a, b, d$ dávají stejný maximální nárůst ($0{,}25$). Zvolíme například $b$ (který tvoří jádro). Nastavíme $RED = \{b\}$ s $\gamma_{\{b\}}(D) = 0{,}25 < 1{,}0$.
2. **2. Krok — Přidání druhého atributu k $RED = \{b\}$:** Testujeme kandidáty ze zbývajících atributů $\{a, c, d\}$:
   - $\gamma_{\{b, a\}}(D)$: rozklad $U/R_{\{b, a\}} = \{\{x_1\}, \{x_2\}, \{x_3, x_4\}\} \implies \operatorname{POS}_{a, b} = \{x_1, x_2\} \implies \gamma = \frac{2}{4} = 0{,}50$
   - $\gamma_{\{b, c\}}(D)$: rozklad $U/R_{\{b, c\}} = \{\{x_1\}, \{x_2, x_3\}, \{x_4\}\} \implies \operatorname{POS}_{b, c} = \{x_1, x_4\} \implies \gamma = \frac{2}{4} = 0{,}50$
   - $\gamma_{\{b, d\}}(D)$: rozklad $U/R_{\{b, d\}} = \{\{x_1\}, \{x_2, x_4\}, \{x_3\}\} \implies \operatorname{POS}_{b, d} = \{x_1, x_2, x_3, x_4\} \implies \gamma = \frac{4}{4} = 1{,}00$
   Největší nárůst poskytl atribut $d$, který zvýšil míru závislosti na $1{,}00$.
3. **Ukončení:** Protože $\gamma_{\{b, d\}}(D) = \gamma_C(D) = 1{,}0$, algoritmus končí.
4. **Výsledek QUICKREDUCT:** Algoritmus úspěšně nalezl minimální redukt $RED = \{b, d\}$.
