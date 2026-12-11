# 8 Entropie a vzájemná informace

> Zdroj: Entropie_8.pdf

Informační teorie poskytuje nástroje pro měření nejistoty (entropie), statistické závislosti (vzájemná informace) a rozdílů mezi pravděpodobnostními rozděleními (KL-divergence). Entropii a vzájemnou informaci lze na rozdíl od rozptylu a Pearsonovy korelace použít i pro nominální kategoriální veličiny. Uplatňují se při kompresi dat, výběru příznaků, konstrukci rozhodovacích stromů a učení pravděpodobnostních modelů.

## 8.1 Vlastní informace a Shannonova entropie

V této kapitole uvažujeme diskrétní náhodné veličiny s konečnými množinami hodnot. Pro veličinu $X$ s množinou hodnot $\mathcal{X}$ označme $p_X(x) = P(X = x)$, kde $p_X(x) \ge 0$, $\sum_{x \in \mathcal{X}} p_X(x) = 1$.

Méně pravděpodobný výsledek přináší více informace. Jistý výsledek nepřináší žádnou novou informaci a informace nezávislých výsledků se sčítají. Těmto požadavkům odpovídá funkce

$$\iota(p) = -\log_2 p, \qquad p \in (0; 1].$$

Pro nezávislé výsledky s pravděpodobnostmi $p$ a $q$ skutečně platí $\iota(pq) = \iota(p) + \iota(q)$.

### Definice 8.1

Vlastní informace výsledku $x$ s $p_X(x) > 0$ je

$$\iota_X(x) = \iota(p_X(x)) = -\log_2 p_X(x).$$

Jednotkou je bit. Pro nemožný výsledek lze formálně položit $\iota_X(x) = +\infty$.

### Definice 8.2

Shannonova entropie je střední hodnota vlastní informace:

$$H(X) = \mathbb{E}[\iota_X(X)] = -\sum_x p_X(x) \log_2 p_X(x),$$

kde $0 \log_2 0 = 0$ podle limity. Entropie vyjadřuje průměrnou nejistotu před pozorováním výsledku. Při použití přirozeného logaritmu je jednotkou nat.

### Příklad 8.1 (Hod kostkou)

Nechť $Z$ je výsledek hodu spravedlivou šestistěnnou kostkou. Každý výsledek má vlastní informaci $\log_2 6 \approx 2,585$ bitu, takže také $H(Z) = \log_2 6$. Pro binární kód s pevnou délkou potřebujeme $\lceil \log_2 6 \rceil = 3$ bity.

Sledujme nyní pouze veličinu $Y = \mathbf{1}_{\{Z=6\}}$, tedy indikátor výskytu šestky. Platí $p_Y(1) = 1/6$, $p_Y(0) = 5/6$. Vlastní informace výsledků jsou

$$\iota_Y(1) = \log_2 6 \approx 2,585, \qquad \iota_Y(0) = \log_2(6/5) \approx 0,263.$$

Jejich vážený průměr je

$$H(Y) = -\frac{1}{6} \log_2 \frac{1}{6} - \frac{5}{6} \log_2 \frac{5}{6} \approx 0,650 \text{ bitu}.$$

Pro Bernoulliho veličinu s parametrem $p$ definujeme binární entropickou funkci

$$h(p) = -p \log_2 p - (1 - p)\log_2(1 - p).$$

Platí $h(0) = h(1) = 0$ a maximum $h(1/2) = 1$. Obr. 7 ukazuje rozdíl mezi vlastní informací a entropií. Entropie se nemění při jednoznačném přeznačení výsledků, může se však snížit při jejich slučování.

[Obr. 7: Vlastní informace a entropie při sledování náhodného jevu „padla šestka“. Vlevo (a) jsou na křivce $\iota(p)$ [bit] vyznačeny vlastní informace výsledků „padla šestka“ ($p = 1/6$, hodnota $2,585$), „nepadla šestka“ ($p = 5/6$, hodnota $0,263$) a $p = 1/2$ ($1$). Vpravo (b) jsou na křivce $h(p)$ [bit] vyznačeny odpovídající hodnoty binární entropie $h(1/6) = h(5/6) \approx 0,650$ bitu a maximum $h(1/2) = 1$. Tečkované čáry znázorňují souřadnice zvýrazněných bodů.]

### Věta 8.1 (Meze Shannonovy entropie)

Pro náhodnou veličinu $X$ s konečnou množinou hodnot $\mathcal{X}$, kde $|\mathcal{X}| = m$, platí

$$0 \le H(X) \le \log_2 m.$$

Dolní meze je dosaženo právě pro jistý výsledek, horní právě pro rovnoměrné rozdělení.

### Příklad 8.2 (Entropie a rozptyl)

Uvažujme veličiny $X$ a $Y$, kde

$$P(X = 0) = P(X = 1) = \frac{1}{2}, \qquad P(Y = 0) = P(Y = 100) = \frac{1}{2}.$$

V obou případech jsou výsledky stejně pravděpodobné, proto $H(X) = H(Y) = 1$ bit. Rozptyly jsou však rozdílné:

$$\operatorname{Var}(X) = \frac{1}{4}, \qquad \operatorname{Var}(Y) = 2500.$$

Rozptyl zohledňuje také číselnou vzdálenost hodnot, zatímco entropie závisí pouze na jejich pravděpodobnostech.

## 8.2 Sdružená a podmíněná entropie

Pro dvě náhodné veličiny označme $p(x, y) = P(X = x, Y = y)$ jejich sdruženou pravděpodobnostní funkci. Marginální a podmíněné pravděpodobnosti získáme jako

$$p_X(x) = \sum_y p(x, y), \qquad p_Y(y) = \sum_x p(x, y), \qquad p(y \mid x) = \frac{p(x, y)}{p_X(x)},$$

kde poslední vztah platí pro $p_X(x) > 0$.

Pro pevnou hodnotu $x$ tvoří pravděpodobnosti $p(y \mid x)$ pro všechny možné hodnoty $y$ podmíněné pravděpodobnostní rozdělení veličiny $Y$ při $X = x$.

Při práci s empirickými daty lze sdružené četnosti hodnot dvou kategoriálních veličin uspořádat do **kontingenční tabulky** (angl. *contingency table*). Nechť veličina $X$ nabývá hodnot $x_1, \dots, x_r$ a veličina $Y$ hodnot $y_1, \dots, y_s$.

| $X \setminus Y$ | $y_1$ | $y_2$ | $\cdots$ | $y_s$ | Celkem |
| --- | --- | --- | --- | --- | --- |
| $x_1$ | $n_{11}$ | $n_{12}$ | $\cdots$ | $n_{1s}$ | $n_{1\cdot}$ |
| $x_2$ | $n_{21}$ | $n_{22}$ | $\cdots$ | $n_{2s}$ | $n_{2\cdot}$ |
| $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ | $\vdots$ | $\vdots$ |
| $x_r$ | $n_{r1}$ | $n_{r2}$ | $\cdots$ | $n_{rs}$ | $n_{r\cdot}$ |
| Celkem | $n_{\cdot 1}$ | $n_{\cdot 2}$ | $\cdots$ | $n_{\cdot s}$ | $N$ |

Hodnota $n_{ij}$ představuje sdruženou četnost výskytu dvojice $(x_i, y_j)$. Řádkové a sloupcové součty

$$n_{i\cdot} = \sum_{j=1}^s n_{ij}, \qquad n_{\cdot j} = \sum_{i=1}^r n_{ij}$$

představují marginální (okrajové) četnosti. Celkový počet pozorování je $N = \sum_{i=1}^r \sum_{j=1}^s n_{ij}$. Vydělením četností hodnotou $N$ získáme empirické sdružené a marginální pravděpodobnosti.

### Definice 8.3 (Sdružená a podmíněná entropie)

**Sdružená entropie** měří nejistotu o dvojici výsledků:

$$H(X, Y) = -\sum_{x, y} p(x, y) \log_2 p(x, y).$$

**Podmíněná entropie** při konkrétní hodnotě $X = x$, kde $p_X(x) > 0$, je

$$H(Y \mid X = x) = -\sum_y p(y \mid x) \log_2 p(y \mid x).$$

**Podmíněná entropie** $H(Y \mid X)$ vyjadřuje průměrnou zbývající nejistotu o $Y$ při znalosti $X$:

$$H(Y \mid X) = \sum_{x : p_X(x) > 0} p_X(x) H(Y \mid X = x).$$

### Příklad 8.3 (Sudost a výskyt šestky)

Vraťme se k hodu spravedlivou šestistěnnou kostkou. Nechť $Z$ označuje výsledek hodu a $Y = \mathbf{1}_{\{Z=6\}}$ indikátor výskytu šestky. Přidáme indikátor sudosti $X = \mathbf{1}_{\{Z \in \{2;4;6\}\}}$. Sdružené a marginální rozdělení jsou

| | $Y = 0$ | $Y = 1$ | $p_X(x)$ |
| --- | --- | --- | --- |
| $X = 0$ | $3/6$ | $0$ | $3/6$ |
| $X = 1$ | $2/6$ | $1/6$ | $3/6$ |
| $p_Y(y)$ | $5/6$ | $1/6$ | $1$ |

Platí $H(X) = 1$ a $H(Y) \approx 0,650$. Pokud padlo liché číslo, šestka je vyloučena; pokud padlo sudé číslo, má šestka pravděpodobnost $1/3$. Proto

$$H(Y \mid X = 0) = 0, \qquad H(Y \mid X = 1) = h(1/3) \approx 0,918.$$

Průměrná zbývající nejistota je: $H(Y \mid X) = \frac{1}{2} \cdot 0 + \frac{1}{2} h(1/3) \approx 0,459$. Sdružená entropie je: $H(X, Y) = -\frac{1}{2}\log_2 \frac{1}{2} - \frac{1}{3}\log_2 \frac{1}{3} - \frac{1}{6}\log_2 \frac{1}{6} \approx 1,459$.

### Věta 8.2 (Řetízkové pravidlo)

$$H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y).$$

Celkovou nejistotu tedy můžeme rozložit na nejistotu o první veličině a zbývající nejistotu o druhé. Pro nezávislé veličiny platí $H(Y \mid X) = H(Y)$, a tedy $H(X, Y) = H(X) + H(Y)$.

**Odhad pravděpodobností z dat.** Při práci s reálnými daty obvykle neznáme skutečná pravděpodobnostní rozdělení. Pravděpodobnosti proto odhadujeme pomocí relativních četností. Z kontingenční tabulky sestavené pro $N$ párových pozorování získáme odhady

$$\widehat{p}(x_i, y_j) = \frac{n_{ij}}{N}, \qquad \widehat{p}_X(x_i) = \frac{n_{i\cdot}}{N}, \qquad \widehat{p}_Y(y_j) = \frac{n_{\cdot j}}{N}.$$

Pro $n_{i\cdot} > 0$, resp. $n_{\cdot j} > 0$, získáme odhady podmíněných pravděpodobností

$$\widehat{p}(y_j \mid x_i) = \frac{n_{ij}}{n_{i\cdot}}, \qquad \widehat{p}(x_i \mid y_j) = \frac{n_{ij}}{n_{\cdot j}}.$$

Dosazením těchto odhadů do příslušných vztahů získáme empirické hodnoty informačních měr.

## 8.3 Křížová entropie a Kullbackova–Leiblerova divergence

Skutečné pravděpodobnostní rozdělení $P$ často neznáme a nahrazujeme je modelovým rozdělením $Q$ na stejné množině výsledků. Potřebujeme posoudit, jak dobře model skutečné rozdělení vystihuje. Entropii rozdělení $P$ označíme $H(P)$.

### Definice 8.4

Křížová entropie je očekávaná logaritmická ztráta modelu $Q$ při výsledcích z rozdělení $P$:

$$H_\times(P, Q) = -\sum_x P(x) \log_2 Q(x).$$

Informaci $-\log_2 Q(x)$ určujeme podle modelu, ale průměrujeme ji podle skutečných pravděpodobností $P(x)$. Pro správný model platí $H_\times(P, P) = H(P)$.

### Definice 8.5

Kullbackova–Leiblerova divergence (KL-divergence) měří dodatečnou logaritmickou ztrátu způsobenou použitím modelu $Q$ namísto skutečného rozdělení $P$:

$$D_{\mathrm{KL}}(P \parallel Q) = H_\times(P, Q) - H(P) = \sum_{x : P(x) > 0} P(x) \log_2 \frac{P(x)}{Q(x)}.$$

KL-divergence je nezáporná a je nulová právě pro $P = Q$. Není metrikou, protože obecně není symetrická a nesplňuje trojúhelníkovou nerovnost. Členy s $P(x) = 0$ nepřispívají k součtům. Pokud $P(x) > 0$ a $Q(x) = 0$, jsou křížová entropie i KL-divergence nekonečné.

### Příklad 8.4 (Nesprávný model)

Vraťme se k hodu spravedlivou šestistěnnou kostkou a sledujme pouze to, zda padla šestka. Náhodná veličina $Y$ nabývá dvou hodnot: $Y = 0$, pokud šestka nepadla, a $Y = 1$, pokud padla.

Předpokládejme, že model $Q$ nesprávně považuje oba výsledky za stejně pravděpodobné.

| $y$ | Význam | $P(y)$ | $Q(y)$ |
| --- | --- | --- | --- |
| $0$ | Nepadla šestka | $5/6$ | $1/2$ |
| $1$ | Padla šestka | $1/6$ | $1/2$ |

Z příkladu s indikátorem šestky víme, že $H(P) \approx 0,650$ bitu. Model $Q$ přiřazuje oběma výsledkům informaci $-\log_2(1/2) = 1$ bit, proto

$$H_\times(P, Q) = \frac{5}{6} \cdot 1 + \frac{1}{6} \cdot 1 = 1 \text{ bit}.$$

Dodatečná logaritmická ztráta nesprávného modelu je tedy v průměru

$$D_{\mathrm{KL}}(P \parallel Q) \approx 1 - 0,650 = 0,350 \text{ bitu na výsledek}.$$

**Využití při strojovém učení.** Protože $H_\times(P, Q) = H(P) + D_{\mathrm{KL}}(P \parallel Q)$ a $H(P)$ nezávisí na modelu, minimalizací křížové entropie minimalizujeme také KL-divergenci. Při klasifikaci model předpovídá pravděpodobnosti $q_j$ jednotlivých tříd. Pro objekt se skutečnou třídou $c$ a indikátory $p_j = \mathbf{1}_{\{j=c\}}$ je ztráta

$$\mathcal{L} = -\sum_j p_j \log_2 q_j = -\log_2 q_c.$$

Nízká pravděpodobnost správné třídy je silně penalizována: pro $q_c = 0,9$ je ztráta přibližně $0,152$, pro $q_c = 0,1$ již $3,322$. Při trénování minimalizujeme průměrnou ztrátu přes trénovací objekty. Obdobně se učí jazykové modely předpovídat další token. V implementacích se běžně používá přirozený logaritmus, který mění pouze měřítko ztráty.

## 8.4 Vzájemná informace

### Definice 8.6

**Vzájemná informace** (angl. *Mutual Information*, MI) měří průměrné snížení nejistoty o jedné veličině při znalosti druhé:

$$
\begin{aligned}
I(X; Y) &= H(Y) - H(Y \mid X) \\
        &= H(X) - H(X \mid Y) \\
        &= H(X) + H(Y) - H(X, Y).
\end{aligned}
$$

Vzájemnou informaci lze chápat také jako odchylku od nezávislosti. Porovnáváme skutečné sdružené rozdělení s rozdělením, které by vzniklo při nezávislosti veličin:

$$I(X; Y) = D_{\mathrm{KL}}(P_{XY} \parallel P_X P_Y) = \sum_{x, y : p(x, y) > 0} p(x, y) \log_2 \frac{p(x, y)}{p_X(x) p_Y(y)}.$$

Vzájemná informace je symetrická, platí $0 \le I(X; Y) \le \min\{H(X), H(Y)\}$ a je nulová právě pro nezávislé veličiny. Pokud lze $Y$ jednoznačně určit z $X$ (s pravděpodobností jedna), platí $I(X; Y) = H(Y)$.

Znalost $X$ snižuje nejistotu o $Y$ v průměru, nikoli nutně pro každou konkrétní hodnotu $X = x$. V příkladu s kostkou je například $H(Y \mid X = 1) > H(Y)$.

Vztahy mezi entropiemi jednotlivých veličin, sdruženou a podmíněnými entropiemi a vzájemnou informací znázorňuje obr. 8.

[Obr. 8: Informační diagram pro dvě náhodné veličiny. Dvě překrývající se množiny $H(X)$ a $H(Y)$ tvoří celek $H(X, Y)$; levá část bez překryvu odpovídá $H(X \mid Y)$, překryv odpovídá vzájemné informaci $I(X; Y)$ a pravá část bez překryvu odpovídá $H(Y \mid X)$. Oblasti jsou schematické, nikoli v měřítku.]

**Normalizovaná vzájemná informace.** Protože horní mez vzájemné informace závisí na entropiích porovnávaných veličin, používá se často její normalizovaná varianta (angl. *Normalized Mutual Information*, NMI). Jednou z běžných normalizací je

$$\operatorname{NMI}(X, Y) = \frac{2 I(X; Y)}{H(X) + H(Y)},$$

pokud $H(X) + H(Y) > 0$.

Hodnoty NMI leží v intervalu $[0; 1]$. Hodnota $0$ odpovídá nezávislým veličinám, hodnota $1$ znamená, že znalost jedné veličiny umožňuje jednoznačně určit hodnotu druhé a naopak.

NMI se často využívá při porovnávání výsledků shlukování nebo detekce komunit. Náhodné veličiny $X$ a $Y$ v tomto případě reprezentují příslušnost náhodně vybraného objektu ke shlukům ve dvou porovnávaných rozděleních. NMI nezávisí na označení jednotlivých shluků.

### Příklad 8.5 (Vzájemná informace a její normalizace)

Vraťme se k příkladu s hodem spravedlivou šestistěnnou kostkou, kde $X$ je indikátor sudosti a $Y$ indikátor výskytu šestky. Z předchozích výpočtů víme, že

$$H(X) = 1, \qquad H(Y) \approx 0,650, \qquad H(Y \mid X) \approx 0,459.$$

Vzájemná informace je tedy

$$I(X; Y) = H(Y) - H(Y \mid X) \approx 0,650 - 0,459 = 0,191 \text{ bitu}.$$

Znalost sudosti výsledku snižuje nejistotu o výskytu šestky v průměru o $0,191$ bitu.

Normalizovaná vzájemná informace je

$$\operatorname{NMI}(X, Y) = \frac{2 I(X; Y)}{H(X) + H(Y)} \approx \frac{2 \cdot 0,1909}{1 + 0,6500} \approx 0,231.$$

Veličiny tedy nejsou nezávislé, ale znalost hodnoty jedné z nich neumožňuje vždy jednoznačně určit hodnotu druhé. Na rozdíl od MI je NMI bezrozměrná.

**Vzájemná informace a korelace.** Pearsonova korelace zachycuje lineární asociaci, zatímco vzájemná informace (MI) zachycuje obecnou statistickou závislost.

### Příklad 8.6 (Nelineární závislost)

Nechť $X$ je rovnoměrná na $\{-1, 0, 1\}$ a $Y = X^2$. Pearsonova korelace je nulová, přesto je $Y$ jednoznačně určena hodnotou $X$. Proto

$$I(X; Y) = H(Y) = h(1/3) \approx 0,9183 \text{ bitu}.$$

Nulová korelace tedy nezaručuje nezávislost.

Korelace má pevný rozsah $[-1, 1]$ a rozlišuje znaménko lineární asociace. MI je nezáporná, její horní mez závisí na entropiích a znaménko asociace nerozlišuje. Je použitelná i pro kategorické veličiny, ale její odhad může být náročnější.

MI se využívá při výběru příznaků, hodnocení reprezentací a porovnávání shlukování. V rozhodovacím stromu je informační zisk rozdělení $S$ (např. podle podmínky $X \le t$) vzhledem k cílové třídě $Y$ roven $I(S; Y) = H(Y) - H(Y \mid S)$.

Při malém vzorku může být v důsledku výběrové variability empirická MI kladná i pro nezávislé veličiny.

## 8.5 Entropie a bezztrátová komprese

Uvažujme zdroj generující posloupnosti symbolů z množiny $\{x_1, \dots, x_m\}$ s pravděpodobnostmi výskytu $p_1, \dots, p_m$. Cílem bezztrátové komprese je zakódovat tyto posloupnosti pomocí co nejmenšího počtu bitů při zachování možnosti jejich jednoznačné rekonstrukce. Častějším symbolům proto přiřazujeme kratší kódová slova, méně častým symbolům delší.

Jednoznačnou dekódovatelnost zaručuje **prefixový kód**, v němž žádné kódové slovo není prefixem jiného. Posloupnost tak lze dekódovat průběžně bez oddělovačů.

Označme $l_i$ délku kódového slova symbolu $x_i$. Minimalizujeme průměrnou délku kódového slova

$$L = \sum_{i=1}^m p_i l_i.$$

Pro posloupnost $N$ symbolů se stejným marginálním rozdělením je očekávaná celková délka kódu $NL$. Dolní mez hodnoty $L$ určuje entropie zdroje.

### Věta 8.3 (Meze průměrné délky kódu)

Pro konečný zdroj s alespoň dvěma symboly kladné pravděpodobnosti platí pro každý jednoznačně dekódovatelný binární symbolový kód $L \ge H(X)$. Existuje prefixový kód splňující

$$H(X) \le L < H(X) + 1.$$

**Huffmanův algoritmus** konstruuje prefixový kód s minimální průměrnou délkou. Opakovaně spojuje dva uzly s nejmenšími pravděpodobnostmi do nového uzlu ohodnoceného jejich součtem, až vznikne kořen binárního stromu. Hrany označíme $0$ a $1$; cesta od kořene k listu určuje kódové slovo příslušného symbolu.

### Příklad 8.7 (Entropie a Huffmanův kód)

Pro symboly $a, b, c, d, e$ s pravděpodobnostmi $0,40; 0,25; 0,15; 0,12; 0,08$ proběhnou sloučení

$$
\begin{aligned}
0,08 + 0,12 &= 0,20, & 0,15 + 0,20 &= 0,35, \\
0,25 + 0,35 &= 0,60, & 0,40 + 0,60 &= 1.
\end{aligned}
$$

| Symbol | $a$ | $b$ | $c$ | $d$ | $e$ |
| --- | --- | --- | --- | --- | --- |
| Pravděpodobnost | $0,40$ | $0,25$ | $0,15$ | $0,12$ | $0,08$ |
| Kód | `0` | `10` | `110` | `1110` | `1111` |
| Délka | $1$ | $2$ | $3$ | $4$ | $4$ |

Průměrná délka kódového slova je: $L = 0,40 \cdot 1 + 0,25 \cdot 2 + 0,15 \cdot 3 + 0,12 \cdot 4 + 0,08 \cdot 4 = 2,15$.

Entropii zdroje vypočítáme z původního rozdělení symbolů:

$$
\begin{aligned}
H(X) &= -\sum_i p_i \log_2 p_i \\
     &= -\bigl(0,40 \log_2 0,40 + 0,25 \log_2 0,25 \\
     &\quad + 0,15 \log_2 0,15 + 0,12 \log_2 0,12 \\
     &\quad + 0,08 \log_2 0,08\bigr) \approx 2,0979.
\end{aligned}
$$

Kód s pevnou délkou vyžaduje $\lceil \log_2 5 \rceil = 3$ bity na symbol. Huffmanův kód potřebuje v průměru $2,15$ bitu na symbol, dosahuje tedy úspory $28,3\,\%$ a blíží se entropické dolní mezi.

**Shrnutí.** Vlastní informace popisuje překvapivost výsledku, entropie její očekávanou hodnotu, podmíněná entropie zbývající nejistotu a vzájemná informace její průměrné snížení. Křížová entropie měří očekávanou logaritmickou ztrátu modelu a KL-divergence její nárůst oproti správnému rozdělení. Entropie současně určuje dolní mez průměrné délky jednoznačně dekódovatelného symbolového kódu.
