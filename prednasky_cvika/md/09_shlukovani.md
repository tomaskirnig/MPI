# 9 Matematické základy shlukování a kvalita shlukování

> Zdroj: Shlukovani_9.pdf

Shlukování (*clustering*) je sdružování objektů do skupin na základě jejich podobnosti nebo nepodobnosti. Cílem je identifikovat strukturu dat bez předem známých tříd. Výsledek závisí na reprezentaci objektů, zvolené vzdálenosti a představě o tom, co tvoří shluk. U vektorových dat je proto důležitá volba měřítka atributů; ve vysokých dimenzích může rozlišitelnost objektů snižovat koncentrace vzdáleností.

## 9.1 Způsoby shlukování

Nechť $X = \{x_1, \dots, x_n\}$ je množina objektů a $\mathcal{C} = \{C_1, \dots, C_K\}$ systém neprázdných shluků.

- Nepřekrývající se shlukování vytváří rozklad (*partition*), jestliže $C_i \cap C_j = \emptyset$ pro $i \neq j$ a $\bigcup_{i=1}^K C_i = X$. Každý objekt patří právě do jednoho shluku.
- Překrývající se shlukování vytváří pokrytí (*covering*), jestliže $\bigcup_{i=1}^K C_i = X$, přičemž průniky různých shluků mohou být neprázdné.
- Některé metody, například DBSCAN, ponechávají část objektů nezařazenou. Pak $\bigcup_i C_i \subseteq X$ a množina šumu je $X \setminus \bigcup_i C_i$. Nepřekrývající se shluky v tomto případě tvoří rozklad pouze zařazených objektů.

Fuzzy shlukování přiřazuje objektům stupně příslušnosti, pravděpodobnostní shlukování pravděpodobnosti latentní příslušnosti. Ani jedno samo o sobě neurčuje pokrytí množinami; to lze získat například prahováním příslušností.

Podle struktury výsledku rozlišujeme nehierarchické a hierarchické shlukování. Podle principu konstrukce shluků lze rozlišit například rozdělovací metody (k-means, k-medoids), hierarchické metody, metody založené na hustotě (DBSCAN, OPTICS), modelové metody (směsi rozdělení) a grafové metody (spektrální shlukování). Tato hlediska se mohou kombinovat.

## 9.2 Rozdělovací metody

### 9.2.1 k-means

Pro $x_i \in \mathbb{R}^D$ hledáme rozklad do $K$ neprázdných shluků minimalizující součet čtverců vzdáleností od centroidů (WCSS):

$$\min_{\mathcal{C}} J(\mathcal{C}), \qquad J(\mathcal{C}) = \sum_{j=1}^K \sum_{x \in C_j} \|x - c_j\|_2^2, \qquad c_j = \frac{1}{|C_j|} \sum_{x \in C_j} x.$$

Aritmetický průměr je minimizátorem součtu čtverců eukleidovských vzdáleností. Pro libovolný bod $z$ totiž platí

$$\sum_{x \in C} \|x - z\|_2^2 = \sum_{x \in C} \|x - c\|_2^2 + |C| \|z - c\|_2^2.$$

#### Algoritmus k-means (Lloydův algoritmus)

1. Zvolíme $K$ počátečních centroidů.
2. Každý objekt přiřadíme nejbližšímu centroidu (při rovnosti rozhodujeme jednoznačně).
3. Pro každý shluk vypočteme nový centroid jako průměr jeho objektů. Pokud po přiřazení objektů vznikne prázdný shluk, tak za nový centroid lze zvolit objekt, který je nejvíce vzdálen od centroidu svého současného shluku. Algoritmus poté pokračuje dalším přiřazováním objektů.
4. Opakujeme kroky 2 a 3, dokud se přiřazení nemění, případně do dosažení limitu iterací.

Oba základní kroky bez reinicializace nezvyšují WCSS. Výsledek závisí na inicializaci a nemusí být globálně optimální; proto se používá více spuštění. Časová složitost jednoho běhu je $O(tnKD)$, kde $t$ je počet iterací.

#### Poznámka

Pro pevné centroidy tvoří oblasti nejbližších centroidů Voronoiovy buňky $S_j = \{x : \|x - c_j\|_2 \le \|x - c_i\|_2 \ \forall i\}$. Na hranicích se mohou překrývat. Shluky jsou průniky těchto oblastí s daty po vyřešení rovností. k-means proto preferuje kompaktní shluky a obtížně zachycuje nekonvexní tvary.

#### Příklad 9.1

Pro osmibodovou datovou kolekci $X = \{(-1, 1), (1, 1), (0, 0), (0, 2), (3, 0), (3, 2), (4, 0), (4, 2)\}$ zvolíme jako počáteční reprezentanty centroidů body $c_1 = (-1, 1)$ a $c_2 = (1, 1)$. Obrázek 9 pak vizuálně reprezentuje původní a výslednou hodnotu vzdáleností bodů od centroidů (SSE).

[Obr. 9: Průběh algoritmu k-means: inicializace a první iterace. Vlevo (Inicializace) je zobrazeno počáteční přiřazení osmi bodů k centroidům $c_1 = (-1, 1)$ a $c_2 = (1, 1)$, vpravo (První iterace) aktualizované polohy centroidů a nové přiřazení bodů.]

### 9.2.2 k-medoids

Reprezentantem shluku je skutečný objekt (medoid – minimalizuje součet vzdáleností ke všem ostatním objektům shluku), nikoliv průměr. Objekty se přiřazují k nejbližšímu medoidu. Algoritmus PAM vybírá počáteční medoidy a zkouší jejich výměny s ostatními objekty, pokud zmenšují celkovou nepodobnost. Lze použít i manhattanovskou vzdálenost nebo obecnou matici nepodobností. Medoidy bývají méně citlivé na extrémní hodnoty než centroidy. Klasický PAM s předpočítanými vzdálenostmi má při $t$ průchodech výměn časovou složitost řádově $O(n^2 D + K n^2 + t K (n - K)^2)$ a paměťovou složitost $O(n^2)$; rychlejší varianty se liší.

## 9.3 Hierarchické shlukování

Hierarchie shluků je systém neprázdných podmnožin $\mathcal{H} \subseteq 2^X$, obsahující $X$ a všechny jednoprvkové množiny, pro který platí $A, B \in \mathcal{H} \implies A \cap B \in \{\emptyset, A, B\}$. Inkluze určuje částečné uspořádání; každý shluk kromě kořene má jediný bezprostřední nadřazený shluk. Úplnou hierarchii lze zobrazit dendrogramem. **Divizivní** metody postupně dělí velké shluky (například rekurzivním k-means); **aglomerativní** metody postupně slučují menší shluky.

**Aglomerativní algoritmus (HAC):** Začneme $n$ jednoprvkovými shluky a maticí vzdáleností. Vybereme dvojici shluků s nejmenší mezishlukovou nepodobností, sloučíme ji a aktualizujeme nepodobnosti nového shluku od ostatních. Postup opakujeme až do vzniku jediného shluku. Řez dendrogramu určuje výsledný rozklad. Samotný dendrogram však není důkazem přirozené hierarchie v datech.

Jednotlivé varianty HAC se liší způsobem výpočtu nepodobnosti mezi shluky (*linkage*). Pro shluky $C_i, C_j$ a vzdálenost $d$ rozlišujeme následující metody.

**Metody založené na mezishlukových vzdálenostech (obr. 10).**

$$
\begin{aligned}
d_{\mathrm{SL}}(C_i, C_j) &= \min_{x \in C_i, y \in C_j} d(x, y), \\
d_{\mathrm{CL}}(C_i, C_j) &= \max_{x \in C_i, y \in C_j} d(x, y), \\
d_{\mathrm{AL}}(C_i, C_j) &= \frac{1}{|C_i| |C_j|} \sum_{x \in C_i, y \in C_j} d(x, y).
\end{aligned}
$$

Single linkage (metoda nejbližšího souseda) umožňuje nalézt shluky nepravidelných tvarů, ale může vést k řetízkovému efektu. Complete linkage (metoda nejvzdálenějšího souseda) preferuje kompaktní shluky s malým průměrem. Average linkage (metoda průměrné vzdálenosti) využívá všechny mezishlukové dvojice objektů a je méně ovlivněna jednotlivými extrémními vzdálenostmi.

[Obr. 10: Nepodobnost mezi shluky $C_i$ a $C_j$ – nejbližší soused (Single linkage), nejvzdálenější soused (Complete linkage) a průměrná nepodobnost (Average linkage).]

**Metody zohledňující reprezentaci nebo vnitřní strukturu shluků (obr. 11).** **Centroid linkage (Ce)** určuje nepodobnost shluků jako vzdálenost jejich centroidů:

$$d_{\mathrm{Ce}}(C_i, C_j) = d(c_i, c_j).$$

**Wardova metoda (W)** vybírá dvojici shluků, jejichž sloučením dojde k nejmenšímu nárůstu WCSS (*Within-Cluster Sum of Squares*):

$$d_W(C_i, C_j) = \frac{|C_i| |C_j|}{|C_i| + |C_j|} \|c_i - c_j\|_2^2.$$

Označíme-li centroid sjednoceného shluku

$$c_{ij} = \frac{|C_i| c_i + |C_j| c_j}{|C_i| + |C_j|},$$

lze Wardovo kritérium ekvivalentně vyjádřit jako

$$d_W(C_i, C_j) = |C_i| \|c_i - c_{ij}\|_2^2 + |C_j| \|c_j - c_{ij}\|_2^2.$$

Wardova metoda tedy zohledňuje nejen vzdálenost centroidů, ale také velikosti shluků. Preferuje kompaktní shluky a vychází z eukleidovské geometrie.

**Minimum energy linkage (ME)** zohledňuje mezishlukové i vnitroshlukové vzdálenosti:

$$d_{\mathrm{ME}}(C_i, C_j) = \frac{|C_i| |C_j|}{|C_i| + |C_j|} \bigl(2 d_{\mathrm{AL}}(C_i, C_j) - d_{\mathrm{AL}}(C_i, C_i) - d_{\mathrm{AL}}(C_j, C_j)\bigr).$$

Přitom $d_{\mathrm{AL}}(C_i, C_i)$ a $d_{\mathrm{AL}}(C_j, C_j)$ vyjadřují průměrné vnitroshlukové vzdálenosti, počítané přes všechny uspořádané dvojice objektů včetně dvojic objektů se sebou samými.

[Obr. 11: Nepodobnost mezi shluky $C_i$ a $C_j$ – vzdálenost centroidů (Centroid linkage), Wardova metoda (Ward linkage se sjednoceným centroidem $c_{ij}$) a minimum energy linkage. Modře jsou znázorněny mezishlukové vzdálenosti u minimum energy linkage, červeně vnitroshlukové.]

Naivní HAC s prohledáváním matice v každém kroku vyžaduje $O(n^3 + n^2 D)$ času a $O(n^2)$ paměti. Pro single, complete, average a Ward existují implementace s časem $O(n^2 + n^2 D)$; centroid linkage může vyžadovat kubický čas. U rekurzivního k-means je celkový čas součtem nákladů jednotlivých dělení, při binárním dělení, nejvýše $t$ iteracích a hloubce $h$ nejvýše $O(tnDh)$.

### Poznámka 9.1 (Dendrogram a ultrametrika)

Kophenetická vzdálenost dvou objektů je určena výškou jejich prvního společného shluku v dendrogramu. Pokud jsou výšky slučování neklesající a pro různé objekty kladné, indukuje dendrogram ultrametriku

$$d_U(x, z) \le \max\{d_U(x, y), d_U(y, z)\}.$$

Tuto vlastnost zaručují metody single linkage, complete linkage, average linkage, Wardova metoda a standardní minimum energy linkage. U centroid linkage mohou vznikat inverze dendrogramu, a proto kophenetická vzdálenost nemusí být ultrametrikou.

### Příklad 9.2

Pro osmibodovou kolekci $X = \{(-1, 1), (1, 1), (0, 0), (0, 2), (3, 0), (3, 2), (4, 0), (4, 2)\}$ porovnáme dendrogramy single a complete linkage při eukleidovské a manhattanovské vzdálenosti. Změna metriky může změnit pořadí slučování i výšky dendrogramu.

[Obr. 12: Vliv metriky a linkage kritéria na hierarchii osmi bodů. Čtyři dendrogramy zobrazující slučování bodů $x_1$ až $x_8$ pro single euclidean, single manhattan, complete euclidean a complete manhattan.]

## 9.4 Další přístupy ke shlukování

### 9.4.1 Fuzzy c-means

Fuzzy c-means používá stupně příslušnosti $u_{ij} \in [0, 1]$ objektu $x_i$ ke shluku $j$, kde $\sum_j u_{ij} = 1$. Centroidy jsou vážené průměry s vahami $u_{ij}^m$, $m > 1$. Příslušnosti se aktualizují podle vzdáleností od centroidů; vyšší $m$ zpravidla znamená méně ostré přiřazení. Střídavá aktualizace má složitost $O(tnKD)$ při efektivním výpočtu normalizace.

### 9.4.2 Pravděpodobnostní shlukování a EM algoritmus

Na rozdíl od k-means, které přiřazuje objekty ke shlukům na základě vzdálenosti od centroidů, pravděpodobnostní shlukování předpokládá, že data pocházejí ze směsi pravděpodobnostních rozdělení. Nejčastěji se používá směs normálních rozdělení (*Gaussian Mixture Model*, GMM) s hustotou

$$p(x) = \sum_{j=1}^K \pi_j \mathcal{N}(x \mid c_j, \Sigma_j), \qquad \pi_j \ge 0, \qquad \sum_{j=1}^K \pi_j = 1,$$

kde $\pi_j$ je váha $j$-té komponenty, $c_j$ její střed a $\Sigma_j$ kovarianční matice.

Parametry modelu lze odhadnout pomocí iterativního EM algoritmu (*Expectation-Maximization*).

#### Algoritmus EM pro GMM

1. **Inicializace:** Zvolíme počáteční parametry $c_j$, $\Sigma_j$ a $\pi_j$ pro $j = 1, \dots, K$.
2. **E-krok (Expectation):** Vypočítáme pravděpodobnosti příslušnosti objektů ke komponentám:

$$\gamma_{ij} = \frac{\pi_j \mathcal{N}(x_i \mid c_j, \Sigma_j)}{\sum_{\ell=1}^K \pi_\ell \mathcal{N}(x_i \mid c_\ell, \Sigma_\ell)}.$$

3. **M-krok (Maximization):** Aktualizujeme parametry komponent pomocí vah $\gamma_{ij}$. Pro $n_j = \sum_{i=1}^n \gamma_{ij}$ platí

$$\pi_j = \frac{n_j}{n}, \qquad c_j = \frac{\sum_{i=1}^n \gamma_{ij} x_i}{n_j}, \qquad \Sigma_j = \frac{\sum_{i=1}^n \gamma_{ij} (x_i - c_j)(x_i - c_j)^T}{n_j}.$$

4. Opakujeme E-krok a M-krok do konvergence logaritmické věrohodnosti $\ell = \sum_{i=1}^n \log p(x_i)$ nebo do dosažení maximálního počtu iterací.

Výsledkem algoritmu je matice posteriorních pravděpodobností $\Gamma = (\gamma_{ij})$. Ostré rozdělení získáme přiřazením každého objektu ke komponentě s nejvyšší posteriorní pravděpodobností:

$$C_j = \left\{x_i : j = \arg\max_{\ell = 1, \dots, K} \gamma_{i\ell}\right\},$$

přičemž případné rovnosti řešíme jednoznačným výběrem.

#### Poznámka 9.2 (Vztah mezi k-means a EM)

Oba algoritmy střídají přiřazování objektů a aktualizaci parametrů shluků. Zatímco k-means používá ostré přiřazení a aktualizuje pouze centroidy, EM pracuje s pravděpodobnostmi příslušnosti a aktualizuje také váhy a kovarianční matice. Při stejných vahách a stejných sférických kovariančních maticích $\Sigma_j = \sigma^2 I$ odpovídá přiřazení podle nejvyšší posteriorní pravděpodobnosti přiřazení k nejbližšímu centroidu. V limitě $\sigma^2 \to 0$ se za vhodných podmínek pravděpodobnostní přiřazení blíží ostrému přiřazení používanému v k-means.

### 9.4.3 DBSCAN

Pro $\varepsilon > 0$ definujeme okolí $N_\varepsilon(x) = \{y \in X : d(x, y) \le \varepsilon\}$. Jádrový bod má alespoň $\mathrm{MinPts}$ objektů v okolí (včetně sebe). Hraniční bod není jádrový, ale leží v okolí jádrového bodu. Ostatní body jsou šum.

Jádrové body spojíme, pokud jsou od sebe vzdáleny nejvýše $\varepsilon$. Souvislé komponenty tohoto grafu tvoří jádra shluků; k nim přidáme hraniční body. Při více možnostech může přiřazení hraničního bodu záviset na pořadí zpracování. DBSCAN nevyžaduje $K$ a může nalézt nekonvexní shluky. Obtížněji zpracovává rozdílné hustoty. S prostorovým indexem v nízké dimenzi a omezeným počtem sousedů bývá čas $O(n \log n)$, v nejhorším případě $O(n^2)$ pro pevné $D$.

### 9.4.4 Spektrální shlukování

Z objektů vytvoříme graf podobnosti s nezápornou symetrickou maticí $W$, stupňovou maticí $D_g = \operatorname{diag}\bigl(\sum_j W_{ij}\bigr)$ a Laplaciánem $L = D_g - W$. Matici podobnosti lze konstruovat například dvěma způsoby:

- **Gaussova podobnost:** $W_{ij} = \exp\bigl(-d(x_i, x_j)^2 / (2\sigma^2)\bigr)$ pro $i \neq j$, $W_{ii} = 0$. Vzniká úplný vážený graf s hustou maticí podobnosti. Parametr $\sigma > 0$ určuje rychlost poklesu podobnosti se vzdáleností, nikoliv ostrou hranici okolí.
- **Graf $k$ nejbližších sousedů ($k$-NN):** $W_{ij} = 1$, pokud je jeden z objektů mezi $k$ nejbližšími sousedy druhého, jinak $W_{ij} = 0$. Vzniká neorientovaný nevážený graf, který pro $k \ll n$ zachovává pouze lokální sousedské vztahy. Konkrétní hodnoty vzdáleností se již dále nevyužívají.

Vlastní vektory odpovídající $K$ nejmenším vlastním číslům normalizovaného Laplaciánu $L_{\text{sym}} = I - D_g^{-1/2} W D_g^{-1/2}$ (pro kladné stupně) tvoří sloupce nové reprezentace objektů. Po normalizaci řádků na jednotkovou normu získané objekty shlukujeme pomocí k-means.

Pro hustý graf je úplná spektrální dekompozice $O(n^3)$, výpočet párových vzdáleností $O(n^2 D)$ a následné k-means $O(tnK^2)$ při $K$ souřadnicích. Řídké grafy a iterativní řešiče pro výpočet pouze $K$ vlastních vektorů mohou být výrazně levnější.

## 9.5 Porovnání metod na společné datové kolekci

Uvažujme kolekci 61 dvourozměrných objektů s celočíselnými souřadnicemi, která obsahuje dva vzájemně propletené nekonvexní shluky ve tvaru písmene U a obráceného U, kompaktní čtvercovou skupinu a jeden izolovaný objekt.

Cílem příkladu je demonstrovat vliv principu shlukovací metody na výsledný rozklad. Metody k-means a k-medoids preferují shluky tvořené objekty blízkými jejich reprezentantům, EM modeluje data pomocí gaussovských komponent a DBSCAN využívá hustotní souvislost objektů.

Výsledky hierarchického shlukování závisí na zvoleném linkage kritériu. Single linkage zohledňuje nejbližší dvojice objektů, complete linkage preferuje shluky s malým průměrem, average linkage využívá průměrné mezishlukové vzdálenosti, Wardova metoda minimalizuje nárůst WCSS a minimum energy linkage zohledňuje mezishlukové i vnitroshlukové vzdálenosti.

Spektrální shlukování využívá vlastní vektory normalizovaného Laplaciánu grafu podobnosti. Porovnáváme dvě varianty konstrukce tohoto grafu: úplný vážený graf s Gaussovou podobností ($\sigma = 1,5$) a neorientovaný nevážený graf $k$ nejbližších sousedů ($k = 4$). V obou případech je následně aplikována metoda k-means na normalizované řádky matice vlastních vektorů odpovídajících $K$ nejmenším vlastním číslům Laplaciánu.

Pro metody s pevným počtem shluků volíme $K = 3$. U DBSCAN používáme parametry $\varepsilon = 1,5$ a $\mathrm{MinPts} = 3$, u grafu nejbližších sousedů volíme $k = 4$.

[Obr. 13: Porovnání metod shlukování na společné datové kolekci včetně hodnot silhouette indexu: k-means ($\mathrm{SI} = 0.454$), k-medoids (E) ($\mathrm{SI} = 0.454$), EM (GMM) ($\mathrm{SI} = 0.435$), DBSCAN ($\mathrm{SI} = 0.368$, izolovaný bod označen křížkem jako šum), HAC single (E) ($\mathrm{SI} = 0.345$), HAC complete (E) ($\mathrm{SI} = 0.423$), HAC average (E) ($\mathrm{SI} = 0.345$), HAC ward.D2 (E) ($\mathrm{SI} = 0.394$), HAC minimum energy (E) ($\mathrm{SI} = 0.449$), Fuzzy c-means (hard) ($\mathrm{SI} = 0.451$), SpektralniGauss ($\mathrm{SI} = 0.454$) a Spektralni-kNN ($\mathrm{SI} = 0.433$).]

Pro každý výsledný rozklad je uvedena hodnota silhouette indexu (SI), vypočtená pomocí eukleidovské vzdálenosti v původním prostoru objektů. U DBSCAN nejsou do výpočtu SI zahrnuty šumové objekty (označeny křížkem). Rozdílné principy shlukování nemusí vždy vést k rozdílným rozkladům. Vyšší hodnota SI navíc nemusí znamenat lepší identifikaci přirozené struktury dat, zejména v případě nekonvexních shluků.

## 9.6 Validace výsledků shlukování

Interní validace vychází pouze z dat a nalezených shluků. Externí validace porovnává výsledek s referenčním rozkladem. Následující indexy uvádíme pro ploché disjunktní rozklady; u DBSCAN je nutné uvést, jak zacházíme se šumem.

### 9.6.1 Interní indexy

Pro $x_i \in C_j$ definujeme

$$a_i = \frac{1}{|C_j| - 1} \sum_{y \in C_j \setminus \{x_i\}} d(x_i, y), \qquad b_i = \min_{p \neq j} \frac{1}{|C_p|} \sum_{y \in C_p} d(x_i, y).$$

Koeficient siluety a celkový index siluety jsou

$$s_i = \frac{b_i - a_i}{\max\{a_i, b_i\}}, \qquad SI = \frac{1}{n} \sum_{i=1}^n s_i.$$

Hodnoty blízké jedné vyjadřují dobré oddělení, záporné hodnoty menší průměrnou vzdálenost k jinému shluku než k vlastnímu. Výpočet z párových vzdáleností má čas $O(n^2 D)$.

Dunnův index (vyšší je lepší) a Daviesův–Bouldinův index (nižší je lepší) jsou

$$DI = \frac{\min_{1 \le i < j \le K} d_{\mathrm{SL}}(C_i, C_j)}{\max_{1 \le i \le K} \operatorname{diam}(C_i)}, \qquad DB = \frac{1}{K} \sum_{i=1}^K \max_{j \neq i} \frac{\sigma_i + \sigma_j}{d(c_i, c_j)},$$

kde $\operatorname{diam}(C) = \max_{x, y \in C} d(x, y)$ a $\sigma_i = |C_i|^{-1} \sum_{x \in C_i} d(x, c_i)$. Dunnův index má při přímém výpočtu čas $O(n^2 D)$, DB $O(nD + K^2 D)$.

Calinskiho–Harabaszův index porovnává mezishlukovou a vnitroshlukovou variabilitu:

$$CH = \frac{\sum_j |C_j| \|c_j - c\|_2^2}{\mathrm{WCSS}} \frac{n - K}{K - 1}, \qquad c = \frac{1}{n} \sum_i x_i.$$

Výpočet WCSS i CH má čas $O(nD)$. WCSS s rostoucím $K$ v optimu klesá nebo zůstává stejné; proto samotná minimalizace WCSS neurčuje vhodné $K$. Lze porovnat siluety pro několik hodnot $K$ nebo hledat zlom v průběhu WCSS (*elbow method*). Indexy preferují různé tvary shluků a nejsou důkazem věcné správnosti.

### 9.6.2 Externí indexy

Pro nalezený rozklad $\mathcal{C} = \{C_1, \dots, C_K\}$ a referenční rozklad $\mathcal{P} = \{P_1, \dots, P_q\}$ sestavíme kontingenční matici $n_{ij} = |C_i \cap P_j|$, s řádkovými součty $n_{i\cdot}$ a sloupcovými součty $n_{\cdot j}$.

**Indexy založené na dvojicích objektů.** Pro neuspořádané dvojice různých objektů označme:

- $a$ – počet dvojic ve stejném shluku v obou rozkladech (TP),
- $b$ – počet dvojic ve stejném shluku pouze v $\mathcal{C}$ (FP),
- $c$ – počet dvojic ve stejném shluku pouze v $\mathcal{P}$ (FN),
- $d$ – počet dvojic v různých shlucích v obou rozkladech (TN).

Platí $a + b + c + d = \binom{n}{2}$ a

$$a = \sum_{i=1}^K \sum_{j=1}^q \binom{n_{ij}}{2}, \qquad b = \sum_{i=1}^K \binom{n_{i\cdot}}{2} - a, \qquad c = \sum_{j=1}^q \binom{n_{\cdot j}}{2} - a.$$

Randův index (*Rand Index*) vyjadřuje podíl shodně vyhodnocených dvojic objektů:

$$RI = \frac{a + d}{\binom{n}{2}}.$$

Přesnost (*Precision*) a úplnost (*Recall*) definujeme jako

$$\mathrm{Precision} = \frac{a}{a + b}, \qquad \mathrm{Recall} = \frac{a}{a + c}.$$

Precision vyjadřuje podíl správně spojených dvojic ze všech dvojic spojených v nalezeném rozkladu. Recall vyjadřuje podíl správně spojených dvojic ze všech dvojic spojených v referenčním rozkladu.

F-míra je harmonickým průměrem Precision a Recall:

$$F_1 = \frac{2\,\mathrm{Precision} \cdot \mathrm{Recall}}{\mathrm{Precision} + \mathrm{Recall}} = \frac{2a}{2a + b + c}.$$

Fowlkesův–Mallowsův index je jejich geometrickým průměrem:

$$FM = \sqrt{\mathrm{Precision} \cdot \mathrm{Recall}} = \frac{a}{\sqrt{(a + b)(a + c)}}.$$

Jaccardův index je definován jako

$$J = \frac{a}{a + b + c}.$$

Označíme-li $M = \binom{n}{2}$, $A = a + b$, $B = a + c$, potom korigovaný Randův index (*Adjusted Rand Index*) je

$$ARI = \frac{a - AB / M}{(A + B)/2 - AB / M}.$$

ARI koriguje náhodnou shodu při pevných velikostech shluků. Může nabývat i záporných hodnot.

**Indexy založené na přiřazení objektů.** Přesnost shlukování (*Clustering Accuracy*) vyjadřuje podíl správně přiřazených objektů po optimálním přeznačení shluků. Pro $K = q$ definujeme

$$ACC = \frac{1}{n} \max_{\pi \in S_K} \sum_{i=1}^K n_{i, \pi(i)},$$

kde $S_K$ je množina všech permutací množiny $\{1, \dots, K\}$.

Optimální přiřazení lze nalézt pomocí maďarského algoritmu. Pro $K \neq q$ doplníme kontingenční matici nulovými řádky nebo sloupci na čtvercovou matici.

Čistota rozkladu (*Purity*) je definována jako

$$\mathrm{Purity} = \frac{1}{n} \sum_{i=1}^K \max_{1 \le j \le q} n_{ij}.$$

Na rozdíl od ACC umožňuje přiřadit více detekovaných shluků ke stejné referenční třídě, a zvýhodňuje tak velký počet shluků.

**Indexy založené na teorii informace.** Z předchozí kapitoly o entropii využijeme

$$p_{ij} = \frac{n_{ij}}{n}, \qquad p_{i\cdot} = \frac{n_{i\cdot}}{n}, \qquad p_{\cdot j} = \frac{n_{\cdot j}}{n}.$$

Vzájemná informace obou rozkladů je

$$I(\mathcal{C}; \mathcal{P}) = \sum_{i, j : p_{ij} > 0} p_{ij} \log_2 \frac{p_{ij}}{p_{i\cdot} p_{\cdot j}}.$$

Normalizovaná vzájemná informace je

$$NMI = \frac{2 I(\mathcal{C}; \mathcal{P})}{H(\mathcal{C}) + H(\mathcal{P})}.$$

Podmíněná entropie $H(\mathcal{P} \mid \mathcal{C})$ vyjadřuje zbývající nejistotu referenční třídy při znalosti shluku.

Uvedené indexy nezávisí na číselných označeních shluků. Vztahy předpokládají nenulové jmenovatele.

S výjimkou ACC lze uvedené indexy vypočítat v čase $O(n + Kq)$ včetně konstrukce kontingenční matice. Výpočet ACC pomocí maďarského algoritmu má složitost $O(n + \max(K, q)^3)$.
