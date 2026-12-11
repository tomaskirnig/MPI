# 7 Metody redukce dimenze

> Zdroj: MetodyRedukceDim_7.pdf

Ve vysokorozměrných prostorech se projevuje prokletí dimenzionality, například řídkost dat a koncentrace vzdáleností. Cílem redukce dimenze je převést $N$ objektů s $D$ příznaky do prostoru dimenze $d < D$, a přitom zachovat vlastnosti důležité pro danou úlohu. Žádná metoda nezachovává všechny vlastnosti současně: některé upřednostňují rozptyl, jiné vzdálenosti či lokální sousednosti.

Metody redukce dimenze lze rozdělit na dva základní přístupy. *Extrakce příznaků* vytváří nové souřadnice, které zachovávají vybrané vlastnosti původních dat (např. PCA, MDS či náhodné projekce). Naproti tomu *výběr příznaků* ponechává pouze podmnožinu původních atributů, zpravidla podle jejich relevance pro danou úlohu. V této kapitole se zaměříme na extrakci příznaků a zachování geometrických vlastností dat.

## 7.1 Vlastní čísla, singulární rozklad a PCA

Pro reálnou symetrickou matici $A$ je $v \neq 0$ vlastní vektor s vlastním číslem $\lambda$, jestliže $Av = \lambda v$. Spektrální věta říká, že existuje ortonormální báze vlastních vektorů, tedy

$$A = V\Lambda V^T, \qquad V^T V = I.$$

Spektrální rozklad lze použít na kovarianční matici. Datová matice ale obecně není ani čtvercová, ani symetrická. Pro obecné matice slouží singulární rozklad.

### Věta 7.1 (Singulární rozklad, SVD)

Každou reálnou matici $X \in \mathbb{R}^{N \times D}$ lze rozložit jako

$$X = U\Sigma V^T,$$

kde $U \in \mathbb{R}^{N \times N}$ a $V \in \mathbb{R}^{D \times D}$ jsou ortogonální matice a $\Sigma \in \mathbb{R}^{N \times D}$ je obdélníková diagonální matice s nezápornými singulárními čísly $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_{\min(N,D)} \ge 0$. Sloupce matice $U$ nazýváme levými singulárními vektory a sloupce matice $V$ pravými singulárními vektory.

Geometricky rozklad říká, že lineární transformaci lze chápat jako ortogonální transformaci souřadnic, změnu měřítek v navzájem kolmých směrech a další ortogonální transformaci.

Důležité jsou vztahy

$$X^T X = V(\Sigma^T \Sigma)V^T, \qquad XX^T = U(\Sigma \Sigma^T)U^T.$$

Pravé singulární vektory jsou vlastními vektory matice $X^T X$ a levé singulární vektory jsou vlastními vektory matice $XX^T$. Obě matice mají stejná nenulová vlastní čísla (včetně jejich násobností), která jsou rovna kvadrátům nenulových singulárních čísel $\sigma_i^2$.

### Poznámka 7.1 (Gramova matice a její vlastnosti)

Gramova matice množiny vektorů $x_1, \dots, x_N$ je matice jejich vzájemných skalárních součinů:

$$G_{ij} = \langle x_i, x_j \rangle.$$

Pro datovou matici $X \in \mathbb{R}^{N \times D}$, jejíž řádky představují objekty a sloupce atributy, lze tedy sestavit dvě Gramovy matice:

$$G_{\text{obj}} = XX^T \in \mathbb{R}^{N \times N}, \qquad G_{\text{atr}} = X^T X \in \mathbb{R}^{D \times D}.$$

První popisuje geometrické vztahy mezi objekty, druhá mezi atributy.

Gramova matice má následující vlastnosti:

- Je symetrická a pozitivně semidefinitní, všechna její vlastní čísla jsou tedy nezáporná.
- Její hodnost odpovídá hodnosti datové matice: $\operatorname{rank}(XX^T) = \operatorname{rank}(X^T X) = \operatorname{rank}(X)$.
- Diagonální prvky jsou kvadráty norem vektorů: $G_{ii} = \|x_i\|_2^2$.
- Euklidovské vzdálenosti lze určit z obou Gramových matic. Pro objekty platí

$$\|x_i - x_j\|_2^2 = (G_{\text{obj}})_{ii} + (G_{\text{obj}})_{jj} - 2(G_{\text{obj}})_{ij},$$

zatímco pro atributy analogicky $\|a_i - a_j\|_2^2 = (G_{\text{atr}})_{ii} + (G_{\text{atr}})_{jj} - 2(G_{\text{atr}})_{ij}$, kde $x_i$ označuje řádkový vektor objektu a $a_i$ sloupcový vektor atributu.

Gramova matice tedy obsahuje informaci o euklidovské geometrii množiny vektorů. Dokonce umožňuje rekonstruovat jejich souřadnice až na ortogonální transformaci. Ze spektrálního rozkladu $G = Q\Lambda Q^T$ získáme matici souřadnic

$$Y = Q\Lambda^{1/2},$$

pro kterou platí $YY^T = G$. Nulovým vlastním číslům odpovídající sloupce lze vynechat. Výběrem $d$ největších vlastních čísel a odpovídajících vlastních vektorů získáme redukovanou reprezentaci

$$Y_d = Q_d \Lambda_d^{1/2}.$$

Tato reprezentace poskytuje nejlepší aproximaci Gramovy matice hodnosti nejvýše $d$ ve Frobeniově normě a bude využita v metodě klasického multidimenzionálního škálování (MDS).

### Věta 7.2 (Nejlepší nízkohodnostní aproximace: Eckartova–Youngova věta)

Pro $1 \le d \le \min(N, D)$ označme

$$X_d = U_d \Sigma_d V_d^T = \sum_{i=1}^d \sigma_i u_i v_i^T,$$

kde $U_d$ a $V_d$ obsahují prvních $d$ levých a pravých singulárních vektorů a $\Sigma_d$ je diagonální matice prvních $d$ singulárních čísel.

Pak mezi všemi maticemi $B$ hodnosti nejvýše $d$ minimalizuje $X_d$ rekonstrukční chybu

$$\min_{\operatorname{rank}(B) \le d} \|X - B\|_F = \|X - X_d\|_F,$$

kde $\|M\|_F^2 = \sum_{i,j} M_{ij}^2$ je kvadrát Frobeniovy normy matice $M$. Platí

$$\|X - X_d\|_F^2 = \sum_{i=d+1}^{\min(N,D)} \sigma_i^2.$$

### PCA: hledání směru maximálního rozptylu

Nejprve odečteme od každého sloupce datové matice $X \in \mathbb{R}^{N \times D}$ jeho průměr a získáme centrovanou matici $X_c$. Pro $N > 1$ definujeme výběrovou kovarianční matici

$$C = \frac{1}{N-1} X_c^T X_c.$$

#### Definice 7.1 (První hlavní komponenta)

První hlavní směr je vektor jednotkové délky $v_1$, v němž mají projekce centrovaných dat největší výběrový rozptyl:

$$v_1 \in \arg\max_{\|v\|_2 = 1} v^T C v.$$

Další hlavní směry maximalizují rozptyl při požadavku kolmosti na předchozí směry. Projekce centrovaných dat do těchto směrů představují hlavní komponenty.

**Matematické zdůvodnění.** Pro symetrickou kovarianční matici $C = V\Lambda V^T$ s vlastními čísly $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_D$ a jednotkový vektor $v = Va$ máme

$$v^T C v = \sum_{i=1}^D \lambda_i a_i^2, \qquad \sum_{i=1}^D a_i^2 = 1.$$

Maximum proto odpovídá největšímu vlastnímu číslu $\lambda_1$ a dosahuje se v příslušném vlastním směru. Analogicky získáme další kolmé směry.

SVD centrované matice $X_c = U\Sigma V^T$ tedy poskytuje PCA přímo. Označme

$$V_d = (v_1, \dots, v_d) \in \mathbb{R}^{D \times d}, \qquad V_d^T V_d = I_d.$$

Redukovanou reprezentaci dat do $d$ dimenzí získáme jako

$$Y = X_c V_d = U_d \Sigma_d \in \mathbb{R}^{N \times d},$$

přičemž vlastní čísla kovarianční matice $C$ souvisejí se singulárními čísly centrované matice $X_c$ vztahem

$$\lambda_i = \frac{\sigma_i^2}{N - 1}.$$

Kumulativní podíl vysvětleného rozptylu (*Cumulative Explained Variance Ratio*, CEVR) při nenulovém celkovém rozptylu je

$$\operatorname{CEVR}(d) = \frac{\sum_{i=1}^d \lambda_i}{\sum_{i=1}^D \lambda_i} = \frac{\sum_{i=1}^d \sigma_i^2}{\sum_{i=1}^D \sigma_i^2}.$$

### Poznámka 7.2 (Vlastnosti PCA)

Mezi všemi ortogonálními projekcemi na $d$-dimenzionální podprostory PCA maximalizuje zachovaný rozptyl dat, což je ekvivalentní minimalizaci kvadratické rekonstrukční chyby.

Z redukované reprezentace $Y = X_c V_d$ získáme zpětnou transformací aproximaci původní centrované datové matice

$$\widehat{X}_c = Y V_d^T = X_c V_d V_d^T = U_d \Sigma_d V_d^T \in \mathbb{R}^{N \times D},$$

kde $V_d V_d^T$ je matice ortogonální projekce na podprostor generovaný prvními $d$ hlavními směry. PCA tedy minimalizuje kvadrát Frobeniovy normy rozdílu původní centrované datové matice a její aproximace:

$$\|X_c - \widehat{X}_c\|_F^2 = \|X_c - X_c V_d V_d^T\|_F^2 = \sum_{i=1}^N \sum_{j=1}^D \bigl((X_c)_{ij} - (\widehat{X}_c)_{ij}\bigr)^2.$$

Podle Eckartovy–Youngovy věty pro optimální aproximaci platí

$$\|X_c - \widehat{X}_c\|_F^2 = \sum_{i=d+1}^D \sigma_i^2 = (N - 1) \sum_{i=d+1}^D \lambda_i.$$

Rekonstrukční chyba je tedy úměrná rozptylu zachycenému vynechanými hlavními komponentami.

PCA nezaručuje zachování všech párových vzdáleností ani hranic mezi třídami. Volba dimenze $d$ na základě CEVR je praktickou heuristikou, nikoli univerzálním pravidlem.

## 7.2 Náhodné projekce a zachování vzdáleností

PCA vybírá směry podle konkrétních dat. Při požadavku na přibližné zachování euklidovských vzdáleností lze využít náhodné projekce, které nevyžadují výpočet hlavních komponent.

Zvolíme náhodnou matici $R \in \mathbb{R}^{d \times D}$ a zobrazíme $x \mapsto Rx$.

**Gaussovská projekce.** Prvky matice $R \in \mathbb{R}^{d \times D}$ jsou nezávislé s rozdělením $R_{ij} \sim \mathcal{N}(0, \sigma^2)$. Pro každý pevný vektor $z \in \mathbb{R}^D$ díky nezávislosti prvků matice $R$ a jejich nulové střední hodnotě platí

$$\mathbb{E}\|Rz\|_2^2 = \sum_{i=1}^d \mathbb{E}\left[\left(\sum_{j=1}^D R_{ij} z_j\right)^2\right] = \sum_{i=1}^d \sum_{j=1}^D z_j^2 \mathbb{E}[R_{ij}^2] = d\sigma^2 \sum_{j=1}^D z_j^2 = d\sigma^2 \|z\|_2^2.$$

Aby byl čtverec euklidovské normy zachován ve střední hodnotě, musí platit $d\sigma^2 = 1$. Proto volíme

$$R_{ij} \sim \mathcal{N}(0, 1/d), \qquad \mathbb{E}\|Rz\|_2^2 = \|z\|_2^2.$$

Tato rovnost je pouze tvrzením o střední hodnotě: jednotlivá realizace může normu zvětšit nebo zmenšit. Následující lemma říká více.

### Lemma 7.1 (Johnsonovo–Lindenstraussovo lemma)

Existuje univerzální konstanta $C > 0$ taková, že pro každé $0 < \varepsilon < 1$ a libovolnou konečnou množinu $S = \{x_1, \dots, x_N\} \subset \mathbb{R}^D$, $N \ge 2$, existuje lineární zobrazení $f : \mathbb{R}^D \to \mathbb{R}^d$ s

$$d \le \min\left\{D, \left\lceil C \frac{\ln N}{\varepsilon^2} \right\rceil\right\},$$

pro které pro každé $i, j$ platí

$$(1 - \varepsilon)\|x_i - x_j\|_2^2 \le \|f(x_i) - f(x_j)\|_2^2 \le (1 + \varepsilon)\|x_i - x_j\|_2^2.$$

**Interpretace lemmatu.** Parametr $\varepsilon$ omezuje relativní chybu *čtverců* vzdáleností. Požadujeme-li poloviční toleranci chyby, řádově potřebujeme čtyřnásobnou cílovou dimenzi. Naproti tomu při násobném růstu počtu bodů $N$ roste požadovaná dimenze pouze logaritmicky. Lemma neříká, že každá náhodná matice funguje; vhodně normalizované náhodné konstrukce dávají při dostatečné cílové dimenzi požadovanou vlastnost s vysokou pravděpodobností.

**Achlioptasova projekce.** Výpočetně efektivnější alternativou ke gaussovské projekci je konstrukce využívající diskrétní rozdělení. Achlioptas navrhl dvě varianty nezávisle generovaných prvků projekční matice $R$.

Hustá varianta je definována jako

$$R_{ij} = \frac{1}{\sqrt{d}} \begin{cases} +1, & \text{s pravděpodobností } 1/2, \\ -1, & \text{s pravděpodobností } 1/2. \end{cases}$$

Řídká varianta je definována jako

$$R_{ij} = \sqrt{\frac{3}{d}} \begin{cases} +1, & \text{s pravděpodobností } 1/6, \\ 0, & \text{s pravděpodobností } 2/3, \\ -1, & \text{s pravděpodobností } 1/6. \end{cases}$$

V obou případech, stejně jako u gaussovské projekce, platí

$$\mathbb{E}[R_{ij}] = 0, \qquad \operatorname{Var}(R_{ij}) = \frac{1}{d}, \qquad \text{a tedy} \qquad \mathbb{E}\|Rz\|_2^2 = \|z\|_2^2.$$

Obě konstrukce navíc při vhodné volbě cílové dimenze splňují podmínky Johnsonova–Lindenstraussova lemmatu s vysokou pravděpodobností. Výhodou řídké varianty je, že v průměru dvě třetiny prvků projekční matice jsou nulové, což snižuje výpočetní náročnost projekce.

## 7.3 NMF: aditivní a potenciálně interpretovatelná reprezentace

V některých úlohách je kromě komprese důležitá také interpretovatelnost nových komponent. Například v matici dokumentů a četností slov jsou hodnoty nezáporné a dává smysl chápat dokument jako kombinaci témat.

### Definice 7.2 (Nezáporná maticová faktorizace)

Pro $X \in \mathbb{R}_{\ge 0}^{N \times D}$ hledáme $W \in \mathbb{R}_{\ge 0}^{N \times d}$ a $H \in \mathbb{R}_{\ge 0}^{d \times D}$ tak, aby $X \approx WH$, například řešením

$$\min_{W,H \ge 0} \frac{1}{2} \|X - WH\|_F^2.$$

Řádek $W$ vyjadřuje, v jaké míře se jednotlivé komponenty podílejí na objektu, a řádky $H$ popisují samotné komponenty. Na rozdíl od PCA zde příspěvky komponent při rekonstrukci nemohou mít záporné znaménko. To někdy vede k interpretovatelným částem nebo tématům, ale nezápornost sama o sobě interpretovatelnost nezaručuje.

### Poznámka 7.3

Na rozdíl od PCA nejsou komponenty NMF obecně ortogonální ani uspořádané podle velikosti vysvětleného rozptylu. Faktorizace navíc nemusí být jednoznačná. Komponenty lze chápat jako základní stavební prvky, z nichž jsou původní objekty sestaveny pomocí nezáporných lineárních kombinací.

## 7.4 Multidimenzionální škálování (MDS)

Dosud jsme vycházeli z původních souřadnic objektů. Někdy však známe pouze vzdálenosti nebo nepodobnosti mezi objekty, například vzdálenosti mezi městy či rozdíly mezi dokumenty. V takové situaci lze použít multidimenzionální škálování (MDS), jehož cílem je nalézt reprezentaci objektů v prostoru nízké dimenze.

### Definice 7.3 (Klasické MDS)

Vstupem je symetrická matice nepodobností $\Delta = (\delta_{ij})$ s nulovou diagonálou. Klasické MDS hledá eukleidovskou reprezentaci objektů pomocí spektrální aproximace Gramovy matice získané dvojitým centrováním čtverců nepodobností.

Pro euklidovské vzdálenosti platí $\delta_{ij}^2 = \|x_i\|_2^2 + \|x_j\|_2^2 - 2 x_i^T x_j$. Označme $\Delta^{(2)} = (\delta_{ij}^2)$ a $J = I - \frac{1}{N}\mathbf{1}\mathbf{1}^T$. Dvojitým centrováním $\Delta^{(2)}$ získáme matici $B = -\frac{1}{2} J\Delta^{(2)}J$. Jsou-li vstupní nepodobnosti eukleidovskými vzdálenostmi, potom $B = X_c X_c^T$, kde $X_c$ je centrovaná datová matice, a tedy $B \succeq 0$.

Je-li $B = Q\Lambda Q^T$ spektrální rozklad, získáme reprezentaci v nejvýše $d$ dimenzích z nejvýše $d$ největších kladných vlastních čísel a odpovídajících vlastních vektorů: $Y = Q_d \Lambda_d^{1/2}$. Klasické MDS minimalizuje tzv. *strain*, tedy kvadratickou chybu aproximace Gramovy matice:

$$\operatorname{Strain}(Y) = \|B - YY^T\|_F^2.$$

Naproti tomu *stress* měří přímo rozdíly mezi vstupními nepodobnostmi a vzdálenostmi v redukovaném prostoru:

$$\operatorname{Stress}(Y) = \sum_{i < j} \bigl(\delta_{ij} - \|y_i - y_j\|_2\bigr)^2.$$

### Definice 7.4 (Metrické MDS)

Metrické MDS hledá reprezentaci $Y \in \mathbb{R}^{N \times d}$ minimalizující stress:

$$Y^* = \arg\min_{Y \in \mathbb{R}^{N \times d}} \sum_{i < j} \bigl(\delta_{ij} - \|y_i - y_j\|_2\bigr)^2.$$

Na rozdíl od klasického MDS jde obecně o nelineární optimalizační úlohu, která nemá uzavřené spektrální řešení.

Pro eukleidovské vstupní vzdálenosti poskytuje klasické MDS stejnou reprezentaci jako PCA centrovaných dat bez standardizace atributů, až na ortogonální transformaci. Metrické MDS může dosáhnout menšího stressu, protože jej na rozdíl od PCA přímo minimalizuje.

U obecných nepodobností může mít matice $B$ záporná vlastní čísla, a proto nemusí existovat body v eukleidovském prostoru s přesně zadanými vzdálenostmi.

### Poznámka 7.4 (Nemetrické MDS)

Nemetrické MDS neusiluje o zachování konkrétních hodnot nepodobností, ale především jejich pořadí. Využívá monotónní transformaci vstupních nepodobností a minimalizuje stress vzhledem k transformovaným hodnotám.

## 7.5 Zakřivená data a geodetické vzdálenosti

Uvažujme body na svinutém pásu papíru (*Swiss roll*). Dva body na různých závitech mohou být v okolním euklidovském prostoru blízko, přestože cesta po povrchu pásu mezi nimi je dlouhá. PCA ani klasické MDS z přímých euklidovských vzdáleností nemusí zachovat vnitřní geometrii pásu.

### Poznámka 7.5

Varieta (*manifold*) je prostor, který v malém okolí každého svého bodu připomíná eukleidovský prostor určité dimenze. Například kružnice je jednorozměrná varieta a povrch koule dvourozměrná varieta, přestože jsou oba objekty umístěny v prostoru $\mathbb{R}^3$ (kružnici lze umístit i do $\mathbb{R}^2$). Dimenzi variety nazýváme její *vnitřní dimenzí*.

### Definice 7.5 (Geodetická vzdálenost)

Geodetická vzdálenost mezi dvěma body na varietě je infimum délek křivek, které tyto body spojují a leží na varietě. Na zakřivené varietě se může výrazně lišit od přímé euklidovské vzdálenosti v okolním prostoru.

**Isomap** postupuje ve třech krocích: (1) sestaví vážený graf blízkých sousedů, (2) vypočte délky nejkratších cest jako aproximaci geodetických vzdáleností, (3) použije klasické MDS. Metoda může odhalit zakřivenou nízkorozměrnou strukturu, je však citlivá na volbu sousedství, zkratkové hrany a nesouvislost grafu.

## 7.6 t-SNE a UMAP: zachování lokálních sousedností

Pro vizualizaci tříd či skupin často není nejdůležitější přesná globální vzdálenost, ale to, zda se blízké objekty zobrazí poblíž sebe. K tomuto účelu slouží mimo jiné metody t-SNE a UMAP. Obě metody obvykle vytvářejí dvou- nebo trojrozměrné reprezentace a nezaručují věrné zachování všech původních vzdáleností.

### t-SNE: podobnosti jako pravděpodobnosti

Pro každý bod $x_i$ vyjadřuje $p_{j \mid i}$ míru, s níž bychom bod $x_j$ vybrali jako jeho souseda:

$$p_{j \mid i} = \frac{\exp\bigl(-\|x_i - x_j\|_2^2 / (2\sigma_i^2)\bigr)}{\sum_{\ell \neq i} \exp\bigl(-\|x_i - x_\ell\|_2^2 / (2\sigma_i^2)\bigr)}.$$

Lokální škála $\sigma_i$ se nastavuje tak, aby podmíněné rozdělení mělo zvolenou *perplexitu*

$$\operatorname{Perp}(P_i) = 2^{H(P_i)}, \qquad H(P_i) = -\sum_{j \neq i} p_{j \mid i} \log_2 p_{j \mid i}.$$

Perplexitu lze chápat jako efektivní počet sousedů, nikoli přesně jako jejich počet. Symetrizací vznikne $p_{ij} = (p_{j \mid i} + p_{i \mid j})/(2N)$. V cílovém prostoru se používá podobnost s těžkými chvosty

$$q_{ij} = \frac{(1 + \|y_i - y_j\|_2^2)^{-1}}{\sum_{k \neq \ell} (1 + \|y_k - y_\ell\|_2^2)^{-1}}, \qquad i \neq j,$$

a minimalizuje se Kullbackova–Leiblerova divergence

$$D_{\mathrm{KL}}(P \parallel Q) = \sum_{i \neq j} p_{ij} \log \frac{p_{ij}}{q_{ij}}.$$

Těžké chvosty pomáhají řešit *crowding problem*: v nízké dimenzi není dostatek prostoru, aby všechny původně středně vzdálené body zůstaly v odpovídajících vzdálenostech. Optimalizace upřednostňuje zachování silných sousedských vztahů.

### UMAP: sousednosti jako vážený graf

UMAP nejprve sestrojí graf nejbližších sousedů. Pro každé okolí nastaví lokální škálu, aby vzdálenosti vyjadřovaly srovnatelnou sílu vazeb. Jednoduchý zápis orientované lokální váhy je

$$w_{i \to j} = \exp\left(-\frac{\max\{0, \delta_{ij} - \rho_i\}}{\sigma_i}\right), \qquad w_{ij} = w_{i \to j} + w_{j \to i} - w_{i \to j} w_{j \to i}.$$

Parametr $\rho_i$ odpovídá lokálnímu posunu a $\sigma_i$ lokálnímu měřítku. V cílovém prostoru se používá podobnost

$$q_{ij} = \frac{1}{1 + a\|y_i - y_j\|_2^{2b}}, \qquad a, b > 0.$$

Souřadnice se hledají tak, aby silné vazby zůstaly silné a současně nevznikalo příliš falešných sousedností; tomu odpovídá optimalizace založená na binární křížové entropii (resp. ekvivalentní Bernoulliho KL divergenci až na konstantu). Implementace využívají vzorkování hran a negativních dvojic.

### Poznámka 7.6 (Interpretace výsledků t-SNE a UMAP)

Metody t-SNE a UMAP upřednostňují zachování lokálních sousedností před přesným zachováním globálních vzdáleností. Vzdálenosti mezi vizuálně oddělenými skupinami, jejich relativní velikosti ani hustoty v nízkorozměrné reprezentaci proto nelze obecně považovat za věrný obraz odpovídajících vlastností původních dat.

Samotná existence vizuálně oddělených skupin není důkazem, že v původním prostoru existují stejně dobře oddělené shluky.

## 7.7 Srovnání metod na datech Swiss Roll

Datová množina *Swiss Roll* představuje body na svinuté dvourozměrné ploše vložené do trojrozměrného prostoru. Její vnitřní dimenze je dvě, ačkoli každý bod je popsán třemi souřadnicemi. Body na sousedních závitech mohou mít malou euklidovskou vzdálenost, ale značnou vzdálenost měřenou podél plochy. Tato vlastnost umožňuje porovnat lineární projekci, zachování euklidovských vzdáleností, geodetickou geometrii a lokální sousednosti.

Na obrázku 6 PCA zachovává směry největšího rozptylu, nikoli parametrizaci svinuté plochy. Klasické MDS vychází z přímých euklidovských vzdáleností. Isomap se prostřednictvím nejkratších cest v grafu sousednosti snaží aproximovat vzdálenosti podél plochy a vytváří její přibližně rozvinutou reprezentaci. t-SNE a UMAP zdůrazňují lokální sousednosti, proto jejich výsledné souřadnice nelze chápat jako věrné měřítko globálních geodetických vzdáleností.

[Obr. 6: Původní trojrozměrná data Swiss Roll a jejich dvourozměrné reprezentace získané metodami PCA, klasické MDS, Isomap, t-SNE a UMAP. Barva bodů vyjadřuje polohu podél svinuté plochy. Rozdílné měřítko os jednotlivých reprezentací není přímo srovnatelné.]

## 7.8 Srovnání metod

| Metoda | Co upřednostňuje | Typické použití a omezení |
| --- | --- | --- |
| PCA | Rozptyl, lineární rekonstrukci | Komprese; citlivost na škálování a nelinearitu |
| Náhodná projekce | Přibližné párové $L_2$ vzdálenosti | Rychlé zmenšení dimenze; náhodná chyba |
| NMF | Nezáporné aditivní komponenty | Témata a nezáporné signály; lokální minima |
| Klasické MDS | Aproximaci Gramovy matice (strain) | Matice nepodobností; spektrální řešení |
| Metrické MDS | Zachování párových vzdáleností (stress) | Matice nepodobností; iterativní optimalizace, lokální minima |
| Isomap | Geodetické vzdálenosti | Zakřivená data; citlivost na graf sousednosti |
| t-SNE | Lokální pravděpodobnostní sousednosti | Vizualizace; globální odstupy nejsou věrné |
| UMAP | Lokální vážené sousednosti | Vizualizace a embedding; závislost na parametrech |
