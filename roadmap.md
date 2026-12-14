# MPI – Roadmapa a tracking znalostí

**Legenda:** `⬜` Nezačato · `🔴` Neumím (priorita) · `🟡` Zhruba (procvičit) · `🟢` Umím na test

> Rozcestník materiálů: [prednasky_cvika/INDEX.md](prednasky_cvika/INDEX.md) · Starší audit Cv. 1–4: [vynechana_temata.md](vynechana_temata.md)
>
> **Pravidlo aktualizace:** Po každém prozkoušení tématu a potvrzení znalosti se odpovídající položky + Dashboard + Log pokroku automaticky aktualizují zde (trvale uloženo v [AGENTS.md](AGENTS.md)).

---

## 🔥 Aktuální fokus
1. **Priorita 🔴 (od základů):** Kap. 6 (Prokletí dimenzionality) a Kap. 7 (Redukce dimenze) — vysvětlit z prvních principů (~15 min / kap.).
2. **Priorita 🟡 (oprava pastí):** Kap. 1 ($\sup/\inf$, $D_n$, $\mathbb{Z}_n$, matice), Kap. 5 ($\operatorname{cl}/\partial$).
3. **Dotažení cvičení:** Kap. 3, 4, 8, 9 (základy už sedí).

---

## 📊 Dashboard (Kapitoly 1–9)

| Kap. | Téma | Stav | Teorie | Cvičení | Materiály |
| :-: | :--- | :-: | :-: | :-: | :--- |
| 1 | Algebry a uspořádané množiny | 🟡 | 1/5 | 1/8 | [Přednáška](prednasky_cvika/md/01_algebry_usporadane_mnoziny.md) · [Cvičení](prednasky_cvika/md/cv01.md) |
| 2 | FCA, uzávěry a asociační pravidla | 🟡 | 2/4 | 3/5 | [Přednáška](prednasky_cvika/md/02_fca_asociacni_pravidla.md) · [Cvičení](prednasky_cvika/md/cv02.md) |
| 3 | Fuzzy množiny a Rough sets | 🟡 | 1/4 | 0/4 | [Přednáška](prednasky_cvika/md/03_fuzzy_rough_sets.md) · [Cvičení](prednasky_cvika/md/cv03.md) |
| 4 | Metriky, ultrametriky a podobnost | 🟡 | 0/4 | 0/5 | [Přednáška](prednasky_cvika/md/04_metriky_podobnost.md) · [Cvičení](prednasky_cvika/md/cv04.md) |
| 5 | Metrické a topologické prostory | 🟡 | 0/4 | 0/5 | [Přednáška](prednasky_cvika/md/05_metricke_topologicke_prostory.md) · [Cvičení](prednasky_cvika/md/cv05.md) |
| 6 | Prokletí dimenzionality | 🔴 | 0/4 | 0/4 | [Přednáška](prednasky_cvika/md/06_prokleti_dimenzionality.md) · [Cvičení](prednasky_cvika/md/cv06.md) |
| 7 | Metody redukce dimenze | 🔴 | 0/5 | 0/8 | [Přednáška](prednasky_cvika/md/07_redukce_dimenze.md) · [Cvičení](prednasky_cvika/md/cv07.md) |
| 8 | Entropie a vzájemná informace | 🟡 | 0/5 | 0/8 | [Přednáška](prednasky_cvika/md/08_entropie_vzajemna_informace.md) · [Cvičení](prednasky_cvika/md/cv08.md) |
| 9 | Shlukování a jeho kvalita | 🟡 | 0/5 | 0/4 | [Přednáška](prednasky_cvika/md/09_shlukovani.md) · [Cvičení](prednasky_cvika/md/cv09.md) |

---

## Kapitola 1: Algebry a uspořádané množiny
> [Přednáška 1](prednasky_cvika/md/01_algebry_usporadane_mnoziny.md) · [Cvičení 1](prednasky_cvika/md/cv01.md) · Mezery z minula viz [vynechana_temata.md](vynechana_temata.md) (poset z hran $\rho$, $\mathbb{Z}_4/\mathbb{Z}_5$, maticový okruh).

**Teorie**
- [ ] ⬜ Relace, ekvivalence, kongruence, faktorová množina, homomorfismus/izomorfismus
- [x] 🟢 Vlastnosti binárních operací (uzavřenost, asociativita, komutativita, neutrální/agresivní/inverzní prvek, distributivita)
- [ ] 🟡 Poset, závory, $\inf$/$\sup$, Hasseův diagram, svaz a jeho typy (úplný, ohraničený, distributivní, modulární, komplementární)
- [ ] 🔴 Booleova algebra, atomy a princip duality
- [ ] 🔴 Hierarchie algeber (grupoid → pologrupa → monoid → grupa → okruh → obor integrity → těleso) a vektorový prostor

**Cvičení**
- [ ] ⬜ Příklad 1: Poset dělitelů $D_{36}$
- [ ] 🟡 Příklad 2: Poset $M$ z hran $\rho$ (Hasseův diagram, závory, test svazu)
- [ ] 🔴 Příklad 3: Hasseovy diagramy a vlastnosti různých svazů ($D_{30}$, $(\mathbb{N}\setminus\{0\}, \mid)$ aj.)
- [x] 🟢 Příklad 4: Vlastnosti binární operace $*$ na $\mathbb{Z}$
- [ ] 🔴 Příklad 5: Určení algebraické struktury (včetně $M_{2\times 2}(\mathbb{R})$ a dělitelů nuly)
- [ ] 🔴 Příklad 6: Cayleyho tabulky ($M_1 = \{1, i, -1, -i\}$, $\mathbb{Z}_4$, $\mathbb{Z}_5$, agresivní prvek)
- [ ] ⬜ Příklad 7: Cayleyho tabulka násobení v $\mathbb{Z}_8^*$
- [ ] 🟡 Příklad 8: Galoisovo těleso $\mathrm{GF}(2)$

---

## Kapitola 2: FCA, uzávěry a asociační pravidla
> [Přednáška 2](prednasky_cvika/md/02_fca_asociacni_pravidla.md) · [Cvičení 2](prednasky_cvika/md/cv02.md) · Mezery z minula viz [vynechana_temata.md](vynechana_temata.md) (uzávěrové systémy $C_1$–$C_3$, intenty v Rymon tree).

**Teorie**
- [x] 🟢 Formální kontext $K=(G,M,I)$, derivační operátory $(\cdot)^\uparrow$ a $(\cdot)^\downarrow$, Galoisova konexe
- [x] 🟢 Uzávěrový operátor $\operatorname{cl}$, uzávěrový systém a dualita
- [ ] ⬜ Formální koncept (extent, intent), konceptuální svaz a Základní věta konceptuálních svazů
- [ ] 🟡 Asociační pravidla (support, confidence, lift), Apriori, Rymon tree a vazba na FCA

**Cvičení**
- [x] 🟢 Příklad 1: Test uzávěrových systémů $\mathcal{C}_1, \mathcal{C}_2, \mathcal{C}_3$ a výpočet $\operatorname{cl}_C(Y)$
- [x] 🟢 Příklad 2: Formální kontext nákupních košíků ($(\cdot)^\uparrow$, $(\cdot)^\downarrow$, uzavřenost)
- [ ] ⬜ Příklad 3: Nalezení všech formálních konceptů a vlastnosti konceptuálního svazu ($N_5, M_3$)
- [x] 🟢 Příklad 4: Výpočet support, confidence a lift pro asociační pravidla
- [ ] ⬜ Příklad 5: Apriori, Rymon tree (pruning, intenty) a pravidla při $\mu \ge 0{,}4$

---

## Kapitola 3: Fuzzy množiny a Rough sets
> [Přednáška 3](prednasky_cvika/md/03_fuzzy_rough_sets.md) · [Cvičení 3](prednasky_cvika/md/cv03.md) · Mezery z minula viz [vynechana_temata.md](vynechana_temata.md) (algoritmus QuickReduct krok za krokem).

**Teorie**
- [ ] ⬜ Fuzzy množina $\mu_A(x)$, charakteristiky (jádro, nosič, výška), $\alpha$-řez, Zadehův princip extenze
- [ ] 🟡 Fuzzy operace (Zadehovy min/max, součinové, Łukasiewiczovy t-normy a t-konormy)
- [x] 🟢 Informační a rozhodovací systém, relace nerozlišitelnosti, dolní/horní aproximace ($\underline{B}(X), \overline{B}(X)$), hraniční oblast, přesnost a hrubost
- [ ] ⬜ Pozitivní oblast $\operatorname{POS}_B(D)$, míra závislosti $\gamma_B(D)$, redukt a jádro (matice/funkce rozlišitelnosti, QuickReduct)

**Cvičení**
- [ ] ⬜ Příklad 1: Diskrétní fuzzy množiny $A, B$, operace (Zadeh, součinová) a $\alpha$-řez
- [ ] ⬜ Příklad 2: Spojitá fuzzy množina (teplota), $\alpha$-řez a Zadehův princip extenze
- [ ] ⬜ Příklad 3: Rozhodovací systém – relace nerozlišitelnosti, dolní/horní aproximace, přesnost a hrubost
- [ ] ⬜ Příklad 4: Pozitivní oblast, redukty přes matici/funkci rozlišitelnosti a algoritmus QuickReduct

---

## Kapitola 4: Metriky, ultrametriky a míry podobnosti
> [Přednáška 4](prednasky_cvika/md/04_metriky_podobnost.md) · [Cvičení 4](prednasky_cvika/md/cv04.md) · Mezery z minula viz [vynechana_temata.md](vynechana_temata.md) (pseudometrika, geodetická vzdálenost, RBF přepočet).

**Teorie**
- [ ] 🟡 Axiomy metriky, pseudometrika, ultrametrika (silná trojúhelníková nerovnost, rovnoramenné trojúhelníky)
- [ ] ⬜ Vzdálenosti na vektorech ($L_1, L_2, L_p, L_\infty$), v grafech (geodetická) a na slovech (Hammingova, Levenshteinova, LCS)
- [ ] 🟡 Míry podobnosti a nepodobnosti (kosinová, Pearsonova korelace, Jaccardův index, Růžičkova, Sørensen–Diceova)
- [ ] ⬜ Převody mezi podobností $s$ a vzdáleností $d$ ($1-s$, $\sqrt{1-s}$, $1/(1+d)$, RBF $\exp(-d^2/(2\sigma^2))$)

**Cvičení**
- [ ] ⬜ Příklad 1: Výpočet vzdáleností pro body v $\mathbb{R}^2$ ($L_1, L_2, L_\infty$)
- [ ] ⬜ Příklad 2: Vzdálenosti mezi slovy $u = \text{KARTA}$, $v = \text{KRAVA}$ (Hamming, Levenshtein, LCS)
- [ ] ⬜ Příklad 3: Množinové podobnosti na $A, B$ (Jaccard, Sørensen–Dice, symetrická diference)
- [ ] ⬜ Příklad 4: Ověření axiomů metriky, pseudometriky a ultrametriky pro zadaná $d$
- [ ] ⬜ Příklad 5: Převody mezi podobností a vzdáleností (včetně Gaussova RBF jádra)

---

## Kapitola 5: Metrické a topologické prostory
> [Přednáška 5](prednasky_cvika/md/05_metricke_topologicke_prostory.md) · [Cvičení 5](prednasky_cvika/md/cv05.md)

**Teorie**
- [ ] ⬜ Otevřená/uzavřená koule, sféra, topologický prostor, otevřená/uzavřená/obojetná množina, báze topologie
- [ ] 🟡 Vnitřek ($\operatorname{int}$), uzávěr ($\operatorname{cl}$), hranice ($\partial$), hromadný a izolovaný bod, souvislost prostoru
- [ ] 🟡 Indukovaná metrická topologie, oddělovací axiomy $T_0, T_1, T_2$ a metrizovatelnost
- [ ] ⬜ Pawlakova topologie (rough sets) a spojité zobrazení mezi topologickými prostory

**Cvičení**
- [ ] ⬜ Příklad 1: Eukleidovský prostor $(\mathbb{R}, d_2)$ – $\operatorname{int}, \operatorname{cl}, \partial$, hromadné a izolované body
- [ ] ⬜ Příklad 2: Konečný topologický prostor na $X = \{a, b, c, d\}$ (báze, uzavřené množiny, uzávěr)
- [ ] ⬜ Příklad 3: Pawlakova topologie ($\underline{R}, \overline{R}, \operatorname{BN}_R$ na rozkladu $U$)
- [ ] ⬜ Příklad 4: Test oddělovacích axiomů $T_0, T_1, T_2$ a metrizovatelnosti
- [ ] ⬜ Příklad 5: Ověření spojitosti zobrazení $f : (X, \tau_X) \to (Y, \tau_Y)$

---

## Kapitola 6: Dimenze, prokletí dimenzionality a geometrie vysokých rozměrů
> [Přednáška 6](prednasky_cvika/md/06_prokleti_dimenzionality.md) · [Cvičení 6](prednasky_cvika/md/cv06.md)

**Teorie**
- [ ] 🔴 Eulerova gama funkce $\Gamma(z)$, objem $D$-dimenzionální koule $V_D(r)$ a hyperkrychle, limitní chování pro $D \to \infty$
- [ ] ⬜ Koncentrace objemu u povrchu (tenká slupka) a prázdné rohy hyperkrychle
- [ ] ⬜ Koncentrace normy (shell phenomenon) a kvazi-ortogonalita náhodných vektorů
- [ ] 🔴 Koncentrace vzdáleností ($d_{\max}/d_{\min} \to 1$) a dopady na kNN / vzorkování prostoru

**Cvičení**
- [ ] ⬜ Příklad 1: Objem $D$-koule, gama funkce a podíl objemu ve vrstvě u povrchu
- [ ] ⬜ Příklad 2: Norma vektoru v $\mathbb{R}^5$ a normalizace
- [ ] ⬜ Příklad 3: Koncentrace normy (shell phenomenon) a kosinová podobnost při $D \to \infty$
- [ ] ⬜ Příklad 4: Řídkost prostoru a exponenciální růst počtu buněk při $D = 20$

---

## Kapitola 7: Metody redukce dimenze
> [Přednáška 7](prednasky_cvika/md/07_redukce_dimenze.md) · [Cvičení 7](prednasky_cvika/md/cv07.md)

**Teorie**
- [ ] ⬜ Spektrální rozklad, SVD ($X = U\Sigma V^T$), Gramovy matice $XX^T$ a $X^T X$, Eckartova–Youngova věta
- [ ] 🔴 PCA: centrování, kovarianční matice, hlavní komponenty a vysvětlený podíl rozptylu
- [ ] ⬜ Náhodné projekce a Johnsonovo–Lindenstraussovo lemma
- [ ] ⬜ Nezáporná maticová faktorizace (NMF) a klasické/metrické/nemetrické MDS (dvojí centrování)
- [ ] 🔴 Nelineární metody: geodetická vzdálenost (Isomap), t-SNE (pravděpodobnosti sousedství), UMAP (vážený graf)

**Cvičení**
- [ ] ⬜ Příklad 1: Centrování datové matice $X$, výběrová kovarianční matice a její spektrální rozklad
- [ ] ⬜ Příklad 2: Náhodná projekce $\mathbf{R}\mathbf{x}$ a zachování normy ve střední hodnotě
- [ ] ⬜ Příklad 3: Ověření a interpretace rozkladu NMF $\mathbf{X} \approx \mathbf{W}\mathbf{H}$
- [ ] ⬜ Příklad 4: PCA – projekce na 1. hlavní komponentu a výpočet vysvětleného rozptylu
- [ ] ⬜ Příklad 5: Klasické MDS z Gramovy matice / dvojí centrování
- [ ] ⬜ Příklad 6: MDS a vzdálenosti na 5 objektech v rovině
- [ ] ⬜ Příklad 7: t-SNE a UMAP – přechod ze vzdáleností na podobnosti sousedství
- [ ] ⬜ Příklad 8: Výběr vhodné metody redukce dimenze pro aplikační scénáře

---

## Kapitola 8: Entropie a vzájemná informace
> [Přednáška 8](prednasky_cvika/md/08_entropie_vzajemna_informace.md) · [Cvičení 8](prednasky_cvika/md/cv08.md)

**Teorie**
- [ ] 🟡 Vlastní informace $\iota(p) = -\log_2 p$ a Shannonova entropie $H(X)$ (meze, binární entropie $h(p)$, nezávislost na škále)
- [ ] ⬜ Sdružená entropie $H(X,Y)$, podmíněná entropie $H(Y \mid X)$ a řetízkové pravidlo
- [ ] 🔴 Křížová entropie $H(P, Q)$ a Kullbackova–Leiblerova divergence $D_{\mathrm{KL}}(P \parallel Q)$ (asymetrie, Gibbsova nerovnost)
- [ ] ⬜ Vzájemná informace $I(X;Y)$, informační zisk (IG) a normalizovaná vzájemná informace ($\mathrm{NMI}$)
- [ ] ⬜ Bezztrátová komprese: Shannonova věta pro délku kódu a Huffmanovo kódování

**Cvičení**
- [ ] ⬜ Příklad 1: Marginální pravděpodobnosti, vlastní informace a $H(X), H(Y), H(Z)$
- [ ] ⬜ Příklad 2: Chování entropie vs. rozptylu při škálování $Y' = 10Y$
- [ ] ⬜ Příklad 3: Sdružené/podmíněné rozdělení, $H(Y \mid X)$, $H(X,Y)$ a ověření řetízkového pravidla
- [ ] ⬜ Příklad 4: MI, NMI a výběr nejlepšího příznaku ($X$ vs. $Z$)
- [ ] ⬜ Příklad 5: Vzájemná informace vs. Pearsonova korelace (nelineární závislost $W$)
- [ ] ⬜ Příklad 6: Křížová entropie a KL-divergence pro modely bez atributů
- [ ] ⬜ Příklad 7: Konstrukce Huffmanova kódu pro dvojice $(X,Y)$ a srovnání s $H(X,Y)$
- [ ] ⬜ Příklad 8: Hodnocení shlukování pomocí NMI

---

## Kapitola 9: Matematické základy shlukování a kvalita shlukování
> [Přednáška 9](prednasky_cvika/md/09_shlukovani.md) · [Cvičení 9](prednasky_cvika/md/cv09.md)

**Teorie**
- [ ] 🟡 Rozdělovací metody: $k$-means (Lloydův algoritmus, účelová funkce SSE) a $k$-medoids (PAM)
- [ ] 🟡 Hierarchické shlukování: single, complete, average linkage, dendrogram a vazba na ultrametriku
- [ ] ⬜ Fuzzy $c$-means a pravděpodobnostní shlukování (EM algoritmus pro GMM)
- [ ] 🔴 Hustotní a grafové metody: DBSCAN (jádrový/hraniční/šumový bod) a spektrální shlukování (Laplacián grafu)
- [ ] ⬜ Validace shlukování: interní indexy (Silhouette, Davies–Bouldin, Dunn) a externí indexy (RI, ARI, NMI, FM)

**Cvičení**
- [ ] ⬜ Příklad 1: Hierarchické aglomerativní shlukování (Manhattanova & Čebyševova vzdálenost, single & complete linkage)
- [ ] ⬜ Příklad 2: Určení použité metody a metriky ze zadaných dendrogramů
- [ ] ⬜ Příklad 3: Krokování $k$-means a $k$-medoids ($K=2$, vliv inicializace)
- [ ] ⬜ Příklad 4: DBSCAN (klasifikace bodů a shluky pro Manhattanovu vzdálenost)

---

## ⚠️ Log slabin a častých pastí

| Kap. | Past / Chyba | Jak se jí vyhnout | Stav |
| :-: | :--- | :--- | :-: |
| 1 | Supremum $\sup(B)$ zapsané jako dva prvky ($d,e$) | Supremum = **nejmenší** horní závora (vždy max 1 prvek); dva neporovnatelné minimální $\implies \sup$ neexistuje | 🔴 |
| 1 | Zaměnění svazu a ohraničenosti („nemá největší prvek $\implies$ není svaz“) | Svaz vyžaduje $\inf/\sup$ jen pro každou **dvojici**; největší prvek vyžaduje až **ohraničený / úplný** svaz | 🔴 |
| 1 | Obrácená komplementarita $D_{12}$ vs. $D_{30}$ | $D_n$ je Booleova $\iff n$ bezčtvercové ($30=2\cdot3\cdot5$ ano; $12=2^2\cdot3$ ne, $2$ nemá komplement) | 🔴 |
| 1 | Matice $M_{2\times2}(\mathbb{R})$ komutativní, $\mathbb{Z}_4$ vs. $\mathbb{Z}_5$, $|\mathrm{GF}(2)^3|=3$ | $AB \neq BA$ + dělitelé nuly; $\mathbb{Z}_n$ těleso $\iff n$ prvočíslo; dimenze $=3$, počet vektorů $=2^3=8$ | 🔴 |
| 2 | Uzávěrový systém $C$: průnik musí zůstat v $C$, ne jen v $X$ | Vždy zkontroluj $Y \cap Z \in C$ (např. $\{1,2\}\cap\{1,3\}=\{1\}\notin C \implies$ není uzávěrový systém) | 🟢 |
| 4 | Ultrametrika zapsána s ostrým $<$ místo $\le$ | Silná trojúhelníková nerovnost je $d(x,z) \le \max(d(x,y), d(y,z))$ (rovnost je povolena!) | 🟡 |
| 5 | V $\operatorname{cl}((0,2])$ a $\partial(0,2]$ chyběl otevřený krajní bod $0$ | Každé okolí bodu $0$ zasáhne do $(0,2]$ $\implies 0 \in \operatorname{cl}(A) = [0,2]$ a $\partial A = \operatorname{cl}(A)\setminus\operatorname{int}(A) = \{0,2\}$ | 🔴 |
| 5 | Konečná topologie: $\operatorname{int}(A) \not\subseteq A$, $\operatorname{cl}$ bráno z $\tau$ místo $\mathcal{F}$, přehlédnuté $T_0$ a $f^{-1}(V)=\emptyset \in \tau$ | $\operatorname{int}(A)$ = největší z $\tau$ **uvnitř** $A$; $\operatorname{cl}(A)$ = nejmenší z $\mathcal{F}$ **nad** $A$; $T_0 \iff$ všechna $V_x$ různá; u spojitosti kontroluj **vzory** $f^{-1}(V)$ | 🔴 |
| 6 | Poměr $d_{\min}/d_{\max} \to 0$ a neznámé $V_D(1)$ | Ve vysokých dimenzích $V_D(1) \to 0$ a vzdálenosti splývají: $d_{\min}/d_{\max} \to 1$ (ne $0$) | 🔴 |
| 7 | Nejasný cíl PCA a rozdíl oproti t-SNE/UMAP | PCA = lineární projekce maximalizující **rozptyl** (globální); t-SNE/UMAP = nelineární, zachovávají **lokální sousednosti** | 🔴 |
| 8 | Jistá událost $H(X)$ a symetrie $D_{\mathrm{KL}}$ | Jistá událost = žádná nejistota $\implies H(X) = 0$; $D_{\mathrm{KL}}(P\parallel Q) \neq D_{\mathrm{KL}}(Q\parallel P)$ (nesymetrická!) | 🔴 |

---

## ✅ Log pokroku (Wins)
- **2026-12-14:** Kap. 3 Rough sets ($B_*X, B^*X, \operatorname{BN}, \alpha_B$) + lichoběžníková $\mu_A(x)$ **100 % 🟢**!
- **2026-12-14:** Kap. 2 uzávěrový systém $\mathcal{C}$ a výpočet $\operatorname{cl}_{\mathcal{C}}(Y)$ (včetně pasti $\operatorname{cl}_{\mathcal{C}}(\emptyset) = \{1\}$) **100 % 🟢**!
- **2026-12-14:** Kap. 2 mini-test: šipky $(\cdot)^\uparrow, (\cdot)^\downarrow$, uzavřenost a $\operatorname{supp}/\operatorname{conf}/\operatorname{lift}$ (vč. negativní vazby $8/9$) **100 % 🟢**; zbývá doťuknout uzávěrový systém $\mathcal{C}$.
- **2026-12-13:** Dokončen kompletní průlet všech 9 kapitol! Vzorec $H(X)$ pro minci ✅, citlivost $k$-means na outliery ✅, hierarchické shlukování & dendrogram ✅.
- **2026-12-13:** Průlet Kap. 3 & 5: Zadehova fuzzy logika + intuice dolní/horní aproximace **100 % ✅**, $\operatorname{int}(A)$ a $T_2$ ✅.
- **2026-12-13:** Průlet Kap. 2 & 4: support vs. confidence 🟢, kosinová podobnost kolmých vektorů ($0$) 🟢, ultrametrika skoro 🟢 (jen $\le$).
- **2026-12-11:** Kap. 1 Úloha 3 ($a*b=a+b-3 \implies$ Abelovská grupa) **100 % 🟢**; navíc správně horní/dolní závory v posetu a součet v $\mathrm{GF}(2)^3$.
- **2026-12-11:** Vytvořen kompletní tracker `roadmap.md` a všech 18 přednášek + cvičení v čistém Markdownu ([prednasky_cvika/INDEX.md](prednasky_cvika/INDEX.md)).
