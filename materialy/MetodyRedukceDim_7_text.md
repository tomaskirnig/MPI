=== STRANA 1 ===
7
Metody redukce dimenze
Ve vysokorozměrných prostorech se projevuje prokletí dimenzionality, například řídkost dat a
koncentrace vzdáleností. Cílem redukce dimenze je převést N objektů s D příznaky do prostoru
dimenze d < D, a přitom zachovat vlastnosti důležité pro danou úlohu. Žádná metoda neza-
chovává všechny vlastnosti současně: některé upřednostňují rozptyl, jiné vzdálenosti či lokální
sousednosti.
Metody redukce dimenze lze rozdělit na dva základní přístupy. Extrakce příznaků vytváří nové
souřadnice, které zachovávají vybrané vlastnosti původních dat (např. PCA, MDS či náhodné
projekce). Naproti tomu výběr příznaků ponechává pouze podmnožinu původních atributů, zpra-
vidla podle jejich relevance pro danou úlohu. V této kapitole se zaměříme na extrakci příznaků
a zachování geometrických vlastností dat.
7.1
Vlastní čísla, singulární rozklad a PCA
Pro reálnou symetrickou matici A je v̸ = 0 vlastní vektor s vlastním číslem λ, jestliže Av = λv.
Spektrální věta říká, že existuje ortonormální báze vlastních vektorů, tedy
A = V ΛV T ,
V T V = I.
Spektrální rozklad lze použít na kovarianční matici. Datová matice ale obecně není ani čtvercová,
ani symetrická. Pro obecné matice slouží singulární rozklad.
Věta 7.1 (Singulární rozklad, SVD). Každou reálnou matici X ∈RN×D lze rozložit jako
X = UΣV T ,
kde U ∈RN×N a V ∈RD×D jsou ortogonální matice a Σ ∈RN×D je obdélníková diagonální
matice s nezápornými singulárními čísly σ1 ≥σ2 ≥· · · ≥σmin(N,D) ≥0.Sloupce matice U
nazýváme levými singulárními vektory a sloupce matice V pravými singulárními vektory.
Geometricky rozklad říká, že lineární transformaci lze chápat jako ortogonální transformaci
souřadnic, změnu měřítek v navzájem kolmých směrech a další ortogonální transformaci.
Důležité jsou vztahy
XT X = V (ΣT Σ)V T ,
XXT = U(ΣΣT )U T .
Pravé singulární vektory jsou vlastními vektory matice XT X a levé singulární vektory jsou
vlastními vektory matice XXT . Obě matice mají stejná nenulová vlastní čísla (včetně jejich
násobností), která jsou rovna kvadrátům nenulových singulárních čísel σ2
i .
Poznámka 7.1 (Gramova matice a její vlastnosti). Gramova matice množiny vektorů x1, ..., xN
je matice jejich vzájemných skalárních součinů:
Gij = ⟨xi, xj⟩.
Pro datovou matici X ∈RN×D, jejíž řádky představují objekty a sloupce atributy, lze tedy
sestavit dvě Gramovy matice:
Gobj = XXT ∈RN×N,
Gatr = XT X ∈RD×D.
První popisuje geometrické vztahy mezi objekty, druhá mezi atributy.
Gramova matice má následující vlastnosti:
35

=== STRANA 2 ===
• Je symetrická a pozitivně semidefinitní, všechna její vlastní čísla jsou tedy nezáporná.
• Její hodnost odpovídá hodnosti datové matice: rank(XXT ) = rank(XT X) = rank(X).
• Diagonální prvky jsou kvadráty norem vektorů: Gii = ∥xi∥2
2 .
• Euklidovské vzdálenosti lze určit z obou Gramových matic. Pro objekty platí
∥xi −xj∥2
2 = (Gobj)ii + (Gobj)jj −2(Gobj)ij,
zatímco pro atributy analogicky ∥ai −aj∥2
2 = (Gatr)ii + (Gatr)jj −2(Gatr)ij, kde xi označuje
řádkový vektor objektu a ai sloupcový vektor atributu.
Gramova matice tedy obsahuje informaci o euklidovské geometrii množiny vektorů. Dokonce
umožňuje rekonstruovat jejich souřadnice až na ortogonální transformaci. Ze spektrálního roz-
kladu G = QΛQT získáme matici souřadnic
Y = QΛ1/2,
pro kterou platí Y Y T = G. Nulovým vlastním číslům odpovídající sloupce lze vynechat.
Výběrem d největších vlastních čísel a odpovídajících vlastních vektorů získáme redukovanou
reprezentaci
Yd = QdΛ1/2
d
.
Tato reprezentace poskytuje nejlepší aproximaci Gramovy matice hodnosti nejvýše d ve Frobe-
niově normě a bude využita v metodě klasického multidimenzionálního škálování (MDS).
Věta 7.2 (Nejlepší nízkohodnostní aproximace: Eckartova–Youngova věta). Pro 1 ≤d ≤
min(N, D) označme
Xd = UdΣdV T
d =
d
∑
i=1
σiuivT
i ,
kde Ud a Vd obsahují prvních d levých a pravých singulárních vektorů a Σd je diagonální matice
prvních d singulárních čísel.
Pak mezi všemi maticemi B hodnosti nejvýše d minimalizuje Xd rekonstrukční chybu
min
rank(B)≤d ∥X −B∥F = ∥X −Xd∥F ,
kde ∥M∥2
F = ∑
i,j M 2
ij je kvadrát Frobeniovy normy matice M. Platí
∥X −Xd∥2
F =
min(N,D)
∑
i=d+1
σ2
i .
PCA: hledání směru maximálního rozptylu
Nejprve odečteme od každého sloupce datové matice X ∈RN×D jeho průměr a získáme centro-
vanou matici Xc. Pro N > 1 definujeme výběrovou kovarianční matici
C =
1
N −1XT
c Xc.
Definice 7.1 (První hlavní komponenta). První hlavní směr je vektor jednotkové délky v1,
v němž mají projekce centrovaných dat největší výběrový rozptyl:
v1 ∈arg max
∥v∥2=1 vT Cv.
Další hlavní směry maximalizují rozptyl při požadavku kolmosti na předchozí směry. Projekce
centrovaných dat do těchto směrů představují hlavní komponenty.
36

=== STRANA 3 ===
Matematické zdůvodnění. Pro symetrickou kovarianční matici C = V ΛV T s vlastními čísly
λ1 ≥λ2 ≥· · · ≥λD a jednotkový vektor v = V a máme
vT Cv =
D
∑
i=1
λia2
i ,
D
∑
i=1
a2
i = 1.
Maximum proto odpovídá největšímu vlastnímu číslu λ1 a dosahuje se v příslušném vlastním
směru. Analogicky získáme další kolmé směry.
SVD centrované matice Xc = UΣV T tedy poskytuje PCA přímo. Označme
Vd = (v1, ..., vd) ∈RD×d,
V T
d Vd = Id.
Redukovanou reprezentaci dat do d dimenzí získáme jako
Y = XcVd = UdΣd ∈RN×d,
přičemž vlastní čísla kovarianční matice C souvisejí se singulárními čísly centrované matice Xc
vztahem
λi =
σ2
i
N −1.
Kumulativní podíl vysvětleného rozptylu (Cumulative Explained Variance Ratio, CEVR) při
nenulovém celkovém rozptylu je
CEVR(d) =
∑d
i=1 λi
∑D
i=1 λi
=
∑d
i=1 σ2
i
∑D
i=1 σ2
i
.
Poznámka 7.2 (Vlastnosti PCA). Mezi všemi ortogonálními projekcemi na d-dimenzionální
podprostory PCA maximalizuje zachovaný rozptyl dat, což je ekvivalentní minimalizaci kvadra-
tické rekonstrukční chyby.
Z redukované reprezentace Y = XcVd získáme zpětnou transformací aproximaci původní cent-
rované datové matice
^Xc = Y V T
d = XcVdV T
d = UdΣdV T
d ∈RN×D,
kde VdV T
d je matice ortogonální projekce na podprostor generovaný prvními d hlavními směry.
PCA tedy minimalizuje kvadrát Frobeniovy normy rozdílu původní centrované datové matice a
její aproximace:
‖Xc −^Xc
‖
2
F =
‖Xc −XcVdV T
d
‖
2
F =
N
∑
i=1
D
∑
j=1
((Xc)ij −( ^Xc)ij
)2.
Podle Eckartovy–Youngovy věty pro optimální aproximaci platí
‖Xc −^Xc
‖
2
F =
D
∑
i=d+1
σ2
i = (N −1)
D
∑
i=d+1
λi.
Rekonstrukční chyba je tedy úměrná rozptylu zachycenému vynechanými hlavními komponen-
tami.
PCA nezaručuje zachování všech párových vzdáleností ani hranic mezi třídami. Volba dimenze
d na základě CEVR je praktickou heuristikou, nikoli univerzálním pravidlem.
37

=== STRANA 4 ===
7.2
Náhodné projekce a zachování vzdáleností
PCA vybírá směry podle konkrétních dat. Při požadavku na přibližné zachování euklidovských
vzdáleností lze využít náhodné projekce, které nevyžadují výpočet hlavních komponent.
Zvolíme náhodnou matici R ∈Rd×D a zobrazíme x ↦→Rx.
Gaussovská projekce. Prvky matice R ∈Rd×D jsou nezávislé s rozdělením Rij ∼N (0, σ2).
Pro každý pevný vektor z ∈RD díky nezávislosti prvků matice R a jejich nulové střední hodnotě
platí
E ∥Rz∥2
2 =
d
∑
i=1
E
[
(
D
∑
j=1
Rijzj
)
]
2
=
d
∑
i=1
D
∑
j=1
z2
j E[R2
ij] = dσ2
D
∑
j=1
z2
j = dσ2 ∥z∥2
2 .
Aby byl čtverec euklidovské normy zachován ve střední hodnotě, musí platit dσ2 = 1. Proto
volíme
Rij ∼N (0, 1/d),
E ∥Rz∥2
2 = ∥z∥2
2 .
Tato rovnost je pouze tvrzením o střední hodnotě: jednotlivá realizace může normu zvětšit nebo
zmenšit. Následující lemma říká více.
Lemma 7.1 (Johnsonovo–Lindenstraussovo lemma). Existuje univerzální konstanta C > 0
taková, že pro každé 0 < ε < 1 a libovolnou konečnou množinu S = {x1, ..., xN}⊂RD, N ≥2,
existuje lineární zobrazení f : RD →Rd s
d ≤min
{
D,
⌈
C ln N
ε2
⌉}
,
pro které pro každé i, j platí
(1 −ε) ∥xi −xj∥2
2 ≤∥f(xi) −f(xj)∥2
2 ≤(1 + ε) ∥xi −xj∥2
2 .
Interpretace lemmatu. Parametr ε omezuje relativní chybu čtverců vzdáleností. Požadujeme-
li poloviční toleranci chyby, řádově potřebujeme čtyřnásobnou cílovou dimenzi. Naproti tomu při
násobném růstu počtu bodů N roste požadovaná dimenze pouze logaritmicky. Lemma neříká, že
každá náhodná matice funguje; vhodně normalizované náhodné konstrukce dávají při dostatečné
cílové dimenzi požadovanou vlastnost s vysokou pravděpodobností.
Achlioptasova projekce. Výpočetně efektivnější alternativou ke gaussovské projekci je kon-
strukce využívající diskrétní rozdělení. Achlioptas navrhl dvě varianty nezávisle generovaných
prvků projekční matice R.
Hustá varianta je definována jako
Rij =
1
√
d
{
+1,
s pravděpodobností 1/2,
−1,
s pravděpodobností 1/2.
Řídká varianta je definována jako
Rij =
√3
d
{
+1,
s pravděpodobností 1/6,
0,
s pravděpodobností 2/3,
−1,
s pravděpodobností 1/6.
V obou případech, stejně jako u gaussovské projekce, platí
E[Rij] = 0,
Var(Rij) = 1
d,
a tedy
E ∥Rz∥2
2 = ∥z∥2
2 .
Obě konstrukce navíc při vhodné volbě cílové dimenze splňují podmínky Johnsonova–Lindenstraussova
lemmatu s vysokou pravděpodobností. Výhodou řídké varianty je, že v průměru dvě třetiny prvků
projekční matice jsou nulové, což snižuje výpočetní náročnost projekce.
38

=== STRANA 5 ===
7.3
NMF: aditivní a potenciálně interpretovatelná reprezentace
V některých úlohách je kromě komprese důležitá také interpretovatelnost nových komponent.
Například v matici dokumentů a četností slov jsou hodnoty nezáporné a dává smysl chápat
dokument jako kombinaci témat.
Definice 7.2 (Nezáporná maticová faktorizace). Pro X ∈RN×D
≥0
hledáme W ∈RN×d
≥0
a H ∈
Rd×D
≥0
tak, aby X ≈WH, například řešením
min
W,H≥0
1
2 ∥X −WH∥2
F .
Řádek W vyjadřuje, v jaké míře se jednotlivé komponenty podílejí na objektu, a řádky H
popisují samotné komponenty. Na rozdíl od PCA zde příspěvky komponent při rekonstrukci
nemohou mít záporné znaménko. To někdy vede k interpretovatelným částem nebo tématům,
ale nezápornost sama o sobě interpretovatelnost nezaručuje.
Poznámka 7.3. Na rozdíl od PCA nejsou komponenty NMF obecně ortogonální ani uspořádané
podle velikosti vysvětleného rozptylu. Faktorizace navíc nemusí být jednoznačná. Komponenty
lze chápat jako základní stavební prvky, z nichž jsou původní objekty sestaveny pomocí nezá-
porných lineárních kombinací.
7.4
Multidimenzionální škálování (MDS)
Dosud jsme vycházeli z původních souřadnic objektů. Někdy však známe pouze vzdálenosti nebo
nepodobnosti mezi objekty, například vzdálenosti mezi městy či rozdíly mezi dokumenty. V ta-
kové situaci lze použít multidimenzionální škálování (MDS), jehož cílem je nalézt reprezentaci
objektů v prostoru nízké dimenze.
Definice 7.3 (Klasické MDS). Vstupem je symetrická matice nepodobností ∆= (δij) s nu-
lovou diagonálou. Klasické MDS hledá eukleidovskou reprezentaci objektů pomocí spektrální
aproximace Gramovy matice získané dvojitým centrováním čtverců nepodobností.
Pro eukleidovské vzdálenosti platí δ2
ij = ∥xi∥2
2 + ∥xj∥2
2 −2xT
i xj.Označme ∆(2) = (δ2
ij) a
J = I −1
N 11T . Dvojitým centrováním ∆(2) získáme matici B = −1
2J∆(2)J.Jsou-li vstupní
nepodobnosti eukleidovskými vzdálenostmi, potom B = XcXT
c , kde Xc je centrovaná datová
matice, a tedy B ⪰0.
Je-li B = QΛQT spektrální rozklad, získáme reprezentaci v nejvýše d dimenzích z nejvýše
d největších kladných vlastních čísel a odpovídajících vlastních vektorů: Y = QdΛ1/2
d
.Klasické
MDS minimalizuje tzv. strain, tedy kvadratickou chybu aproximace Gramovy matice:
Strain(Y ) =
‖B −Y Y T ‖
2
F .
Naproti tomu stress měří přímo rozdíly mezi vstupními nepodobnostmi a vzdálenostmi v redu-
kovaném prostoru:
Stress(Y ) =
∑
i<j
(δij −∥yi −yj∥2
)2 .
Definice 7.4 (Metrické MDS). Metrické MDS hledá reprezentaci Y ∈RN×d minimalizující
stress:
Y ∗= arg
min
Y ∈RN×d
∑
i<j
(δij −∥yi −yj∥2
)2 .
Na rozdíl od klasického MDS jde obecně o nelineární optimalizační úlohu, která nemá uzavřené
spektrální řešení.
39

=== STRANA 6 ===
Pro eukleidovské vstupní vzdálenosti poskytuje klasické MDS stejnou reprezentaci jako PCA
centrovaných dat bez standardizace atributů, až na ortogonální transformaci. Metrické MDS
může dosáhnout menšího stressu, protože jej na rozdíl od PCA přímo minimalizuje.
U obecných nepodobností může mít matice B záporná vlastní čísla, a proto nemusí existovat
body v eukleidovském prostoru s přesně zadanými vzdálenostmi.
Poznámka 7.4 (Nemetrické MDS). Nemetrické MDS neusiluje o zachování konkrétních hodnot
nepodobností, ale především jejich pořadí. Využívá monotónní transformaci vstupních nepodob-
ností a minimalizuje stress vzhledem k transformovaným hodnotám.
7.5
Zakřivená data a geodetické vzdálenosti
Uvažujme body na svinutém pásu papíru (Swiss roll). Dva body na různých závitech mohou být
v okolním euklidovském prostoru blízko, přestože cesta po povrchu pásu mezi nimi je dlouhá.
PCA ani klasické MDS z přímých euklidovských vzdáleností nemusí zachovat vnitřní geometrii
pásu.
Poznámka 7.5. Varieta (manifold) je prostor, který v malém okolí každého svého bodu při-
pomíná eukleidovský prostor určité dimenze. Například kružnice je jednorozměrná varieta a
povrch koule dvourozměrná varieta, přestože jsou oba objekty umístěny v prostoru R3 (kružnici
lze umístit i do R2). Dimenzi variety nazýváme její vnitřní dimenzí.
Definice 7.5 (Geodetická vzdálenost). Geodetická vzdálenost mezi dvěma body na varietě je
infimum délek křivek, které tyto body spojují a leží na varietě. Na zakřivené varietě se může
výrazně lišit od přímé eukleidovské vzdálenosti v okolním prostoru.
Isomap postupuje ve třech krocích: (1) sestaví vážený graf blízkých sousedů, (2) vypočte délky
nejkratších cest jako aproximaci geodetických vzdáleností, (3) použije klasické MDS. Metoda
může odhalit zakřivenou nízkorozměrnou strukturu, je však citlivá na volbu sousedství, zkratkové
hrany a nesouvislost grafu.
7.6
t-SNE a UMAP: zachování lokálních sousedností
Pro vizualizaci tříd či skupin často není nejdůležitější přesná globální vzdálenost, ale to, zda se
blízké objekty zobrazí poblíž sebe. K tomuto účelu slouží mimo jiné metody t-SNE a UMAP. Obě
metody obvykle vytvářejí dvou- nebo trojrozměrné reprezentace a nezaručují věrné zachování
všech původních vzdáleností.
t-SNE: podobnosti jako pravděpodobnosti
Pro každý bod xi vyjadřuje pj|i míru, s níž bychom bod xj vybrali jako jeho souseda:
pj|i =
exp(−∥xi −xj∥2
2 /(2σ2
i ))
∑
ℓ̸=i exp(−∥xi −xℓ∥2
2 /(2σ2
i ))
.
Lokální škála σi se nastavuje tak, aby podmíněné rozdělení mělo zvolenou perplexitu
Perp(Pi) = 2H(Pi),
H(Pi) = −
∑
j̸=i
pj|i log2 pj|i.
Perplexitu lze chápat jako efektivní počet sousedů, nikoli přesně jako jejich počet. Symetrizací
vznikne pij = (pj|i + pi|j)/(2N). V cílovém prostoru se používá podobnost s těžkými chvosty
qij =
(1 + ∥yi −yj∥2
2)−1
∑
k̸=ℓ(1 + ∥yk −yℓ∥2
2)−1 ,
i̸ = j,
40

=== STRANA 7 ===
a minimalizuje se Kullbackova–Leiblerova divergence
DKL(P∥Q) =
∑
i̸=j
pij log pij
qij
.
Těžké chvosty pomáhají řešit crowding problem: v nízké dimenzi není dostatek prostoru, aby
všechny původně středně vzdálené body zůstaly v odpovídajících vzdálenostech. Optimalizace
upřednostňuje zachování silných sousedských vztahů.
UMAP: sousednosti jako vážený graf
UMAP nejprve sestrojí graf nejbližších sousedů. Pro každé okolí nastaví lokální škálu, aby vzdá-
lenosti vyjadřovaly srovnatelnou sílu vazeb. Jednoduchý zápis orientované lokální váhy je
wi→j = exp
(
−max{0, δij −ρi}
σi
)
,
wij = wi→j + wj→i −wi→jwj→i.
Parametr ρi odpovídá lokálnímu posunu a σi lokálnímu měřítku. V cílovém prostoru se používá
podobnost
qij =
1
1 + a ∥yi −yj∥2b
2
,
a, b > 0.
Souřadnice se hledají tak, aby silné vazby zůstaly silné a současně nevznikalo příliš falešných
sousedností; tomu odpovídá optimalizace založená na binární křížové entropii (resp. ekvivalentní
Bernoulliho KL divergenci až na konstantu). Implementace využívají vzorkování hran a nega-
tivních dvojic.
Poznámka 7.6 (Interpretace výsledků t-SNE a UMAP). Metody t-SNE a UMAP upřednostňují
zachování lokálních sousedností před přesným zachováním globálních vzdáleností. Vzdálenosti
mezi vizuálně oddělenými skupinami, jejich relativní velikosti ani hustoty v nízkorozměrné re-
prezentaci proto nelze obecně považovat za věrný obraz odpovídajících vlastností původních
dat.
Samotná existence vizuálně oddělených skupin není důkazem, že v původním prostoru existují
stejně dobře oddělené shluky.
7.7
Srovnání metod na datech Swiss Roll
Datová množina Swiss Roll představuje body na svinuté dvourozměrné ploše vložené do trojroz-
měrného prostoru. Její vnitřní dimenze je dvě, ačkoli každý bod je popsán třemi souřadnicemi.
Body na sousedních závitech mohou mít malou euklidovskou vzdálenost, ale značnou vzdálenost
měřenou podél plochy. Tato vlastnost umožňuje porovnat lineární projekci, zachování euklidov-
ských vzdáleností, geodetickou geometrii a lokální sousednosti.
Na obrázku 6 PCA zachovává směry největšího rozptylu, nikoli parametrizaci svinuté plochy.
Klasické MDS vychází z přímých euklidovských vzdáleností. Isomap se prostřednictvím nejkrat-
ších cest v grafu sousednosti snaží aproximovat vzdálenosti podél plochy a vytváří její přibližně
rozvinutou reprezentaci. t-SNE a UMAP zdůrazňují lokální sousednosti, proto jejich výsledné
souřadnice nelze chápat jako věrné měřítko globálních geodetických vzdáleností.
41

=== STRANA 8 ===
Obrázek 6: Původní trojrozměrná data Swiss Roll a jejich dvourozměrné reprezentace získané
metodami PCA, klasické MDS, Isomap, t-SNE a UMAP. Barva bodů vyjadřuje polohu podél
svinuté plochy. Rozdílné měřítko os jednotlivých reprezentací není přímo srovnatelné.
7.8
Srovnání metod
Metoda
Co upřednostňuje
Typické použití a omezení
PCA
Rozptyl, lineární rekonstrukci
Komprese; citlivost na škálování a neli-
nearitu
Náhodná projekce
Přibližné párové L2 vzdálenosti
Rychlé
zmenšení
dimenze;
náhodná
chyba
NMF
Nezáporné aditivní komponenty
Témata a nezáporné signály; lokální mi-
nima
Klasické MDS
Aproximaci Gramovy matice (strain)
Matice nepodobností; spektrální řešení
Metrické MDS
Zachování párových vzdáleností (stress)
Matice nepodobností; iterativní optima-
lizace, lokální minima
Isomap
Geodetické vzdálenosti
Zakřivená data; citlivost na graf soused-
nosti
t-SNE
Lokální pravděpodobnostní sousednosti
Vizualizace;
globální
odstupy
nejsou
věrné
UMAP
Lokální vážené sousednosti
Vizualizace a embedding; závislost na
parametrech
42
