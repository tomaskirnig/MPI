# MPI – Přehled přednášek a cvičení

Zpracovaný rozcestník všech 18 PDF ze složky `prednasky_cvika/` do čistého Markdownu s LaTeX vzorci (`md/`). Původní PDF jsou zachována beze změny.

## Přednášky (Kapitoly 1–9)

| Kap. | Téma | Markdown | Zdrojové PDF | Hlavní sekce a pojmy |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Algebry a uspořádané množiny | [01_algebry_usporadane_mnoziny.md](md/01_algebry_usporadane_mnoziny.md) | `MI56-1C.pdf` | Relace, ekvivalence, kongruence, poset, Hasseův diagram, svaz, Booleova algebra, grupy/okruhy/tělesa, vektorový prostor |
| 2 | Formální konceptuální analýza a asociační pravidla | [02_fca_asociacni_pravidla.md](md/02_fca_asociacni_pravidla.md) | `FCA_AR_2.pdf` | Formální kontext, Galoisova konexe $(\uparrow,\downarrow)$, uzávěrový operátor, konceptuální svaz, asociační pravidla, Rymon tree, Apriori |
| 3 | Fuzzy množiny a hrubé množiny (Rough sets) | [03_fuzzy_rough_sets.md](md/03_fuzzy_rough_sets.md) | `FuzzyRS_3.pdf` | Funkce příslušnosti, $\alpha$-řez, Zadehův princip extenze, fuzzy t-normy/t-konormy, dolní/horní aproximace, redukt, jádro, QuickReduct |
| 4 | Metriky, ultrametriky a míry podobnosti | [04_metriky_podobnost.md](md/04_metriky_podobnost.md) | `Metriky_4.pdf` | Axiomy metriky, ultrametrika, $L_p$ metriky, Hammingova/Levenshteinova/LCS vzdálenost, kosinová, Pearsonova, Jaccardova, Růžičkova, Sørensen–Diceova podobnost, převody $s \leftrightarrow d$ |
| 5 | Metrické a topologické prostory | [05_metricke_topologicke_prostory.md](md/05_metricke_topologicke_prostory.md) | `MPaTP_5.pdf` | Otevřená/uzavřená koule a sféra, topologie, báze, metrizovatelnost, vnitřek, uzávěr, hranice, hromadný/izolovaný bod, souvislost, oddělovací axiomy $T_0, T_1, T_2$, Pawlakova topologie, spojitost |
| 6 | Dimenze, prokletí dimenzionality a geometrie vysokých rozměrů | [06_prokleti_dimenzionality.md](md/06_prokleti_dimenzionality.md) | `ProkletiDimenzionality_7.pdf` | Eulerova $\Gamma$ funkce, objem $D$-koule a hyperkrychle, koncentrace objemu u povrchu, koncentrace normy (shell phenomenon), kvazi-ortogonalita, koncentrace vzdáleností |
| 7 | Metody redukce dimenze | [07_redukce_dimenze.md](md/07_redukce_dimenze.md) | `MetodyRedukceDim_7.pdf` | SVD, Gramova matice, Eckartova–Youngova věta, PCA, Johnsonovo–Lindenstraussovo lemma, NMF, klasické/metrické/nemetrické MDS, geodetická vzdálenost, t-SNE, UMAP |
| 8 | Entropie a vzájemná informace | [08_entropie_vzajemna_informace.md](md/08_entropie_vzajemna_informace.md) | `Entropie_8.pdf` | Vlastní informace, Shannonova entropie, sdružená a podmíněná entropie, řetízkové pravidlo, křížová entropie, KL-divergence, MI, NMI, Huffmanovo kódování |
| 9 | Matematické základy shlukování a kvalita shlukování | [09_shlukovani.md](md/09_shlukovani.md) | `Shlukovani_9.pdf` | $k$-means (Lloydův alg.), $k$-medoids, hierarchické shlukování (single/complete/average linkage), dendrogram a ultrametrika, fuzzy $c$-means, EM pro GMM, DBSCAN, spektrální shlukování, interní (Silhouette, DB, Dunn) a externí (RI, ARI, NMI, FM) indexy |

> Pozn.: Soubor `ProkletiDimenzionality_7.pdf` je obsahem **Kapitola 6** (v názvu PDF má `_7`).

---

## Cvičení (1–9)

| Cv. | Kap. | Markdown | Zdrojové PDF | Témata a příklady |
| :-: | :-: | :--- | :--- | :--- |
| 1 | 1 | [cv01.md](md/cv01.md) | `mi_cv1.pdf` | 8 příkladů: kartézský součin, ekvivalence/uspořádání, Hasseův diagram, svaz, vlastnosti binárních operací, grupy/tělesa, vektorové prostory |
| 2 | 2 | [cv02.md](md/cv02.md) | `mi_cv2.pdf` | 5 příkladů: formální kontext, operátory $\uparrow, \downarrow$, uzávěrový operátor $\operatorname{cl}$, konceptuální svaz, podpora/spolehlivost/zdvih, Rymon tree |
| 3 | 3 | [cv03.md](md/cv03.md) | `mi_cv3.pdf` | 4 příklady: diskrétní/spojité fuzzy množiny, $\alpha$-řez, fuzzy operace, princip extenze, dolní/horní aproximace, redukty, jádro, QuickReduct |
| 4 | 4 | [cv04.md](md/cv04.md) | `mi_cv4.pdf` | 5 příkladů: metrika/pseudometrika/ultrametrika, $L_p$, geodetická vzdálenost, Hamming/Levenshtein/LCS, kosinus/Pearson/Jaccard/Sørensen–Dice, převody $s \leftrightarrow d$ |
| 5 | 5 | [cv05.md](md/cv05.md) | `mi_cv5.pdf` | 5 příkladů: koule a uzávěr v $(\mathbb{R}, d_2)$, konečná topologie, Pawlakova topologie, oddělovací axiomy $T_0, T_1, T_2$ a metrizovatelnost, spojité zobrazení |
| 6 | 6 | [cv06.md](md/cv06.md) | `mi_cv6.pdf` | 4 příklady: objem $D$-koule a $\Gamma$, poměr objemu vrstvy u povrchu, koncentrace normy (shell phenomenon), kosinová podobnost a řídkost ve vysokých dimenzích |
| 7 | 7 | [cv07.md](md/cv07.md) | `mi_cv7 (1).pdf` | 8 příkladů: centrování, kovarianční matice, spektrální rozklad a PCA, náhodná projekce, NMF, klasické MDS a dvojí centrování, porovnání metod |
| 8 | 8 | [cv08.md](md/cv08.md) | `mi_cv8.pdf` | 8 příkladů: vlastní informace, $H(X)$, $H(Y)$ vs. rozptyl, $H(X,Y)$, $H(Y \mid X)$, řetízkové pravidlo, MI/NMI/IG, křížová entropie a $D_{\mathrm{KL}}$, Huffmanovo kódování |
| 9 | 9 | [cv09.md](md/cv09.md) | `mi_cv9.pdf` | 4 příklady: hierarchické aglomerativní shlukování (single/complete linkage), určování metody a metriky z dendrogramů, $k$-means a $k$-medoids, DBSCAN |

---

## Rychlý rejstřík pojmů → soubor

| Pojem | Přednáška | Cvičení |
| :--- | :--- | :--- |
| $\alpha$-řez, fuzzy operace, princip extenze | [03_fuzzy_rough_sets.md](md/03_fuzzy_rough_sets.md) | [cv03.md](md/cv03.md) |
| Asociační pravidla, support, confidence, lift, Rymon tree | [02_fca_asociacni_pravidla.md](md/02_fca_asociacni_pravidla.md) | [cv02.md](md/cv02.md) |
| Báze topologie, metrizovatelnost, $T_0, T_1, T_2$, spojitost | [05_metricke_topologicke_prostory.md](md/05_metricke_topologicke_prostory.md) | [cv05.md](md/cv05.md) |
| Booleova algebra, grupa, okruh, těleso, vektorový prostor | [01_algebry_usporadane_mnoziny.md](md/01_algebry_usporadane_mnoziny.md) | [cv01.md](md/cv01.md) |
| DBSCAN, $k$-means, $k$-medoids, GMM / EM, spektrální shlukování | [09_shlukovani.md](md/09_shlukovani.md) | [cv09.md](md/cv09.md) |
| Dendrogram, single/complete linkage, ultrametrika | [09_shlukovani.md](md/09_shlukovani.md), [04_metriky_podobnost.md](md/04_metriky_podobnost.md) | [cv09.md](md/cv09.md), [cv04.md](md/cv04.md) |
| Eckartova–Youngova věta, SVD, Gramova matice | [07_redukce_dimenze.md](md/07_redukce_dimenze.md) | [cv07.md](md/cv07.md) |
| Entropie (Shannonova, sdružená, podmíněná, křížová), KL-divergence | [08_entropie_vzajemna_informace.md](md/08_entropie_vzajemna_informace.md) | [cv08.md](md/cv08.md) |
| Eulerova gama funkce $\Gamma$, objem $D$-koule, koncentrace normy | [06_prokleti_dimenzionality.md](md/06_prokleti_dimenzionality.md) | [cv06.md](md/cv06.md) |
| FCA, derivační operátory $(\uparrow,\downarrow)$, Galoisova konexe, konceptuální svaz | [02_fca_asociacni_pravidla.md](md/02_fca_asociacni_pravidla.md) | [cv02.md](md/cv02.md) |
| Hasseův diagram, poset, svaz, infimum, supremum | [01_algebry_usporadane_mnoziny.md](md/01_algebry_usporadane_mnoziny.md) | [cv01.md](md/cv01.md) |
| Huffmanovo kódování, řetízkové pravidlo, MI, NMI, informační zisk | [08_entropie_vzajemna_informace.md](md/08_entropie_vzajemna_informace.md) | [cv08.md](md/cv08.md), [cv09.md](md/cv09.md) |
| Jaccardův index, kosinová podobnost, Pearson, Růžička, Sørensen–Dice | [04_metriky_podobnost.md](md/04_metriky_podobnost.md) | [cv04.md](md/cv04.md) |
| Johnsonovo–Lindenstraussovo lemma, náhodné projekce, NMF, MDS | [07_redukce_dimenze.md](md/07_redukce_dimenze.md) | [cv07.md](md/cv07.md) |
| $L_p$ metriky, Hammingova, Levenshteinova, LCS, geodetická vzdálenost | [04_metriky_podobnost.md](md/04_metriky_podobnost.md) | [cv04.md](md/cv04.md) |
| Pawlakovy aproximace ($\underline{R}, \overline{R}$), redukt, jádro, QuickReduct | [03_fuzzy_rough_sets.md](md/03_fuzzy_rough_sets.md), [05_metricke_topologicke_prostory.md](md/05_metricke_topologicke_prostory.md) | [cv03.md](md/cv03.md), [cv05.md](md/cv05.md) |
| PCA, t-SNE, UMAP | [07_redukce_dimenze.md](md/07_redukce_dimenze.md) | [cv07.md](md/cv07.md) |
| Validace shlukování (Silhouette, Davies–Bouldin, Dunn, Rand, ARI, FM) | [09_shlukovani.md](md/09_shlukovani.md) | [cv08.md](md/cv08.md) |
| Vnitřek, uzávěr, hranice, hromadný bod, izolovaný bod, souvislost | [05_metricke_topologicke_prostory.md](md/05_metricke_topologicke_prostory.md) | [cv05.md](md/cv05.md) |
