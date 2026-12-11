# 6 Dimenze, prokletí dimenzionality a geometrie vysokých rozměrů

> Zdroj: ProkletiDimenzionality_7.pdf

Při práci s moderními daty se běžně setkáváme s vektory v prostorech o stovkách až milionech dimenzí. Přestože více příznaků teoreticky přináší více informací, geometrické a pravděpodobnostní vlastnosti vysokodimenzionálních prostorů se zásadně liší od naší trojrozměrné zkušenosti. Tato kapitola popisuje jevy souhrnně označované jako **prokletí dimenzionality** (*Curse of Dimensionality*) a jejich dopady na algoritmy strojového učení a analýzy dat. Zaměříme se především na geometrii náhodných bodů, koncentraci vzdáleností a na důsledky, které tyto vlastnosti mají pro vyhledávání, shlukování a detekci anomálií. Metody redukce dimenzionality budou předmětem následující kapitoly.

## 6.1 Geometrie a matematická úskalí vysokých dimenzí

### Poznámka 6.1 (Eulerova gama funkce)

Pro reálná čísla $z > 0$ je Eulerova gama funkce $\Gamma(z)$ definována nevlastním integrálem:

$$\Gamma(z) = \int_0^\infty t^{z-1} e^{-t} \, dt.$$

Platí $\Gamma(z + 1) = z\Gamma(z)$. Pro celá kladná čísla platí $\Gamma(n) = (n - 1)!$, $\Gamma(1/2) = \sqrt{\pi}$ a pro polocelá čísla $\Gamma\left(n + \frac{1}{2}\right) = \frac{(2n - 1)!!}{2^n}\sqrt{\pi}$, kde $m!!$ značí dvojitý faktoriál ($m!! = m \cdot (m - 2) \cdot \dots \cdot 1$).

### Definice 6.1 ($D$-dimenzionální koule)

Pro $r > 0$ označme

$$K_D(r) = \{\mathbf{x} \in \mathbb{R}^D : \|\mathbf{x}\|_2 \le r\}$$

uzavřenou $D$-dimenzionální kouli se středem v počátku a poloměrem $r$.

### Definice 6.2 ($D$-dimenzionální hyperkrychle)

Množinu

$$C_D(r) = [-r, r]^D$$

nazýváme soustřednou $D$-dimenzionální hyperkrychlí o hraně délky $2r$. Koule $K_D(r)$ je vepsána do hyperkrychle $C_D(r)$.

### Věta 6.1 (Objem koule a hyperkrychle)

Objemy uvedených množin jsou dány vztahy

$$V(K_D(r)) = \frac{\pi^{D/2}}{\Gamma\left(\frac{D}{2} + 1\right)} r^D, \qquad V(C_D(r)) = (2r)^D.$$

### Věta 6.2 (Limitní chování objemu koule)

Pro libovolný pevný poloměr $r > 0$ konverguje objem $D$-dimenzionální koule pro $D \to \infty$ k nule: $\lim_{D \to \infty} V(K_D(r)) = 0$.

### Poznámka 6.2 (Maximum objemu jednotkové koule)

Objem jednotkové koule nejprve s rostoucí dimenzí roste, dosahuje celočíselného maxima pro $D = 5$ a poté konverguje k nule (viz. obrázek 4).

### Příklad 6.1 (Koncentrace objemu a paradox vysokých dimenzí)

Srovnejme objem (Lebesgueovu míru) jednotkové hyperkoule $K_D(1)$ a jí opsané hyperkrychle $C_D(1) = [-1, 1]^D$ v prostoru $\mathbb{R}^D$ pro $D \in \mathbb{N}$, kde $V(C_D) = 2^D$:

- $D = 2$: $V(C_2) = 4$, $V(K_2) = \pi \approx 3{,}14$. Poměr objemů je přibližně $78{,}5\ \%$.
- $D = 3$: $V(C_3) = 8$, $V(K_3) = \frac{4}{3}\pi \approx 4{,}19$. Poměr objemů je přibližně $52{,}3\ \%$.

[Obr. 4: Závislost objemu $D$-dimenzionální jednotkové koule $K_D(1)$ na počtu dimenzí $D$ pro $D = 1, \dots, 20$. Objem $V_D = V(K_D)$ nejprve roste od $V_1 = 2$ přes $V_2 \approx 3{,}14$, $V_3 \approx 4{,}19$, $V_4 \approx 4{,}93$ až k maximu $V_5 \approx 5{,}26$, a poté pro $D \ge 6$ ($V_6 \approx 5{,}17$ atd.) klesá k nule.]

- $D = 10$: $V(C_{10}) = 1024$, $V(K_{10}) = \frac{\pi^5}{120} \approx 2{,}55$. Poměr objemů klesá na přibližně $0{,}25\ \%$.
- $D = 100$: V důsledku Gamma funkce ve jmenovateli vzorce pro $V(K_D)$ je poměr objemů řádu $\mathcal{O}\left(10^{-70}\right)$.

**Geometrické a pravděpodobnostní důsledky:** Podíl objemu hyperkrychle připadající na vepsanou jednotkovou kouli konverguje pro $D \to \infty$ k nule. Nechť $\mathbf{x} = (X_1, \dots, X_D)$ je náhodný vektor s rovnoměrným rozdělením na hyperkrychli $C_D(1)$. Pravděpodobnost, že náhodný bod padne do jednotkové koule, konverguje k nule ($P(X_D \in K_D(1)) \to 0$). Jednotková koule je tedy ve vysokých dimenzích asymptoticky prázdná.

Poloha náhodných bodů vykazuje v limitě duální chování v závislosti na zvolené metrice:

1. **Slupka hyperkrychle (norma $\ell_\infty$):** Aby bod ležel ve vnitřní části krychle vzdálené alespoň $\varepsilon > 0$ od stěn, muselo by platit $|X_i| \le 1 - \varepsilon$ pro všechna $i$. Pravděpodobnost tohoto jevu je $(1 - \varepsilon)^D \to 0$. Pro libovolně malé $\varepsilon > 0$ tedy bod s pravděpodobností konvergující k $1$ leží v tenké vnější „slupce“ hyperkrychle.
2. **Slupka větší hyperkoule (norma $\ell_2$):** Euklidovská vzdálenost od středu splňuje $\|\mathbf{x}\|_2^2 = \sum_{i=1}^D X_i^2$. Protože složky jsou nezávislé a $\mathbb{E}[X_i^2] = \frac{1}{3}$, podle zákona velkých čísel euklidovská norma náhodného bodu s rostoucí dimenzí konverguje k hodnotě $\sqrt{\frac{D}{3}}$.

**Závěr:** Náhodné body z hyperkrychle se pro $D \to \infty$ s pravděpodobností blížící se $1$ koncentrují v průniku dvou oblastí: leží v těsné blízkosti stěn hyperkrychle a zároveň v tenké sférické slupce úplně jiné, mnohem větší hyperkoule o poloměru $R \approx \sqrt{\frac{D}{3}}$. Hmota se tak zcela stahuje ze středu do vnějších vrstev a vzdálených rohů krychle.

[Obr. 5: Geometrická ilustrace růstu vzdálenosti rohů $D$-dimenzionální krychle o hraně $1$ (poloprůhledná tyrkysová) vůči $D$-dimenzionální jednotkové kouli (modrá) pro $D \in \{2, \dots, 10\}$ (zobrazeny případy $D = 2, 3, 4, 5, 6, 7, 8, 10$ s vyznačenými délkami $\sqrt{2}, \sqrt{3}, \sqrt{4}, \sqrt{5}, \sqrt{6}, \sqrt{7}, \sqrt{8}, \sqrt{10}$). Pro $D = 4$ leží rohy krychle na hranici koule ($\sqrt{4}/2 = 1$), pro $D \ge 5$ ji přesahují.]

## 6.2 Koncentrace normy a ortogonalita ve vysokých dimenzích

Chování a geometrické vlastnosti náhodných vektorů ve vysokých dimenzích $D$ zásadně závisí na způsobu jejich generování a pravděpodobnostním rozdělení jejich složek. Uvažujme následující tři situace:

- **1. Obecný náhodný vektor (např. standardní normální rozdělení $\mathcal{N}(0, 1)$):** Nechť složky $X_i$ náhodného vektoru $\mathbf{x} \in \mathbb{R}^D$ jsou nezávislé a stejně rozdělené náhodné veličiny s konečným druhým momentem $\mathbb{E}[X_i^2] = 1$. **Zákon velkých čísel** (konkrétně jeho slabá forma pro aritmetické průměry nezávislých veličin) zaručuje, že průměr konverguje v pravděpodobnosti k teoretické střední hodnotě:

  $$\frac{\|\mathbf{x}\|_2^2}{D} = \frac{1}{D} \sum_{i=1}^{D} X_i^2 \xrightarrow{P} \mathbb{E}[X_i^2] = 1, \qquad \frac{\|\mathbf{x}\|_2}{\sqrt{D}} \xrightarrow{P} 1.$$

  Typická vzdálenost vektoru od počátku tedy roste jako $\sqrt{D}$. Pravděpodobnostní hmota se soustřeďuje do tenké sférické slupky kolem poloměru přibližně $\sqrt{D}$, jejíž relativní tloušťka vzhledem k poloměru s rostoucí dimenzí klesá.

- **2. Vnitřek jednotkové krychle $[0, 1]^D$ ($X_i \sim U(0, 1)$):** Pro nezávislé složky s rovnoměrným rozdělením na intervalu $[0, 1]$ získáme druhý moment přímým výpočtem pomocí integrálu hustoty pravděpodobnosti:

  $$\mathbb{E}[X_i^2] = \int_0^1 x^2 \cdot 1 \, dx = \left[ \frac{x^3}{3} \right]_0^1 = \frac{1}{3}.$$

  Odtud pro normu plyne $\|\mathbf{x}\|_2 / \sqrt{D} \xrightarrow{P} 1/\sqrt{3}$, takže typická norma roste jako $\sqrt{D/3}$. Vzhledem k nezáporným souřadnicím leží všechny vektory v prvním ortantu. Pro dva nezávislé náhodné vektory $\mathbf{x}, \mathbf{y}$ z tohoto rozdělení konverguje kosinová podobnost k podílu středních hodnot:

  $$\cos(\mathbf{x}, \mathbf{y}) = \frac{\frac{1}{D}\mathbf{x}^T \mathbf{y}}{\frac{\|\mathbf{x}\|_2}{\sqrt{D}} \frac{\|\mathbf{y}\|_2}{\sqrt{D}}} \xrightarrow{P} \frac{\mathbb{E}[X_i Y_i]}{\sqrt{\mathbb{E}[X_i^2]\mathbb{E}[Y_i^2]}} = \frac{\mathbb{E}[X_i]\mathbb{E}[Y_i]}{\sqrt{\mathbb{E}[X_i^2]\mathbb{E}[Y_i^2]}}.$$

  V čitateli dostáváme součin nezávislých středních hodnot $\mathbb{E}[X_i]\mathbb{E}[Y_i] = \left(\frac{1}{2}\right) \cdot \left(\frac{1}{2}\right) = \frac{1}{4}$ (neboť $\mathbb{E}[X_i] = 1/2$ pro $U(0, 1)$). Ve jmenovateli pak máme odmocninu ze součinu druhých momentů $\sqrt{\frac{1}{3} \cdot \frac{1}{3}} = \frac{1}{3}$. Celkově tedy vychází:

  $$\frac{1/4}{1/3} = \frac{3}{4}.$$

  Náhodné vektory z jednotkové krychle ve vysoké dimenzi nevykazují ortogonalitu; jejich kosinová podobnost se soustřeďuje kolem hodnoty $0{,}75$.

- **3. Povrch jednotkové sféry $S^{D-1}$ (rovnoměrný výběr):** Nechť $\mathbf{u}, \mathbf{v}$ jsou dva nezávislé vektory vybrané rovnoměrně z povrchu jednotkové sféry, takže $\|\mathbf{u}\|_2^2 = \sum_{i=1}^D u_i^2 = 1$. Z důvodu úplné rotační sférové symetrie mají všechny složky nulovou střední hodnotu ($\mathbb{E}[u_i] = 0$) a stejný druhý moment. Aplikací střední hodnoty na normu dostáváme:

  $$\sum_{i=1}^{D} \mathbb{E}[u_i^2] = 1 \implies \mathbb{E}[u_i^2] = \frac{1}{D}.$$

  Pro skalární součin platí $\mathbb{E}[\mathbf{u}^T \mathbf{v}] = \sum \mathbb{E}[u_i]\mathbb{E}[v_i] = 0$. Pro jeho kvadrát díky nezávislosti a vymizení křížových členů ($i \ne j$) dostáváme:

  $$\mathbb{E}[(\mathbf{u}^T \mathbf{v})^2] = \sum_{i=1}^{D} \mathbb{E}[u_i^2]\mathbb{E}[v_i^2] = \sum_{i=1}^{D} \frac{1}{D} \cdot \frac{1}{D} = \frac{1}{D}.$$

  Z Čebyševovy nerovnosti vyplývá, že

  $$P\left(|\mathbf{u}^T \mathbf{v}| > \varepsilon\right) \le \frac{1}{D\varepsilon^2} \xrightarrow[D \to \infty]{} 0.$$

  Kosinová podobnost dvou nezávislých náhodných směrů konverguje k nule a úhel mezi nimi k $90^\circ$. Ve vysokých dimenzích jsou tak nezávislé rovnoměrně vybrané směry s vysokou pravděpodobností téměř ortogonální.

## 6.3 Koncentrace vzdáleností

Pro $N$ nezávislých a stejně rozdělených náhodných vektorů $\mathbf{x}_1, \dots, \mathbf{x}_N \in \mathbb{R}^D$, jejichž složky mají konečný čtvrtý moment a nenulový rozptyl, se s rostoucí dimenzí $D \to \infty$ koeficient variace eukleidovských vzdáleností blíží k nule:

$$\frac{\sqrt{\operatorname{Var}(\|\mathbf{x}_a - \mathbf{x}_b\|_2)}}{\mathbb{E}[\|\mathbf{x}_a - \mathbf{x}_b\|_2]} \to 0$$

(kde $\mathbf{x}_a, \mathbf{x}_b$ jsou dva libovolné různé a na sobě nezávislé body).

Pro nejmenší ($d_{\min}$) a největší ($d_{\max}$) vzájemnou vzdálenost mezi těmito body to z hlediska koncentrace znamená, že jejich relativní rozdíl konverguje v pravděpodobnosti k nule:

$$\frac{d_{\max} - d_{\min}}{d_{\min}} \xrightarrow[D \to \infty]{P} 0 \qquad \left(\text{tj. rovněž } \frac{d_{\max}}{d_{\min}} \xrightarrow[D \to \infty]{P} 1\right).$$

Tento závěr o ztrátě kontrastu metrik platí pro pevný počet bodů $N$. Pokud by $N$ rostlo současně s dimenzí $D$ (např. exponenciálním tempem), je nutné zohlednit vzájemnou rychlost tohoto růstu.

**Důsledek:** Pokud počet bodů $N$ neroste s dimenzí $D$ exponenciálním tempem, všechny vzájemné vzdálenosti se stávají téměř stejnými. Rozlišit blízké a vzdálené sousedy je pak obtížné, což komplikuje práci metrickým algoritmům (*k*-NN, *k*-Means, DBSCAN). Neznamená to však jejich automatické selhání – pokud $N$ roste dostatečně rychle nebo mají data specifickou nízkodimenzionální strukturu (tzv. *intrinsic dimension*), zůstává rozlišení sousedů zachováno.

### Příklad 6.2 (Chování vybraných měr v prostoru $[0, 1]^D$)

Generujeme $N = 2000$ nezávislých a rovnoměrně rozdělených bodů z $U(0, 1)^D$. Pro všechny dvojice bodů (celkem $N(N - 1)/2 = 1\,999\,000$ dvojic) vyhodnocujeme při zvyšování dimenze ($D \in \{5, 50, 500, 5000\}$) eukleidovskou vzdálenost ($L_2$), Manhattanovskou vzdálenost ($L_1$), frakční kvazivzdálenost ($p = 0{,}5$) a kosinovou podobnost. Minimum a maximum v tabulce jsou tedy skutečná minima a maxima přes všechny dvojice v daném vygenerovaném souboru. U kosinové podobnosti je poměr $x_{\max}/x_{\min}$ pouze popisem rozsahu hodnot, nikoli obvyklým ukazatelem kontrastu vzdáleností.

**Hlavní závěry:**

1. **Koncentrace vzdáleností v praxi:** S rostoucí dimenzí $D$ prudce klesá relativní variabilita vzdáleností ($\sigma/\mu$ klesá u $L_2$ z cca $28\ \%$ na necelé $1\ \%$) a poměr $x_{\max}/x_{\min}$ se blíží jedné. Všechny dvojice bodů se stávají téměř stejně vzdálenými, což v praxi ilustruje koncentraci vzdáleností a ztrátu kontrastu pro algoritmy.
2. **Stabilizace kosinové podobnosti:** Pro rovnoměrné rozdělení v $[0, 1]^D$ konverguje kosinová podobnost k hodnotě $0{,}75$ a její variabilita klesá k nule. Na rozdíl od náhodných směrů na celé sféře zde vektory nejsou navzájem kolmé, ale míří do podobného směru. Je to dáno tím, že data leží výhradně v prvním ortantu (všechny souřadnice jsou nezáporné), takže skalární součin je vždy kladný a vektory svírají ostré úhly kolem $41^\circ$ ($\arccos 0{,}75$).

| Míra | $D$ | $x_{\min}$ | $x_{\max}$ | $\frac{x_{\max}}{x_{\min}}$ | $\mu$ | $\sigma^2$ | $\sigma$ | $\frac{\sigma}{\mu}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Eukleidovská | 5 | 0,02789 | 1,9099 | 68,475 | 0,88751 | 0,061915 | 0,24883 | 0,28037 |
| Eukleidovská | 50 | 1,6925 | 4,0632 | 2,4007 | 2,8747 | 0,057978 | 0,24079 | 0,08376 |
| Eukleidovská | 500 | 7,8826 | 10,366 | 1,3151 | 9,1258 | 0,058444 | 0,24175 | 0,026491 |
| Eukleidovská | 5000 | 27,616 | 30,115 | 1,0905 | 28,87 | 0,058582 | 0,24204 | 0,008384 |
| Manhattan. | 5 | 0,04908 | 4,2673 | 86,949 | 1,6826 | 0,28161 | 0,53067 | 0,31538 |
| Manhattan. | 50 | 9,2952 | 25,24 | 2,7154 | 16,656 | 2,7488 | 1,6579 | 0,099542 |
| Manhattan. | 500 | 140,56 | 192,09 | 1,3665 | 166,67 | 27,794 | 5,272 | 0,031631 |
| Manhattan. | 5000 | 1579,9 | 1755 | 1,1109 | 1666,9 | 278,55 | 16,69 | 0,010013 |
| Frakční | 5 | 0,20073 | 21,328 | 106,25 | 7,4207 | 7,1151 | 2,6674 | 0,35945 |
| Frakční | 50 | 364,58 | 1140,7 | 3,1288 | 713,13 | 6904 | 83,09 | 0,11651 |
| Frakční | 500 | 59019 | 84567 | 1,4329 | 71137 | $6{,}95 \cdot 10^6$ | 2636,9 | 0,037067 |
| Frakční | 5000 | $6{,}70 \cdot 10^6$ | $7{,}55 \cdot 10^6$ | 1,1272 | $7{,}11 \cdot 10^6$ | $6{,}96 \cdot 10^9$ | 83448 | 0,011733 |
| Kosinová pod. | 5 | 0,04327 | 0,99987 | 23,108 | 0,76918 | 0,020209 | 0,14216 | 0,18482 |
| Kosinová pod. | 50 | 0,49611 | 0,92001 | 1,8545 | 0,75164 | 0,001965 | 0,04433 | 0,058978 |
| Kosinová pod. | 500 | 0,66541 | 0,81725 | 1,2282 | 0,7503 | 0,000201 | 0,014182 | 0,018901 |
| Kosinová pod. | 5000 | 0,72696 | 0,77282 | 1,0631 | 0,75 | $1{,}98 \cdot 10^{-5}$ | 0,004452 | 0,005936 |

*Tabulka 7: Srovnání vlastností eukleidovské ($L_2$), Manhattanovské ($L_1$), frakční kvazivzdálenosti ($p = 0{,}5$) a kosinové podobnosti v prostoru $[0, 1]^D$ pro $N = 2000$ rovnoměrně rozložených bodů. U každé dimenze jsou zahrnuty všechny dvojice bodů.*

## 6.4 Problémové oblasti způsobené dimenzionálním prokletím

1. **Řídkost dat a potřeba velkého počtu pozorování:** Pokud každý příznak rozdělíme na $m$ intervalů, vznikne v $D$ dimenzích celkem $m^D$ buněk. Již při deseti intervalech na příznak dostáváme pro $D = 10$ celkem $10^{10}$ buněk. I rozsáhlý datový soubor proto může pokrývat jen nepatrnou část možných kombinací hodnot. Lokální odhady hustoty a statistiky založené na malém okolí pak mohou být nestabilní.
2. **Indexace a vyhledávání:** Prostorové indexy, například *k*-d stromy nebo R-stromy, využívají rozdělení prostoru a ohraničující oblasti k tomu, aby nemusely prohledat všechny body. Ve vysokých dimenzích však ohraničující oblasti často přestávají účinně vylučovat kandidáty a vyhledávání se může blížit sekvenčnímu prohledávání. Neexistuje přitom univerzální hranice, od které by index automaticky přestal fungovat; záleží na počtu bodů, jejich rozložení, typu indexu a dotazech. *Řešení v praxi:* Pro rozsáhlá data se často používá aproximační vyhledávání nejbližších sousedů (ANN), například grafové indexy HNSW (*Hierarchical Navigable Small World*) nebo lokalitně citlivé hašování (LSH). Tyto metody obvykle vyměňují přesnost za rychlost.
3. **Detekce anomálií a shlukování:** Při koncentraci vzdáleností se rozdíly mezi blízkými a vzdálenými body zmenšují. To může zhoršit rozlišitelnost sousedství a ovlivnit metody *k*-NN, *k*-Means i DBSCAN. Nejde však o automatické selhání algoritmů: pokud data obsahují výraznou strukturu, relevantní příznaky nebo nízkodimenzionální strukturu vnořenou do prostoru, mohou algoritmy fungovat dobře. *Možné přístupy:* Je vhodné ověřit volbu vzdálenosti, význam jednotlivých příznaků a stabilitu výsledků. Frakční kvazimetriky s $0 < p < 1$ mohou v některých datech zvýšit kontrast, ale nejsou metrikami a jejich vhodnost je třeba empiricky ověřit.
4. **Hubness (jev dominantních sousedů):** Ve vysokodimenzionálních datech se může stát, že některé body se objeví v seznamech $k$ nejbližších sousedů mnoha jiných bodů, zatímco jiné body se jako sousedé téměř nevyskytují. Takové body se označují jako *hub points*. Tento jev může zkreslovat klasifikaci metodou *k*-NN, vyhledávání podobných dokumentů či obrázků a doporučovací systémy. Hubness souvisí s rozdělením vzdáleností a geometrií dat, ale jeho intenzita závisí také na rozdělení příznaků a použité míře podobnosti.
5. **Postkvantová kryptografie (mřížkové problémy)**
