=== STRANA 1 ===
8
Entropie a vzájemná informace
Informační teorie poskytuje nástroje pro měření nejistoty (entropie), statistické závislosti (vzá-
jemná informace) a rozdílů mezi pravděpodobnostními rozděleními (KL-divergence). Entropii
a vzájemnou informaci lze na rozdíl od rozptylu a Pearsonovy korelace použít i pro nominální
kategoriální veličiny. Uplatňují se při kompresi dat, výběru příznaků, konstrukci rozhodovacích
stromů a učení pravděpodobnostních modelů.
8.1
Vlastní informace a Shannonova entropie
V této kapitole uvažujeme diskrétní náhodné veličiny s konečnými množinami hodnot. Pro ve-
ličinu X s množinou hodnot X označme pX(x) = P(X = x), kde pX(x) ≥0, ∑
x∈X pX(x) = 1.
Méně pravděpodobný výsledek přináší více informace. Jistý výsledek nepřináší žádnou novou
informaci a informace nezávislých výsledků se sčítají. Těmto požadavkům odpovídá funkce
ι(p) = −log2 p,
p ∈(0; 1].
Pro nezávislé výsledky s pravděpodobnostmi p a q skutečně platí ι(pq) = ι(p) + ι(q).
Definice 8.1. Vlastní informace výsledku x s pX(x) > 0 je
ιX(x) = ι(pX(x)) = −log2 pX(x).
Jednotkou je bit. Pro nemožný výsledek lze formálně položit ιX(x) = +∞.
Definice 8.2. Shannonova entropie je střední hodnota vlastní informace:
H(X) = E[ιX(X)] = −
∑
x
pX(x) log2 pX(x),
kde 0 log2 0 = 0 podle limity. Entropie vyjadřuje průměrnou nejistotu před pozorováním vý-
sledku. Při použití přirozeného logaritmu je jednotkou nat.
Příklad 8.1 (Hod kostkou). Nechť Z je výsledek hodu spravedlivou šestistěnnou kostkou. Každý
výsledek má vlastní informaci log2 6 ≈2,585 bitu, takže také H(Z) = log2 6. Pro binární kód s
pevnou délkou potřebujeme ⌈log2 6⌉= 3 bity.
Sledujme nyní pouze veličinu Y = 1{Z=6}, tedy indikátor výskytu šestky. Platí pY (1) = 1/6,
pY (0) = 5/6. Vlastní informace výsledků jsou
ιY (1) = log2 6 ≈2,585,
ιY (0) = log2(6/5) ≈0,263.
Jejich vážený průměr je
H(Y ) = −1
6 log2
1
6 −5
6 log2
5
6 ≈0,650 bitu.
Pro Bernoulliho veličinu s parametrem p definujeme binární entropickou funkci
h(p) = −p log2 p −(1 −p) log2(1 −p).
Platí h(0) = h(1) = 0 a maximum h(1/2) = 1. Obr. 7 ukazuje rozdíl mezi vlastní informací
a entropií. Entropie se nemění při jednoznačném přeznačení výsledků, může se však snížit při
jejich slučování.
43

=== STRANA 2 ===
0
1
6
1
2
5
6
1
0
1
2
3
4
0,263
2,585
p
ι(p) [bit]
(a) Vlastní informace výsledku
0
1
6
1
2
5
6
1
0
0,25
0,5
0,75
1
0,650
p
h(p) [bit]
(b) Entropie Bernoulliho rozdělení
Obrázek 7: Vlastní informace a entropie při sledování náhodného jevu „padla šestka“. Vlevo jsou
vyznačeny vlastní informace výsledků „padla šestka“ (p = 1/6) a „nepadla šestka“ (p = 5/6).
Vpravo jsou vyznačeny odpovídající hodnoty binární entropie h(1/6) = h(5/6) ≈0,650 bitu.
Tečkované čáry znázorňují souřadnice zvýrazněných bodů.
Věta 8.1 (Meze Shannonovy entropie). Pro náhodnou veličinu X s konečnou množinou hodnot
X, kde |X|= m, platí
0 ≤H(X) ≤log2 m.
Dolní meze je dosaženo právě pro jistý výsledek, horní právě pro rovnoměrné rozdělení.
Příklad 8.2 (Entropie a rozptyl). Uvažujme veličiny X a Y , kde
P(X = 0) = P(X = 1) = 1
2,
P(Y = 0) = P(Y = 100) = 1
2.
V obou případech jsou výsledky stejně pravděpodobné, proto H(X) = H(Y ) = 1 bit. Rozptyly
jsou však rozdílné:
Var(X) = 1
4,
Var(Y ) = 2500.
Rozptyl zohledňuje také číselnou vzdálenost hodnot, zatímco entropie závisí pouze na jejich
pravděpodobnostech.
8.2
Sdružená a podmíněná entropie
Pro dvě náhodné veličiny označme p(x, y) = P(X = x, Y = y) jejich sdruženou pravděpodob-
nostní funkci. Marginální a podmíněné pravděpodobnosti získáme jako
pX(x) =
∑
y
p(x, y),
pY (y) =
∑
x
p(x, y),
p(y |x) = p(x, y)
pX(x) ,
kde poslední vztah platí pro pX(x) > 0.
Pro pevnou hodnotu x tvoří pravděpodobnosti p(y |x) pro všechny možné hodnoty y podmíněné
pravděpodobnostní rozdělení veličiny Y při X = x.
Při práci s empirickými daty lze sdružené četnosti hodnot dvou kategoriálních veličin uspořádat
do kontingenční tabulky (angl. contingency table). Nechť veličina X nabývá hodnot x1, ..., xr
a veličina Y hodnot y1, ..., ys.
44

=== STRANA 3 ===
X\Y
y1
y2
· · ·
ys
Celkem
x1
n11
n12
· · ·
n1s
n1·
x2
n21
n22
· · ·
n2s
n2·
...
...
...
...
...
...
xr
nr1
nr2
· · ·
nrs
nr·
Celkem
n·1
n·2
· · ·
n·s
N
Hodnota nij představuje sdruženou četnost výskytu dvojice (xi, yj). Řádkové a sloupcové součty
ni· =
s
∑
j=1
nij,
n·j =
r
∑
i=1
nij
představují marginální (okrajové) četnosti. Celkový počet pozorování je N = ∑r
i=1
∑s
j=1 nij.
Vydělením četností hodnotou N získáme empirické sdružené a marginální pravděpodobnosti.
Definice 8.3 (Sdružená a podmíněná entropie). Sdružená entropie měří nejistotu o dvojici
výsledků:
H(X, Y ) = −
∑
x,y
p(x, y) log2 p(x, y).
Podmíněná entropie při konkrétní hodnotě X = x, kde pX(x) > 0, je
H(Y |X = x) = −
∑
y
p(y |x) log2 p(y |x).
Podmíněná entropie H(Y |X) vyjadřuje průměrnou zbývající nejistotu o Y při znalosti X:
H(Y |X) =
∑
x:pX(x)>0
pX(x)H(Y |X = x).
Příklad 8.3 (Sudost a výskyt šestky). Vraťme se k hodu spravedlivou šestistěnnou kostkou.
Nechť Z označuje výsledek hodu a Y = 1{Z=6}indikátor výskytu šestky. Přidáme indikátor
sudosti X = 1{Z∈{2;4;6}}. Sdružené a marginální rozdělení jsou
Y = 0
Y = 1
pX(x)
X = 0
3/6
0
3/6
X = 1
2/6
1/6
3/6
pY (y)
5/6
1/6
1
Platí H(X) = 1 a H(Y ) ≈0,650. Pokud padlo liché číslo, šestka je vyloučena; pokud padlo sudé
číslo, má šestka pravděpodobnost 1/3. Proto
H(Y |X = 0) = 0,
H(Y |X = 1) = h(1/3) ≈0,918.
Průměrná zbývající nejistota je: H(Y |X) = 1
2 · 0 + 1
2h(1/3) ≈0,459.Sdružená entropie je:
H(X, Y ) = −1
2 log2
1
2 −1
3 log2
1
3 −1
6 log2
1
6 ≈1,459.
Věta 8.2 (Řetízkové pravidlo).
H(X, Y ) = H(X) + H(Y |X) = H(Y ) + H(X |Y ).
Celkovou nejistotu tedy můžeme rozložit na nejistotu o první veličině a zbývající nejistotu o
druhé. Pro nezávislé veličiny platí H(Y |X) = H(Y ), a tedy H(X, Y ) = H(X) + H(Y ).
45

=== STRANA 4 ===
Odhad pravděpodobností z dat.
Při práci s reálnými daty obvykle neznáme skutečná
pravděpodobnostní rozdělení. Pravděpodobnosti proto odhadujeme pomocí relativních četností.
Z kontingenční tabulky sestavené pro N párových pozorování získáme odhady
^p(xi, yj) = nij
N ,
^pX(xi) = ni·
N ,
^pY (yj) = n·j
N .
Pro ni· > 0, resp. n·j > 0, získáme odhady podmíněných pravděpodobností
^p(yj |xi) = nij
ni·
,
^p(xi |yj) = nij
n·j
.
Dosazením těchto odhadů do příslušných vztahů získáme empirické hodnoty informačních měr.
8.3
Křížová entropie a Kullbackova–Leiblerova divergence
Skutečné pravděpodobnostní rozdělení P často neznáme a nahrazujeme je modelovým rozděle-
ním Q na stejné množině výsledků. Potřebujeme posoudit, jak dobře model skutečné rozdělení
vystihuje. Entropii rozdělení P označíme H(P).
Definice 8.4. Křížová entropie je očekávaná logaritmická ztráta modelu Q při výsledcích z
rozdělení P:
H×(P, Q) = −
∑
x
P(x) log2 Q(x).
Informaci −log2 Q(x) určujeme podle modelu, ale průměrujeme ji podle skutečných pravděpo-
dobností P(x). Pro správný model platí H×(P, P) = H(P).
Definice 8.5. Kullbackova–Leiblerova divergence (KL-divergence) měří dodatečnou loga-
ritmickou ztrátu způsobenou použitím modelu Q namísto skutečného rozdělení P:
DKL(P ∥Q) = H×(P, Q) −H(P) =
∑
x:P (x)>0
P(x) log2
P(x)
Q(x).
KL-divergence je nezáporná a je nulová právě pro P = Q. Není metrikou, protože obecně není
symetrická a nesplňuje trojúhelníkovou nerovnost. Členy s P(x) = 0 nepřispívají k součtům.
Pokud P(x) > 0 a Q(x) = 0, jsou křížová entropie i KL-divergence nekonečné.
Příklad 8.4 (Nesprávný model). Vraťme se k hodu spravedlivou šestistěnnou kostkou a sledujme
pouze to, zda padla šestka. Náhodná veličina Y nabývá dvou hodnot: Y = 0, pokud šestka
nepadla, a Y = 1, pokud padla.
Předpokládejme, že model Q nesprávně považuje oba výsledky za stejně pravděpodobné.
y
Význam
P(y)
Q(y)
0
Nepadla šestka
5/6
1/2
1
Padla šestka
1/6
1/2
Z příkladu s indikátorem šestky víme, že H(P) ≈0,650 bitu. Model Q přiřazuje oběma výsled-
kům informaci −log2(1/2) = 1 bit, proto
H×(P, Q) = 5
6 · 1 + 1
6 · 1 = 1 bit.
Dodatečná logaritmická ztráta nesprávného modelu je tedy v průměru
DKL(P ∥Q) ≈1 −0,650 = 0,350 bitu na výsledek.
46

=== STRANA 5 ===
Využití při strojovém učení.
Protože H×(P, Q) = H(P)+DKL(P ∥Q) a H(P) nezávisí na
modelu, minimalizací křížové entropie minimalizujeme také KL-divergenci. Při klasifikaci model
předpovídá pravděpodobnosti qj jednotlivých tříd. Pro objekt se skutečnou třídou c a indikátory
pj = 1{j=c}je ztráta
L = −
∑
j
pj log2 qj = −log2 qc.
Nízká pravděpodobnost správné třídy je silně penalizována: pro qc = 0,9 je ztráta přibližně 0,152,
pro qc = 0,1 již 3,322. Při trénování minimalizujeme průměrnou ztrátu přes trénovací objekty.
Obdobně se učí jazykové modely předpovídat další token. V implementacích se běžně používá
přirozený logaritmus, který mění pouze měřítko ztráty.
8.4
Vzájemná informace
Definice 8.6. Vzájemná informace (angl. Mutual Information, MI) měří průměrné snížení
nejistoty o jedné veličině při znalosti druhé:
I(X; Y ) = H(Y ) −H(Y |X)
= H(X) −H(X |Y )
= H(X) + H(Y ) −H(X, Y ).
Vzájemnou informaci lze chápat také jako odchylku od nezávislosti. Porovnáváme skutečné sdru-
žené rozdělení s rozdělením, které by vzniklo při nezávislosti veličin:
I(X; Y ) = DKL(PXY ∥PXPY ) =
∑
x,y:p(x,y)>0
p(x, y) log2
p(x, y)
pX(x)pY (y).
Vzájemná informace je symetrická, platí 0 ≤I(X; Y ) ≤min{H(X), H(Y )}a je nulová právě
pro nezávislé veličiny. Pokud lze Y jednoznačně určit z X (s pravděpodobností jedna), platí
I(X; Y ) = H(Y ).
Znalost X snižuje nejistotu o Y v průměru, nikoli nutně pro každou konkrétní hodnotu X = x.
V příkladu s kostkou je například H(Y |X = 1) > H(Y ).
Vztahy mezi entropiemi jednotlivých veličin, sdruženou a podmíněnými entropiemi a vzájemnou
informací znázorňuje obr. 8.
H(X |Y )
I(X; Y )
H(Y |X)
H(X)
H(Y )
H(X, Y )
Obrázek 8: Informační diagram pro dvě náhodné veličiny. Překryv odpovídá vzájemné informaci.
Oblasti jsou schematické, nikoli v měřítku.
Normalizovaná vzájemná informace.
Protože horní mez vzájemné informace závisí na
entropiích porovnávaných veličin, používá se často její normalizovaná varianta (angl. Normalized
47

=== STRANA 6 ===
Mutual Information, NMI). Jednou z běžných normalizací je
NMI(X, Y ) =
2I(X; Y )
H(X) + H(Y ),
pokud H(X) + H(Y ) > 0.
Hodnoty NMI leží v intervalu [0; 1]. Hodnota 0 odpovídá nezávislým veličinám, hodnota 1 zna-
mená, že znalost jedné veličiny umožňuje jednoznačně určit hodnotu druhé a naopak.
NMI se často využívá při porovnávání výsledků shlukování nebo detekce komunit. Náhodné
veličiny X a Y v tomto případě reprezentují příslušnost náhodně vybraného objektu ke shlukům
ve dvou porovnávaných rozděleních. NMI nezávisí na označení jednotlivých shluků.
Příklad 8.5 (Vzájemná informace a její normalizace). Vraťme se k příkladu s hodem spravedli-
vou šestistěnnou kostkou, kde X je indikátor sudosti a Y indikátor výskytu šestky. Z předchozích
výpočtů víme, že
H(X) = 1,
H(Y ) ≈0,650,
H(Y |X) ≈0,459.
Vzájemná informace je tedy
I(X; Y ) = H(Y ) −H(Y |X) ≈0,650 −0,459 = 0,191 bitu.
Znalost sudosti výsledku snižuje nejistotu o výskytu šestky v průměru o 0,191 bitu.
Normalizovaná vzájemná informace je
NMI(X, Y ) =
2I(X; Y )
H(X) + H(Y ) ≈2 · 0,1909
1 + 0,6500 ≈0,231.
Veličiny tedy nejsou nezávislé, ale znalost hodnoty jedné z nich neumožňuje vždy jednoznačně
určit hodnotu druhé. Na rozdíl od MI je NMI bezrozměrná.
Vzájemná informace a korelace.
Pearsonova korelace zachycuje lineární asociaci, zatímco
vzájemná informace (MI) zachycuje obecnou statistickou závislost.
Příklad 8.6 (Nelineární závislost). Nechť X je rovnoměrná na {−1, 0, 1}a Y = X2. Pearsonova
korelace je nulová, přesto je Y jednoznačně určena hodnotou X. Proto
I(X; Y ) = H(Y ) = h(1/3) ≈0,9183 bitu.
Nulová korelace tedy nezaručuje nezávislost.
Korelace má pevný rozsah [−1, 1] a rozlišuje znaménko lineární asociace. MI je nezáporná, její
horní mez závisí na entropiích a znaménko asociace nerozlišuje. Je použitelná i pro kategorické
veličiny, ale její odhad může být náročnější.
MI se využívá při výběru příznaků, hodnocení reprezentací a porovnávání shlukování. V rozho-
dovacím stromu je informační zisk rozdělení S (např. podle podmínky X ≤t) vzhledem k cílové
třídě Y roven I(S; Y ) = H(Y ) −H(Y |S).
Při malém vzorku může být v důsledku výběrové variability empirická MI kladná i pro nezávislé
veličiny.
48

=== STRANA 7 ===
8.5
Entropie a bezztrátová komprese
Uvažujme zdroj generující posloupnosti symbolů z množiny {x1, ..., xm}s pravděpodobnostmi
výskytu p1, ..., pm. Cílem bezztrátové komprese je zakódovat tyto posloupnosti pomocí co
nejmenšího počtu bitů při zachování možnosti jejich jednoznačné rekonstrukce. Častějším sym-
bolům proto přiřazujeme kratší kódová slova, méně častým symbolům delší.
Jednoznačnou dekódovatelnost zaručuje prefixový kód, v němž žádné kódové slovo není prefi-
xem jiného. Posloupnost tak lze dekódovat průběžně bez oddělovačů.
Označme li délku kódového slova symbolu xi. Minimalizujeme průměrnou délku kódového slova
L =
m
∑
i=1
pili.
Pro posloupnost N symbolů se stejným marginálním rozdělením je očekávaná celková délka kódu
NL. Dolní mez hodnoty L určuje entropie zdroje.
Věta 8.3 (Meze průměrné délky kódu). Pro konečný zdroj s alespoň dvěma symboly kladné
pravděpodobnosti platí pro každý jednoznačně dekódovatelný binární symbolový kód L ≥H(X).
Existuje prefixový kód splňující
H(X) ≤L < H(X) + 1.
Huffmanův algoritmus konstruuje prefixový kód s minimální průměrnou délkou. Opakovaně
spojuje dva uzly s nejmenšími pravděpodobnostmi do nového uzlu ohodnoceného jejich součtem,
až vznikne kořen binárního stromu. Hrany označíme 0 a 1; cesta od kořene k listu určuje kódové
slovo příslušného symbolu.
Příklad 8.7 (Entropie a Huffmanův kód). Pro symboly a, b, c, d, e s pravděpodobnostmi
0,40; 0,25; 0,15; 0,12; 0,08 proběhnou sloučení
0,08 + 0,12 = 0,20,
0,15 + 0,20 = 0,35,
0,25 + 0,35 = 0,60,
0,40 + 0,60 = 1.
Symbol
a
b
c
d
e
Pravděpodobnost
0,40
0,25
0,15
0,12
0,08
Kód
0
10
110
1110
1111
Délka
1
2
3
4
4
Průměrná délka kódového slova je: L = 0,40 · 1 + 0,25 · 2 + 0,15 · 3 + 0,12 · 4 + 0,08 · 4 = 2,15.
Entropii zdroje vypočítáme z původního rozdělení symbolů:
H(X) = −
∑
i
pi log2 pi
= −(0,40 log2 0,40 + 0,25 log2 0,25
+ 0,15 log2 0,15 + 0,12 log2 0,12
+ 0,08 log2 0,08) ≈2,0979.
Kód s pevnou délkou vyžaduje ⌈log2 5⌉= 3 bity na symbol. Huffmanův kód potřebuje v průměru
2,15 bitu na symbol, dosahuje tedy úspory 28,3 % a blíží se entropické dolní mezi.
Shrnutí.
Vlastní informace popisuje překvapivost výsledku, entropie její očekávanou hodnotu,
podmíněná entropie zbývající nejistotu a vzájemná informace její průměrné snížení. Křížová en-
tropie měří očekávanou logaritmickou ztrátu modelu a KL-divergence její nárůst oproti správ-
nému rozdělení. Entropie současně určuje dolní mez průměrné délky jednoznačně dekódovatel-
ného symbolového kódu.
49
