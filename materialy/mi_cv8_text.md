# Matematika pro informatiku – Cvičení 8 (Textové zadání)

Pojmy potřebné pro zvládnutí cvičení:
- Vlastní informace
- Shannonova entropie
- Sdružená a podmíněná entropie
- Řetízkové pravidlo
- Vzájemná informace (MI)
- Normalizovaná vzájemná informace (NMI)
- Křížová entropie
- KL-divergence
- Informační zisk
- Huffmanovo kódování

Ve cvičení budeme pracovat se souborem 100 e-mailových zpráv. Veličina $Y$ označuje spam, $X$ přítomnost odkazu a $Z$ přítomnost přílohy. Hodnota $1$ znamená ano, hodnota $0$ znamená ne. Náhodně vybíráme jednu zprávu rovnoměrně ze souboru. Následující kontingenční tabulky obsahují absolutní četnosti společného výskytu hodnot sledovaných veličin. Řádkové a sloupcové součty představují marginální (okrajové) četnosti. Z těchto tabulek budeme postupně odvozovat empirická pravděpodobnostní rozdělení a počítat jednotlivé informační míry.

| | $X = 1$ | $X = 0$ | Celkem |
| :--- | :---: | :---: | :---: |
| $Y = 1$ | 30 | 10 | 40 |
| $Y = 0$ | 10 | 50 | 60 |
| **Celkem** | 40 | 60 | 100 |

| | $Z = 1$ | $Z = 0$ | Celkem |
| :--- | :---: | :---: | :---: |
| $Y = 1$ | 20 | 20 | 40 |
| $Y = 0$ | 30 | 30 | 60 |
| **Celkem** | 50 | 50 | 100 |

Ve všech příkladech používáme logaritmus o základu $2$. Mezivýsledky nezaokrouhlujte předčasně.

---

## Příklad 1: Vlastní informace a Shannonova entropie
- **a)** Určete marginální pravděpodobnosti veličin $X, Y, Z$.
- **b)** Vypočítejte vlastní informaci obou výsledků veličiny $Y$. Který výsledek přináší více informace?
- **c)** Vypočítejte $H(Y)$, $H(X)$ a $H(Z)$.
- **d)** Jaká je maximální entropie binární veličiny? Jaká by byla $H(Y)$, kdyby všechny zprávy byly spam?

---

## Příklad 2: Entropie a rozptyl
Změníme kódování cílové třídy na $Y' = 10Y$.

- **a)** Určete $H(Y')$.
- **b)** Vypočítejte $\operatorname{Var}(Y)$ a $\operatorname{Var}(Y')$.
- **c)** Vysvětlete rozdíl mezi chováním entropie a rozptylu.

---

## Příklad 3: Sdružená a podmíněná entropie
Využijte tabulku četností veličin $X, Y$.

- **a)** Sestavte sdružené rozdělení včetně marginálních pravděpodobností.
- **b)** Určete podmíněná pravděpodobnostní rozdělení veličiny $Y$ za podmínek $X = 1$ a $X = 0$.
- **c)** Z těchto rozdělení vypočtěte podmíněné entropie $H(Y \mid X = 1)$ a $H(Y \mid X = 0)$.
- **d)** Vypočítejte průměrnou podmíněnou entropii $H(Y \mid X)$.
- **e)** Vypočítejte $H(X, Y)$ přímo ze sdruženého rozdělení a ověřte řetízkové pravidlo.
- **f)** Určete $H(X \mid Y)$ pomocí řetízkového pravidla.

---

## Příklad 4: MI, NMI a výběr příznaků
Porovnejte užitečnost atributů $X$ a $Z$ pro klasifikaci spamu.

- **a)** Z předchozích výsledků určete $I(X; Y)$ a $\operatorname{NMI}(X, Y)$.
- **b)** Určete $H(Y \mid Z = 1)$, $H(Y \mid Z = 0)$ a $H(Y \mid Z)$.
- **c)** Vypočítejte $I(Z; Y)$ a $\operatorname{NMI}(Z, Y)$.
- **d)** Který atribut poskytuje více informace o cílové třídě? Je vyšší entropie atributu zárukou jeho užitečnosti?

---

## Příklad 5: Vzájemná informace a korelace
U stejných zpráv sledujeme kategorizovanou délku $W$. Uvažujme záměrně idealizované četnosti:

| Délka | $W$ | Spam | Není spam |
| :--- | :---: | :---: | :---: |
| Krátká | $-1$ | 0 | 30 |
| Střední | $0$ | 40 | 0 |
| Dlouhá | $1$ | 0 | 30 |

- **a)** Určete $\mathbb{E}[W]$, $\mathbb{E}[WY]$, kovarianci a Pearsonův korelační koeficient.
- **b)** Určete $H(Y \mid W)$ a $I(W; Y)$.
- **c)** Vypočítejte $H(W)$ a $\operatorname{NMI}(W, Y)$.
- **d)** Proč není $\operatorname{NMI}$ rovna jedné, přestože $W$ umožňuje bezchybnou klasifikaci v tomto souboru?

---

## Příklad 6: Křížová entropie a KL-divergence
Dva modely bez využití atributů přiřazují všem zprávám stejné pravděpodobnosti tříd:

| Rozdělení | $Y = 0$ | $Y = 1$ |
| :--- | :---: | :---: |
| $P$ | $0{,}6$ | $0{,}4$ |
| $Q_1$ | $0{,}5$ | $0{,}5$ |
| $Q_2$ | $0{,}8$ | $0{,}2$ |

- **a)** Vypočítejte $H_\times(P, Q_1)$ a $H_\times(P, Q_2)$.
- **b)** S využitím příkladu 1 určete obě KL-divergence a porovnejte modely.
- **c)** Určete křížovou entropii a KL-divergenci pro $Q = P$.
- **d)** Model využívající $X$ přiřazuje zprávám podmíněné pravděpodobnosti z příkladu 3. Určete jeho průměrnou logaritmickou ztrátu a porovnejte ji s modelem $Q = P$. Jak souvisí rozdíl s MI?

---

## Příklad 7: Entropie a Huffmanovo kódování
Chceme uložit dvojici $(X, Y)$ pro každou zprávu. Označme symboly $a = (0, 0)$, $b = (1, 1)$, $c = (1, 0)$ a $d = (0, 1)$.

- **a)** Určete pravděpodobnosti symbolů z příkladu 3 a délku kódu s pevnou délkou.
- **b)** Určete teoretickou dolní mez průměrné délky jednoznačně dekódovatelného binárního kódu.
- **c)** Sestrojte Huffmanův strom a určete kódová slova.
- **d)** Vypočítejte průměrnou délku kódu a ověřte meze pro Huffmanův kód.
- **e)** Kolik bitů a procent ušetříme při kódování 100 dvojic?

---

## Příklad 8: Rezervní příklad: NMI při hodnocení shlukování
Algoritmus rozdělil zprávy do dvou shluků:

| | $C_1$ | $C_2$ |
| :--- | :---: | :---: |
| **Spam** | 10 | 30 |
| **Není spam** | 50 | 10 |

- **a)** Určete $\operatorname{NMI}$ mezi příslušností ke shlukům $C$ a skutečnou třídou $Y$ bez opakování výpočtů z příkladu 4.
- **b)** Změní se $\operatorname{NMI}$ při záměně označení shluků?
