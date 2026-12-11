# Tabule – Kapitola 1: Oprava Bloku A + Re-kontrola B1–B3

> Průběžný stav v [roadmap.md](roadmap.md). Odpovědi k B1–B3 pošli rovnou do chatu (pod 2 min).

---

## 1. Co sedí a kde byl zádrhel (A1–A3)

- **A1:** Dolní závory $\{a, b, c\}$ ✅. Druhá půlka otázky: mezi $b$ a $c$ není hrana (neporovnatelné), takže množina $\{a, b, c\}$ nemá jeden největší prvek $\implies \inf(\{d, e\})$ **neexistuje**.
- **A2:** $(\mathbb{Z}, \le)$ **je** svaz ($\inf = \min$, $\sup = \max$) ✅. Ale **není** úplný svaz: na číselné ose $\dots < -2 < -1 < 0 < 1 < 2 < \dots$ neexistuje největší ani nejmenší číslo ($\sup(\mathbb{Z})$ neexistuje). *(V $0$ a $1$ se nepotkává — to platí jen pro ohraničené svazy jako $\{0,1\}$.)*
- **A3 (Proč v $D_n$ rozhoduje $p^2$):**
  - Komplement $y$ k prvku $x$ v $D_n$ musí splnit dvě věci najednou: $\gcd(x, y) = 1$ (žádný společný prvočinitel) a $\operatorname{lcm}(x, y) = n$ (dohromady všechny prvočinitele $n$).
  - **$18 = 2 \cdot 3^2$** (obsahuje čtverec $3^2$): vezmi $x = 3$. Aby $\operatorname{lcm}(3, y)$ mělo $3^2$, **musí** $y$ obsahovat $3^2$. Jenže pak mají $3$ a $y$ společného dělitele $3 \implies \gcd(3, y) = 3 \neq 1$. Rozpor $\implies$ **$3$ nemá komplement** $\implies D_{18}$ **NENÍ** Booleova algebra.
  - **$42 = 2 \cdot 3 \cdot 7$** (každé prvočíslo jen jednou): pro každé $x$ dáš do $y = 42/x$ zbývající prvočísla $\implies$ nepřekrývají se ($\gcd = 1$) a složí $42$ ($\operatorname{lcm} = 42$) $\implies D_{42}$ **JE** Booleova algebra.

---

## 2. Rychlá re-kontrola Bloku A (~2 min, bez spoilerů)

- **B1:** Proč v posetu $M$ neexistuje $\inf(\{d, e\})$, i když má $3$ dolní závory $\{a, b, c\}$? *(1 věta)*
- **B2:** Je $(\mathbb{N}, \le)$ úplný svaz? *(ANO/NE + 1 věta proč)*
- **B3:** Rozlož $20$ a $10$ na prvočísla. Který ze svazů $(D_{20}, \mid)$ a $(D_{10}, \mid)$ je Booleova algebra, a který $1$ prvek v tom druhém nemá komplement?
