# 🎯 TABULE: MPI CVIČENÍ 5–8 (JAK PRO DEBILA)

## 📋 Mapa & Progress

| Cvičení | Co je v něm (v lidské řeči) | Stav | Čas |
| :--- | :--- | :---: | :---: |
| **Cv. 5 – Topologie** | Bubliny bez pravítka, vnitřek/uzávěr/hranice, Pawlak, $T_0/T_1/T_2$, spojitost | ⏳ | ~20 min |
| **Cv. 6 – Prokletí dimenzionality** | Slupka $c^D$, rohy krychle, koncentrace normy, kolmost, $k$-d stromy | ⏳ | ~15 min |
| **Cv. 7 – Redukce dimenze** | PCA, náhodné projekce, NMF, MDS, výběr metody | ⏳ | ~20 min |
| **Cv. 8 – Entropie & informace** | Entropie, podmíněná, MI/NMI, KL-divergence, Huffman | ⏳ | ~25 min |

```mermaid
flowchart TD
    CV5["Cv. 5: Topologie (blizkost bez pravitka)"]
    CV6["Cv. 6: Vysoke dimenze (pravitko a stromy selhavaji)"]
    CV7["Cv. 7: Redukce dimenze (zmensi D a zachovej podstatu)"]
    CV8["Cv. 8: Entropie a MI (mereni nejistoty a zavislosti i bez cisel)"]
    CV5 --> CV6 --> CV7 --> CV8
```

*(Propojení v pozadí: t-SNE a UMAP z Cv. 7 používají KL-divergenci z Cv. 8; výběr příznaků v Cv. 7 používá vzájemnou informaci MI z Cv. 8.)*

---

# 🟢 ČÁST 1: CVIČENÍ 5 — TOPOLOGIE

**V 1 větě:** Zahodíš pravítko, blízkost určují jen povolené „bubliny“ (otevřené množiny $\tau$).

## 3 bezpodmínečné pravdy
1. **Uzavřená = doplněk otevřené** ($F = X \setminus U$). Množina může být otevřená, uzavřená, obojí (*clopen*), nebo ani jedno.
2. **$\operatorname{int}(A)$** = největší otevřená uvnitř $A$ (bezpečně na trávníku). **$\operatorname{cl}(A)$** = nejmenší uzavřená obsahující $A$ (pozemek i s plotem). **$\partial A = \operatorname{cl}(A) \setminus \operatorname{int}(A)$** (samotný plot).
3. **Metrika $\implies T_2 \implies T_1 \implies T_0$.** Selže-li $T_2$ (nebo cokoliv slabšího), prostor **není metrizovatelný** (pravítko na něj nejde nasadit).

## Příklady & ověřené výsledky

### P1: Eukleidovský prostor $(\mathbb{R}, d_2)$
- **Tlačenice vs. kaktus:** $A'$ (hromadné body) = v okolí je nekonečně mnoho dalších bodů z $A$. $\operatorname{Iso}(A)$ (izolované) = osamělý bod v $A$, kolem kterého je prázdno.

| Množina | $\operatorname{int}$ | $\operatorname{cl}$ | $\partial$ | Hromadné ($'$) | Izolované ($\operatorname{Iso}$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $A = (0, 2] \cup \{4\}$ | $(0, 2)$ | $[0, 2] \cup \{4\}$ | $\{0, 2, 4\}$ | $[0, 2]$ | $\{4\}$ |
| $B = \mathbb{Q} \cap [0, 1]$ | $\emptyset$ *(všude jsou iracionální)* | $[0, 1]$ | $[0, 1]$ | $[0, 1]$ | $\emptyset$ |

### P2: Konečná topologie na $X = \{a, b, c, d\}$
- $\tau_1 = \{\emptyset, \{a\}, \{c\}, \{a, c\}, \{a, b, c\}, X\} \implies$ uzavřené $\mathcal{F}_1 = \{X, \{b, c, d\}, \{a, b, d\}, \{b, d\}, \{d\}, \emptyset\}$.
- $\tau_2 = \{\emptyset, \{a\}, \{b, c, d\}, X\} \implies$ uzavřené $\mathcal{F}_2 = \{X, \{b, c, d\}, \{a\}, \emptyset\}$.

Podmnožiny $M = \{b, c\}$ a $N = \{a, b, c\}$:

| Prostor a množina | $\operatorname{int}$ | $\operatorname{cl}$ | $\partial = \operatorname{cl} \setminus \operatorname{int}$ |
| :--- | :--- | :--- | :--- |
| $\tau_1 : M = \{b, c\}$ | $\{c\}$ | $\{b, c, d\}$ | $\{b, d\}$ |
| $\tau_1 : N = \{a, b, c\}$ | $\{a, b, c\}$ | $X$ | $\{d\}$ |
| $\tau_2 : M = \{b, c\}$ | $\emptyset$ | $\{b, c, d\}$ | $\{b, c, d\}$ |
| $\tau_2 : N = \{a, b, c\}$ | $\{a\}$ | $X$ | $\{b, c, d\}$ |

- **Minimální báze** (vyhoď $\emptyset$ a každou otevřenou, která jde složit sjednocením menších otevřených):
  - $\mathcal{B}_1 = \{\{a\}, \{c\}, \{a, b, c\}, X\}$ *(pozor: $\{a, b, c\}$ ani $X$ nejdou poskládat z menších $\to$ musí zůstat)*
  - $\mathcal{B}_2 = \{\{a\}, \{b, c, d\}\}$ *($X = \{a\} \cup \{b, c, d\}$, takže $X$ letí pryč)*
- **Souvislost** (existuje neprázdná vlastní clopen množina?):
  - $(X, \tau_1)$: **souvislý** (clopen jsou jen $\emptyset$ a $X$).
  - $(X, \tau_2)$: **nesouvislý** ($\{a\}$ a $\{b, c, d\}$ jsou otevřené i uzavřené naráz $\to$ prostor se rozpadne na dva kusy).

### P3: Pawlakova topologie (Rough Sets)
- $U = \{1, 2, 3, 4, 5, 6\}$, rozklad na „pytle nerozlišitelných prvků“: $U/R = \{\{1, 2\}, \{3, 4, 5\}, \{6\}\}$.
- **Báze:** $\mathcal{B}_R = U/R$. **Topologie $\tau_R$:** všechna sjednocení pytlů ($\emptyset$, 3 jednotlivé pytle, 3 dvojice pytlů, $U$) $\implies |\tau_R| = 2^3 = 8$ množin.
- $\underline{R}(A) = \operatorname{int}(A)$ = pytle celé uvnitř $A$ (*100% jistota*). $\overline{R}(A) = \operatorname{cl}(A)$ = pytle, co se $A$ aspoň dotknou (*možná ano*). $\operatorname{BN}_R(A) = \partial A = \overline{R}(A) \setminus \underline{R}(A)$ (*nejistota*).

| Množina | $\underline{R} = \operatorname{int}$ | $\overline{R} = \operatorname{cl}$ | $\operatorname{BN}_R = \partial$ |
| :--- | :--- | :--- | :--- |
| $A = \{2, 3, 4\}$ | $\emptyset$ | $\{1, 2, 3, 4, 5\}$ | $\{1, 2, 3, 4, 5\}$ |
| $B = \{1, 2, 3, 4\}$ | $\{1, 2\}$ | $\{1, 2, 3, 4, 5\}$ | $\{3, 4, 5\}$ |

- **Vlastnosti $(U, \tau_R)$:** **nesouvislý** (každý pytel je clopen), **nesplňuje ani $T_0$** (prvky $1$ a $2$ jsou v jednom pytli a nejdou oddělit), tedy **ne $T_1$, ne $T_2$, ne metrizovatelný**.

### P4: Oddělovací axiomy & metrizovatelnost
- **$T_0$:** aspoň jedna bublina rozliší $x$ od $y$. **$T_1$:** každý má vlastní bublinu bez toho druhého ($\iff$ každý bod $\{x\}$ je uzavřený). **$T_2$ (Hausdorff):** dvě bubliny kolem $x$ a $y$, co se ani nedotknou.

| Prostor | $T_0$ | $T_1$ | $T_2$ | Metrizovatelný | Proč |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Indiskrétní $X=\{1,2\}$, $\tau=\{\emptyset, X\}$ | ❌ | ❌ | ❌ | ❌ | Žádná bublina nerozliší $1$ a $2$. |
| Sierpiński $X=\{0,1\}$, $\tau=\{\emptyset, \{1\}, X\}$ | ✅ | ❌ | ❌ | ❌ | $\{1\}$ oddělí $1$ od $0$, ale $0$ nemá bublinu bez $1$. |
| Kofinitní na $\mathbb{R}$ *(doplněk konečný)* | ✅ | ✅ | ❌ | ❌ | Jednobodové uzavřené ($T_1$), ale každé dvě neprázdné otevřené se protnou (ne $T_2$). |

### P5: Spojité zobrazení $f : (X, \tau_X) \to (Y, \tau_Y)$
- **Pravidlo:** Pro KAŽDOU otevřenou $V \in \tau_Y$ musí být vzor $f^{-1}(V)$ otevřený v $\tau_X$.
- **a)** $f(1)=a, f(2)=a, f(3)=b$; $\tau_X = \{\emptyset, \{1\}, \{1,2\}, X\}$, $\tau_Y = \{\emptyset, \{a\}, Y\}$:
  - $f^{-1}(\emptyset)=\emptyset \in \tau_X$, $f^{-1}(\{a\})=\{1,2\} \in \tau_X$, $f^{-1}(Y)=X \in \tau_X \implies$ **ANO, spojité**.
- **b)** $\operatorname{id} : (\mathbb{R}, \tau_{\text{diskr}}) \to (\mathbb{R}, \tau_{\text{std}})$: v diskrétní topologii je otevřená každá podmnožina $\implies$ **ANO, spojité**.
- **c)** $\operatorname{id} : (\mathbb{R}, \tau_{\text{std}}) \to (\mathbb{R}, \tau_{\text{diskr}})$: např. $\{0\}$ je v diskrétní otevřené, ale vzor $\{0\}$ není otevřený ve standardní $\implies$ **NE, nespojité**.

## ⚠️ 3 chytáky na test (Cv. 5)
1. $T_1 \iff$ všechny jednobodové množiny $\{x\}$ jsou uzavřené.
2. Do minimální báze nepatří $\emptyset$, ale $X$ tam patří, pokud nejde poskládat z menších otevřených (viz $\mathcal{B}_1$).
3. U spojitosti kontroluješ **vzory** $f^{-1}(V)$ (zpětný směr!), ne obrazy $f(U)$.

---

# 🟣 ČÁST 2: CVIČENÍ 6 — PROKLETÍ DIMENZIONALITY

**V 1 větě:** Ve velkém $D$ se intuice z 2D/3D rozbije: hmota uteče na slupku a do rohů, vzdálenosti splývají a náhodné směry jsou na sebe kolmé.

## 2 bezpodmínečné pravdy
1. **Mocnina $c^D$:** když $c < 1$, tak $c^D \to 0$ (jádro koule zmizí); když $c > 1$, tak $c^D \to \infty$ (počet buněk $m^D$ exploduje).
2. **Průměr $D$ nezávislých složek zabíjí rozptyl:** $\operatorname{Var}(\text{průměr}) = \frac{\sigma^2}{D} \to 0$ (Zákon velkých čísel $\implies$ délky i úhly ztuhnou na jednu hodnotu).

## Příklady & ověřené výsledky

### P1: Hyperkoule $K_D(r)$ vs. hyperkrychle $C_D(r) = [-r, r]^D$
- Vzorec objemu: $V(K_D(r)) = \frac{\pi^{D/2}}{\Gamma(D/2 + 1)} r^D$, kde $\Gamma(n) = (n-1)!$ pro celá $n \ge 1$.
- **a) Jednotková koule ($r=1$):**
  - $D = 2$: $V(K_2(1)) = \frac{\pi^1}{\Gamma(2)} = \pi \approx 3{,}1416$.
  - $D = 4$: $V(K_4(1)) = \frac{\pi^2}{\Gamma(3)} = \frac{\pi^2}{2} \approx 4{,}9348$.
  - **Limita:** $\lim_{D\to\infty} V(K_D(r)) = 0$ pro jakékoli pevné $r > 0$ ($\Gamma$ roste faktoriálově rychleji než mocnina).
- **b) Objem vnější slupky** o tloušťce $\varepsilon$: jádro má podíl $(1 - \varepsilon)^D$, slupka má $1 - (1 - \varepsilon)^D$.

| $D$ | $\varepsilon$ | Podíl jádra $(1-\varepsilon)^D$ | Podíl slupky $1 - (1-\varepsilon)^D$ |
| :---: | :---: | :--- | :--- |
| $5$ | $0{,}1$ | $0{,}5905$ | $0{,}4095$ |
| $5$ | $0{,}01$ | $0{,}9510$ | $0{,}0490$ |
| $50$ | $0{,}1$ | $0{,}0052$ | **$0{,}9948$ (99,5 % ve slupce!)** |
| $50$ | $0{,}01$ | $0{,}6050$ | $0{,}3950$ |

- **c) Koule vs. opsaná krychle $[-1, 1]^D$:**
  - Objem krychle je $2^D \to \infty$, zatímco objem koule $\to 0$, takže poměr $\frac{V(K_D(1))}{V(C_D(1))} \to 0$.
  - Roh krychle leží v $(1, 1, \dots, 1)$ $\implies$ vzdálenost od středu je $\sqrt{1^2 + \dots + 1^2} = \sqrt{D}$ (trčí daleko mimo kouli o poloměru $1$).

### P2: Koncentrace normy (Shell phenomenon)
Nechť $X_1, \dots, X_D$ jsou i.i.d. s $\mathbb{E}[X_i^2] = 1$ a $\operatorname{Var}(X_i^2) = \sigma^2 < \infty$.
- **a)** $\mathbb{E}\left[\frac{1}{D}\lVert x \rVert_2^2\right] = \frac{1}{D}\sum_{i=1}^D \mathbb{E}[X_i^2] = 1$; $\operatorname{Var}\left(\frac{1}{D}\lVert x \rVert_2^2\right) = \frac{\sigma^2}{D} \xrightarrow{D\to\infty} 0$. Podle zákona velkých čísel $\frac{1}{D}\lVert x \rVert_2^2 \xrightarrow{P} 1$.
- **b)** Typická vzdálenost od počátku roste jako **$\sqrt{D}$** (a všechny body leží v tenké slupce kolem poloměru $\sqrt{D}$).
- **c) Krychle $[0, 1]^D$ vs. sféra $S^{D-1}$:**
  - Na sféře $S^{D-1}$ je norma pevně $1$ vždy.
  - V krychli $[0, 1]^D$ je $\mathbb{E}[X_i^2] = \int_0^1 x^2\,dx = \frac{1}{3} \implies$ typická norma je $\sqrt{D/3}$ (také roste jako $\sqrt{D}$ a koncentruje se ve slupce).

### P3: Ortogonalita náhodných směrů
- **a) Na jednotkové sféře $S^{D-1}$:** $\mathbb{E}[\cos\theta] = 0$, $\operatorname{Var}(\cos\theta) = \frac{1}{D} \to 0 \implies \cos\theta \to 0 \implies$ úhel **$\theta \to 90^\circ$** (náhodné vektory jsou téměř jistě kolmé).
- **b) V kladné krychli $[0, 1]^D$:** všechny souřadnice jsou kladné $\implies$ míří do jednoho kvadrantu! $\mathbb{E}[X_i Y_i] = \frac{1}{2}\cdot\frac{1}{2} = \frac{1}{4}$ a $\mathbb{E}[X_i^2] = \frac{1}{3} \implies \cos\theta \to \frac{1/4}{1/3} = \frac{3}{4} = 0{,}75$ ($\theta \approx 41{,}4^\circ$, směry se sbíhají k hlavní diagonále).
- **c) Dopad na data:**
  - *Komplikuje:* nejbližší a nejvzdálenější soused splývají, kosinová podobnost na sféře ztrácí rozlišovací schopnost.
  - *Usnadňuje:* do vysokého prostoru se vejde obrovské množství téměř kolmých směrů (využívají náhodné projekce a hyperdimenzionální počítání HDC).

### P4: Řídkost prostoru a selhání $k$-d stromů
- Pro $D = 20$ příznaků a $m = 5$ intervalů na příznak:
  - **a) Počet buněk:** $5^{20} = 95\,367\,431\,640\,625 \approx 9{,}54 \times 10^{13}$.
  - **b) Průměrná zaplněnost pro $N = 10\,000$ bodů:** $\frac{10\,000}{5^{20}} \approx 1{,}05 \times 10^{-10}$ (skoro 100 % buněk je prázdných).
  - **c) Proč selžou $k$-d stromy:** $k$-d strom zrychluje hledání souseda ořezáváním větví, do kterých nezasáhne vyhledávací koule kolem dotazu. Kvůli řídkosti je nejbližší soused daleko $\to$ koule má obrovský poloměr $\to$ protne skoro všechny dělící nadroviny $\to$ nic nejde oříznout $\to$ rychlost spadne z $O(\log N)$ na $O(N)$.

## ⚠️ 3 chytáky na test (Cv. 6)
1. Pozor na rozdíl **sféra $S^{D-1}$** ($\cos\theta \to 0$, $90^\circ$) vs. **kladná krychle $[0,1]^D$** ($\cos\theta \to 3/4$, cca $41{,}4^\circ$).
2. $\lim_{D\to\infty} V(K_D(r)) = 0$ platí pro **jakékoli pevné $r > 0$**, nejen $r=1$.
3. Koncentrace normy: vzdálenost od počátku neroste k $1$, ale roste jako $\sqrt{D}$ — jen se zmenšuje relativní tloušťka slupky kolem $\sqrt{D}$.

---

# 🔵 ČÁST 3: CVIČENÍ 7 — METODY REDUKCE DIMENZE

**V 1 větě:** Tabulku $N \times D$ (body $\times$ příznaky) zmenšíš na $N \times d$ ($d < D$). Žádná metoda nezachová všechno najednou — každá chrání jinou vlastnost.

## 3 bezpodmínečné pravdy
1. **Řádky $N$ (objekty) se nemění**, zmenšují se jen sloupce $D \to d$.
2. **PCA** hledá kolmé osy s největším rozptylem = vlastní vektory kovarianční matice $C$ (a je citlivá na měřítko!).
3. **Extrakce příznaků** vytváří nové kombinované osy (PCA, MDS, NMF, t-SNE, UMAP); **výběr příznaků** jen vyhodí nepotřebné původní sloupce (zachová názvy).

## Příklady & ověřené výsledky

### P1: PCA krok za krokem
Data $X = \begin{pmatrix} 1 & 1 \\ 3 & 4 \\ 5 & 1 \end{pmatrix}$ ($N=3$ body, $D=2$ příznaky).
- **a) Průměry sloupců:** $\bar{x}_1 = \frac{1+3+5}{3} = 3$, $\bar{x}_2 = \frac{1+4+1}{3} = 2$. Centrovaná matice (odečti průměry):
  $$\tilde{X} = \begin{pmatrix} -2 & -1 \\ 0 & 2 \\ 2 & -1 \end{pmatrix}$$
- **b) Výběrová kovarianční matice:**
  $$C = \frac{1}{N-1}\tilde{X}^T\tilde{X} = \frac{1}{2}\begin{pmatrix} (-2)^2+0^2+2^2 & (-2)(-1)+0\cdot 2+2(-1) \\ (-1)(-2)+2\cdot 0+(-1)2 & (-1)^2+2^2+(-1)^2 \end{pmatrix} = \frac{1}{2}\begin{pmatrix} 8 & 0 \\ 0 & 6 \end{pmatrix} = \begin{pmatrix} 4 & 0 \\ 0 & 3 \end{pmatrix}$$
- **c) Vlastní čísla & vektory:** $C$ je diagonální $\implies$ vlastní čísla jsou na diagonále:
  - $\lambda_1 = 4 \implies v_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ (**1. hlavní komponenta**, větší rozptyl).
  - $\lambda_2 = 3 \implies v_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$.
- **d) Projekce do 1D:** $Y = \tilde{X}v_1 = \begin{pmatrix} -2 \\ 0 \\ 2 \end{pmatrix}$. Zachovaný podíl rozptylu (CEVR): $\frac{\lambda_1}{\lambda_1+\lambda_2} = \frac{4}{4+3} = \frac{4}{7} \approx 57{,}14\%$.
- **e) Centrování vs. standardizace:** Centrování jen posune průměr do nuly. Standardizace navíc vydělí každý sloupec směrodatnou odchylkou ($s_1 = \sqrt{4} = 2$, $s_2 = \sqrt{3}$). Tím se nová kovarianční matice změní na jednotkovou $C_{\text{std}} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ $\implies \lambda_1 = \lambda_2 = 1 \implies$ první hlavní komponenta **přestane být jednoznačná** (každý směr má stejný rozptyl $1$).

### P2: Náhodná projekce a zachování normy
$x = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$, $R = (R_1, R_2)$ s $R_i \in \{+1, -1\}$ nezávisle s pravděpodobností $1/2$, projekce $y = Rx$.
- **a)** $\mathbb{E}[R_i] = 0$, $\mathbb{E}[R_i^2] = 1$, $\lVert x \rVert_2^2 = 3^2 + 4^2 = 25$.
- **b)** 4 stejně pravděpodobné realizace ($p = 1/4$ každá):
  $$y \in \{+3+4 = 7,\; +3-4 = -1,\; -3+4 = 1,\; -3-4 = -7\}$$
  $$\mathbb{E}[y^2] = \frac{1}{4}(49 + 1 + 1 + 49) = \frac{100}{4} = 25 = \lVert x \rVert_2^2$$
- **c) Průměr vs. JL lemma:** Jediná realizace umí normu brutálně zkreslit ($y^2 = 1$ nebo $49$ místo $25$). Rovnost $\mathbb{E}[y^2] = \lVert x \rVert_2^2$ platí jen v průměru! **Johnsonovo–Lindenstraussovo lemma** říká, že při dostatečné cílové dimenzi $d = O\left(\frac{\ln N}{\varepsilon^2}\right)$ zůstanou *všechny* párové vzdálenosti $N$ bodů s vysokou pravděpodobností v pásmu $(1 \pm \varepsilon)$.

### P3: Nezáporná maticová faktorizace (NMF)
$X = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}$, $W = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$, $H = \begin{pmatrix} 1 & \frac{1}{2} \end{pmatrix}$.
- **a)** $WH = \begin{pmatrix} 2 & 1 \\ 1 & 0{,}5 \end{pmatrix}$, $X - WH = \begin{pmatrix} 2 & 1 \\ 1 & 0{,}5 \end{pmatrix} \implies \lVert X - WH \rVert_F^2 = 2^2 + 1^2 + 1^2 + 0{,}5^2 = 6{,}25$.
- **b)** $W^T W = 2^2 + 1^2 = 5$, $W^T X = \begin{pmatrix} 2 & 1 \end{pmatrix}\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} = \begin{pmatrix} 10 & 5 \end{pmatrix} \implies H_* = \frac{1}{5}\begin{pmatrix} 10 & 5 \end{pmatrix} = \begin{pmatrix} 2 & 1 \end{pmatrix}$ (nezáporné, ok!).
- **c)** $W H_* = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} = X \implies$ nová chyba $= 0$. NMF je lépe interpretovatelná než PCA, protože povoluje jen **nezáporné váhy** (čisté sčítání částí/témat, žádné matoucí odčítání).

### P4: Klasické multidimenzionální škálování (MDS)
Tři body na přímce $x_1 = -1, x_2 = 0, x_3 = 1$. Známe jen párové vzdálenosti.
- **a) Matice čtverců vzdáleností:** $\Delta^{(2)} = \begin{pmatrix} 0 & 1 & 4 \\ 1 & 0 & 1 \\ 4 & 1 & 0 \end{pmatrix}$.
- **b) Centrovací matice ($N=3$):** $J = I - \frac{1}{3}\mathbf{1}\mathbf{1}^T = \frac{1}{3}\begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$.
- **c) Dvojí centrování (Gramova matice):** $B = -\frac{1}{2} J \Delta^{(2)} J = \begin{pmatrix} 1 & 0 & -1 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{pmatrix}$.
- **d) Rekonstrukce:** Pro $x = (-1, 0, 1)^T$ je $xx^T = B$. Matice $B$ má jedno nenulové vlastní číslo $\lambda_1 = 2$ s jednotkovým vektorem $q_1 = \frac{1}{\sqrt{2}}(-1, 0, 1)^T \implies y = q_1\sqrt{\lambda_1} = (-1, 0, 1)^T$ (až na posunutí či zrcadlení $(1, 0, -1)^T$).
- **e) Záporná vlastní čísla:** U obecných ne-euklidovských nepodobností (které nejdou přesně vložit do euklidovského prostoru, např. poruší trojúhelníkovou nerovnost) není $B$ pozitivně semidefinitní $\implies$ objeví se záporná vlastní čísla (ta v klasickém MDS zahodíš).

### P5: Tahák – kterou metodu kdy vybrat

| Scénář z testu | Správná metoda | Proč (1 větou) |
| :--- | :--- | :--- |
| Zachovat co největší celkový rozptyl dat | **PCA** | Hledá ortogonální směry maximální variance. |
| Máme jen matici vzájemných nepodobností | **MDS** | Nepotřebuje souřadnice, rekonstruuje z matice vzdáleností. |
| Data na zakřivené varietě (*Swiss Roll*), cesta podél ní | **Isomap** | Aproximuje geodetické vzdálenosti přes graf sousedů + MDS. |
| Vizualizace a věrné lokální sousednosti bodů | **t-SNE / UMAP** | Chrání blízké sousedy, ne globální vzdálenosti mezi shluky. |
| Zachovat původní názvy a přímou interpretaci příznaků | **Výběr příznaků** | Vybere podmnožinu původních sloupců bez míchání os. |

## ⚠️ 3 chytáky na test (Cv. 7)
1. V $C = \frac{1}{N-1}\tilde{X}^T\tilde{X}$ se dělí $N-1$, ne $N$ (výběrová kovariance).
2. t-SNE a UMAP **nezachovávají globální vzdálenosti** mezi oddělenými shluky ani jejich velikosti.
3. Pro euklidovské vzdálenosti dává klasické MDS stejný výsledek jako PCA centrovaných dat (až na rotaci/zrcadlení).

---

# 🟠 ČÁST 4: CVIČENÍ 8 — ENTROPIE, VZÁJEMNÁ INFORMACE A KOMPRESE

**V 1 větě:** Entropie = průměrné překvapení v bitech ($\log_2$). Funguje i na text a kategorie (na rozdíl od rozptylu a korelace).

## 3 bezpodmínečné pravdy
1. **Čím menší pravděpodobnost $p$, tím větší překvapení:** $\iota(p) = -\log_2 p$. Entropie $H(X) = -\sum p(x)\log_2 p(x)$ = průměrné překvapení ($0 \le H(X) \le \log_2 m$).
2. **Řetízkové pravidlo & MI:** $H(X, Y) = H(X) + H(Y \mid X)$; $I(X; Y) = H(Y) - H(Y \mid X)$ = o kolik znalost $X$ v průměru sníží nejistotu o $Y$.
3. **KL-divergence = daň za špatný model:** $D_{\text{KL}}(P \parallel Q) = H_\times(P, Q) - H(P) \ge 0$ (není metrika — není symetrická!).

## Vstupní data (100 e-mailů, základ $\log_2$)
- $Y = 1$ spam, $X = 1$ odkaz, $Z = 1$ příloha:
  - $(X, Y)$: $(1,1)=30,\; (0,1)=10,\; (1,0)=10,\; (0,0)=50$. Marginály: $p_Y(1)=0{,}4,\; p_Y(0)=0{,}6$; $p_X(1)=0{,}4,\; p_X(0)=0{,}6$.
  - $(Z, Y)$: $(1,1)=20,\; (0,1)=20,\; (1,0)=30,\; (0,0)=30$. Marginály: $p_Z(1)=0{,}5,\; p_Z(0)=0{,}5$.

## Příklady & ověřené výsledky

### P1: Vlastní informace a Shannonova entropie
- **a) Marginály:** $p_X = (0{,}6;\; 0{,}4)$, $p_Y = (0{,}6;\; 0{,}4)$, $p_Z = (0{,}5;\; 0{,}5)$.
- **b) Vlastní informace $Y$:** $\iota(Y=1) = -\log_2(0{,}4) \approx 1{,}3219$ bitu; $\iota(Y=0) = -\log_2(0{,}6) \approx 0{,}7370$ bitu. Vzácnější výsledek ($Y=1$) přináší víc informace.
- **c) Entropie:** $H(Y) = H(X) = -0{,}4\log_2 0{,}4 - 0{,}6\log_2 0{,}6 \approx 0{,}9710$ bitu; $H(Z) = 1{,}0000$ bit.
- **d) Limity binární veličiny:** Maximum je $1$ bit (rovnoměrné $50/50$). Kdyby vše bylo spam, je to jistota $\implies H(Y) = 0$ bitů.

### P2: Entropie vs. rozptyl ($Y' = 10Y$)
- **a)** $H(Y') = H(Y) \approx 0{,}9710$ bitu (entropie vidí jen pravděpodobnosti, přeznačení hodnot ji nezmění).
- **b)** $\operatorname{Var}(Y) = 0{,}4 \cdot 0{,}6 = 0{,}24$; $\operatorname{Var}(10Y) = 10^2 \cdot \operatorname{Var}(Y) = 24$.
- **c) Rozdíl:** Rozptyl závisí na číselném měřítku hodnot, entropie jen na pravděpodobnostech.

### P3: Sdružená a podmíněná entropie ($X, Y$)
- **a) Sdružené rozdělení:** $p(1,1)=0{,}3,\; p(0,1)=0{,}1,\; p(1,0)=0{,}1,\; p(0,0)=0{,}5$.
- **b) Podmíněné pravděpodobnosti:**
  - Při $X = 1$ (40 mailů): $p(Y=1 \mid X=1) = \frac{30}{40} = 0{,}75$, $p(Y=0 \mid X=1) = 0{,}25$.
  - Při $X = 0$ (60 mailů): $p(Y=1 \mid X=0) = \frac{10}{60} = \frac{1}{6}$, $p(Y=0 \mid X=0) = \frac{5}{6}$.
- **c)** $H(Y \mid X=1) = h(0{,}75) \approx 0{,}8113$ bitu; $H(Y \mid X=0) = h(1/6) \approx 0{,}6500$ bitu.
- **d) Průměrná podmíněná entropie:**
  $$H(Y \mid X) = 0{,}4 \cdot 0{,}8113 + 0{,}6 \cdot 0{,}6500 \approx 0{,}7145\text{ bitu}$$
- **e) Sdružená entropie & řetízkové pravidlo:**
  $$H(X, Y) = -(0{,}3\log_2 0{,}3 + 0{,}1\log_2 0{,}1 + 0{,}1\log_2 0{,}1 + 0{,}5\log_2 0{,}5) \approx 1{,}6855\text{ bitu}$$
  Kontrola: $H(X) + H(Y \mid X) = 0{,}9710 + 0{,}7145 = 1{,}6855 = H(X, Y)$.
- **f)** $H(X \mid Y) = H(X, Y) - H(Y) = 1{,}6855 - 0{,}9710 \approx 0{,}7145$ bitu.

### P4: MI, NMI a výběr příznaků
*(Vzorec ze skript: $\operatorname{NMI}(X, Y) = \frac{2 I(X; Y)}{H(X) + H(Y)}$.)*
- **a) Atribut $X$ (odkaz):** $I(X; Y) = H(Y) - H(Y \mid X) = 0{,}9710 - 0{,}7145 \approx 0{,}2564$ bitu; $\operatorname{NMI}(X, Y) = \frac{2 \cdot 0{,}2564}{0{,}9710 + 0{,}9710} \approx 0{,}2641$.
- **b) – c) Atribut $Z$ (příloha):** Při $Z=1$ i $Z=0$ je rozdělení spamu pořád $40/60$ $\implies H(Y \mid Z=1) = H(Y \mid Z=0) = H(Y \mid Z) \approx 0{,}9710 \implies I(Z; Y) = 0$, $\operatorname{NMI}(Z, Y) = 0$ (nezávislé!).
- **d) Závěr:** $X$ je mnohem užitečnější. Vyšší entropie atributu ($H(Z) = 1 > H(X)$) **není** záruka užitečnosti (může to být čistý šum bez vazby na $Y$).

### P5: Vzájemná informace vs. korelace (délka $W \in \{-1, 0, 1\}$)
Data: $W=-1$ ($30\times$ ne-spam), $W=0$ ($40\times$ spam), $W=+1$ ($30\times$ ne-spam).
- **a) Korelace:** $\mathbb{E}[W] = 0$, $\mathbb{E}[WY] = 0 \implies \operatorname{Cov}(W, Y) = 0 \implies r = 0$ (nulová lineární korelace!).
- **b) – c) MI & NMI:** Ze znalosti $W$ poznáš $Y$ na 100 % $\implies H(Y \mid W) = 0 \implies I(W; Y) = H(Y) \approx 0{,}9710$ bitu.
  $H(W) = -(0{,}3\log_2 0{,}3 + 0{,}4\log_2 0{,}4 + 0{,}3\log_2 0{,}3) \approx 1{,}5710$ bitu $\implies \operatorname{NMI}(W, Y) = \frac{2 \cdot 0{,}9710}{1{,}5710 + 0{,}9710} \approx 0{,}7640$.
- **d) Proč $\operatorname{NMI} < 1$?** Z $W$ sice jednoznačně určíš $Y$, ale **z $Y$ neurčíš $W$** (když není spam, nevíš, zda je krátký $-1$, nebo dlouhý $+1$; $H(W) > H(Y)$).

### P6: Křížová entropie & KL-divergence
Skutečné rozdělení $P = (0{,}6;\; 0{,}4)$ pro $(Y=0, Y=1)$.
- **a) – b) Modely bez atributů:**
  - $Q_1 = (0{,}5;\; 0{,}5)$: $H_\times(P, Q_1) = 1{,}0000$ bit; $D_{\text{KL}}(P \parallel Q_1) = 1{,}0000 - 0{,}9710 \approx 0{,}0290$ bitu.
  - $Q_2 = (0{,}8;\; 0{,}2)$: $H_\times(P, Q_2) = -(0{,}6\log_2 0{,}8 + 0{,}4\log_2 0{,}2) \approx 1{,}1219$ bitu; $D_{\text{KL}}(P \parallel Q_2) = 1{,}1219 - 0{,}9710 \approx 0{,}1510$ bitu $\implies$ **$Q_1$ je lepší**.
- **c)** Pro $Q = P$: $H_\times(P, P) = H(P) \approx 0{,}9710$ bitu, $D_{\text{KL}}(P \parallel P) = 0$.
- **d) Model využívající $X$:** Průměrná logaritmická ztráta je $H(Y \mid X) \approx 0{,}7145$ bitu. Rozdíl oproti $Q = P$ je $H(Y) - H(Y \mid X) = I(X; Y) \approx 0{,}2564$ bitu (MI = přesná úspora log-ztráty!).

### P7: Huffmanovo kódování dvojic $(X, Y)$
Symboly: $a=(0,0): 0{,}5$, $b=(1,1): 0{,}3$, $c=(1,0): 0{,}1$, $d=(0,1): 0{,}1$.
- **a)** Pevná délka pro 4 symboly: $\lceil \log_2 4 \rceil = 2$ bity.
- **b) Dolní mez:** $H(X, Y) \approx 1{,}6855$ bitu.
- **c) Huffmanův strom:** spoj $c(0{,}1)+d(0{,}1)=0{,}2 \to$ spoj $0{,}2+b(0{,}3)=0{,}5 \to$ spoj $0{,}5+a(0{,}5)=1{,}0$.
  Kódy: $a \to 0$ (1 bit), $b \to 10$ (2 bity), $c \to 110$ (3 bity), $d \to 111$ (3 bity).
- **d) Průměrná délka & meze:** $L = 0{,}5\cdot 1 + 0{,}3\cdot 2 + 0{,}1\cdot 3 + 0{,}1\cdot 3 = 1{,}70$ bitu. Platí $H(X, Y) \le L < H(X, Y) + 1$ ($1{,}6855 \le 1{,}70 < 2{,}6855$).
- **e) Úspora pro 100 dvojic:** $100 \cdot (2 - 1{,}70) = 30$ bitů = **$15\%$**.

### P8: Rezervní příklad – NMI při shlukování
Tabulka $(C, Y)$ má čísla $10, 30$ (spam) a $50, 10$ (ne-spam).
- **a)** Je to totožná tabulka jako $(X, Y)$ z P3–P4, jen $C_1 \leftrightarrow X=0$ a $C_2 \leftrightarrow X=1 \implies \operatorname{NMI}(C, Y) = \operatorname{NMI}(X, Y) \approx 0{,}2641$ bez přepočtu.
- **b)** Záměna názvů shluků $C_1 \leftrightarrow C_2$ hodnotu NMI **vůbec nezmění** (záleží jen na sdružených četnostech).

## ⚠️ 3 chytáky na test (Cv. 8)
1. Nulová korelace $r = 0$ neznamená nezávislost — korelace vidí jen přímku, MI chytí i symetrickou/nelineární vazbu (P5).
2. $\operatorname{NMI} = 1$ vyžaduje **oboustrannou** jednoznačnost ($X \leftrightarrow Y$), nestačí jen $X \to Y$.
3. Znalost $X$ snižuje nejistotu $H(Y \mid X) \le H(Y)$ jen **v průměru** — pro konkrétní hodnotu $x$ může $H(Y \mid X=x)$ být i větší než $H(Y)$.
