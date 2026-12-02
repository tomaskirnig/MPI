# Matematika pro informatiku – Cvičení 7 (Textové zadání)

Pojmy potřebné pro zvládnutí cvičení:
- Centrování dat
- Výběrová kovarianční matice
- Spektrální rozklad
- PCA a vysvětlený podíl rozptylu
- Náhodné projekce a zachování normy ve střední hodnotě
- Nezáporná maticová faktorizace (NMF)
- Klasické multidimenzionální škálování (MDS) a dvojí centrování

---

## Příklad 1: PCA a kovarianční matice
Uvažujte datovou matici $X = \begin{pmatrix} 1 & 1 \\ 3 & 4 \\ 5 & 1 \end{pmatrix}$ se třemi objekty a dvěma příznaky.

- **a)** Vypočtěte průměry sloupců a centrovanou datovou matici $\tilde{X}$.
- **b)** Vypočtěte výběrovou kovarianční matici $C = \frac{1}{N-1}\tilde{X}^T\tilde{X}$.
- **c)** Určete vlastní čísla a vlastní vektory matice $C$; identifikujte první hlavní komponentu.
- **d)** Promítněte data do jedné dimenze: $Y = \tilde{X}v_1$. Jaký podíl rozptylu zachováte?
- **e)** Vysvětlete rozdíl mezi centrováním a standardizací. Jak by standardizace obou sloupců ovlivnila kovarianční matici a jednoznačnost první hlavní komponenty?

---

## Příklad 2: Náhodná projekce a zachování normy
Nechť $x = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$ a $R = \begin{pmatrix} R_1 & R_2 \end{pmatrix}$, kde $R_1, R_2$ jsou nezávislé náhodné veličiny nabývající hodnot $+1$ a $-1$ s pravděpodobností $\frac{1}{2}$. Jednorozměrná projekce je dána vztahem $y = Rx$.

- **a)** Určete střední hodnoty $\mathbb{E}[R_i]$, druhé momenty $\mathbb{E}[R_i^2]$ a čtverec normy $\|x\|_2^2$.
- **b)** Vypište všechny možné realizace hodnot $y$ a jejich pravděpodobnosti; vypočítejte $\mathbb{E}[y^2]$.
- **c)** Diskutujte: Může jediná realizace projekce výrazně zkreslit normu? Jaký je rozdíl mezi zachováním normy **ve střední hodnotě** a Johnsonovým–Lindenstraussovým lemmatem?

---

## Příklad 3: Nezáporná maticová faktorizace (NMF)
Mějme nezápornou matici $X$ a dva nezáporné faktory $W, H$ takové, že:
$$X = \begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}, \quad W = \begin{pmatrix} 2 \\ 1 \end{pmatrix}, \quad H = \begin{pmatrix} 1 & \frac{1}{2} \end{pmatrix}$$

- **a)** Vypočítejte maticový součin $WH$ a čtverec Frobeniovy normy rekonstrukční chyby $\|X - WH\|_F^2$.
- **b)** Při pevném $W$ určete nový nezáporný faktor $H_*$ pomocí vzorce pro optimální řešení metodou nejmenších čtverců: $H_* = (W^T W)^{-1} W^T X$ (zde je $W^T W$ skalár).
- **c)** Jaká je nová rekonstrukční chyba? Proč může být nezáporná reprezentace lépe interpretovatelná než PCA?

---

## Příklad 4: Klasické multidimenzionální škálování (MDS)
Máme tři body na přímce: $x_1 = -1$, $x_2 = 0$, $x_3 = 1$. Předpokládejme, že známe pouze jejich párové vzdálenosti.

- **a)** Sestavte matici čtverců vzdáleností $\Delta^{(2)}$ (kde $\Delta_{ij}^2 = |x_i - x_j|^2$).
- **b)** Zapište centrovací matici $J = I - \frac{1}{3}\mathbf{1}\mathbf{1}^T$ pro $N = 3$.
- **c)** Vypočítejte Gramovu matici $B = -\frac{1}{2} J \Delta^{(2)} J$ s využitím vztahu pro dvojí centrování prvků:
  $$B_{ij} = -\frac{1}{2}\left(\Delta_{ij}^2 - \overline{\Delta_{i\cdot}^2} - \overline{\Delta_{\cdot j}^2} + \overline{\Delta_{\cdot\cdot}^2}\right).$$
- **d)** Ověřte, že $B = xx^T$, kde $x = \begin{pmatrix} -1 & 0 & 1 \end{pmatrix}^T$. Určete nenulové vlastní číslo a ukažte, že klasické MDS rekonstruuje původní souřadnice až na posunutí či zrcadlení.
- **e)** Proč by se při obecných ne-euklidovských nepodobnostech mohla v matici $B$ objevit záporná vlastní čísla?

---

## Příklad 5: Výběr metody redukce dimenze
Diskutujte bez počítání vhodnost metod pro následující aplikační scénáře:

- **a)** Chceme zachovat co největší celkový rozptyl dat.
- **b)** Máme k dispozici pouze matici vzájemných nepodobností (vzdáleností).
- **c)** Data leží na nelineární zakřivené varietě (např. *Swiss Roll*) a zajímají nás vzdálenosti měřené podél ní.
- **d)** Chceme vizualizovat a věrně zachovat lokální sousednosti bodů.
- **e)** Chceme provést redukci, ale zachovat původní názvy a přímou interpretovatelnost příznaků.
