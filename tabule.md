# 🎯 Tabule – Cvičení 9: Shlukování

> Zdroj: [cv09.md](prednasky_cvika/md/cv09.md) · Tahák: [vlastnosti_jak_poznat.md](vlastnosti_jak_poznat.md#-10-shlukování-dendrogramy-dbscan-a-validace--kap-9) · Tracker: [roadmap.md](roadmap.md)

## 📋 Postup (4 kroky)
- [ ] **1/4 — Příklad 2:** Určení metody a metriky z dendrogramu *(rozehřátí, ~4 min)* ← **TEĎ**
- [ ] **2/4 — Příklad 1:** Matice $L_1 / L_\infty$ + HAC dendrogramy *(~15 min)*
- [ ] **3/4 — Příklad 3:** $k$-means a $k$-medoids *(~10 min)*
- [ ] **4/4 — Příklad 4:** DBSCAN *(~6 min)*

---

## 🔍 Krok 1 z 4: Příklad 2 — Dendrogramy A–D (~4 min)

### 📌 Zadání: 5 bodů v rovině
- $\mathbf{x}_1 = (0, 0)$ · $\mathbf{x}_2 = (1, 2)$ · $\mathbf{x}_3 = (2, 0)$ · $\mathbf{x}_4 = (5, 1)$ · $\mathbf{x}_5 = (6, 3)$

```text
y
3 |             5
2 |   2
1 |           4
0 | 1   3
  +----------------> x
    0 1 2 3 4 5 6
```

### 🌲 Zadané dendrogramy A, B, C, D
| Dendrogram | Pořadí listů zleva | Značky na ose $y$ | Popis sloučení a výšek |
| :---: | :---: | :---: | :--- |
| **A** | `1, 2, 3, 4, 5` | `0, 2, 6` | `{1, 2, 3}` sloučeny ve výšce `2`; `{4, 5}` sloučeny ve výšce `2`; finální sloučení `{1, 2, 3} ∪ {4, 5}` ve výšce `6`. |
| **B** | `1, 3, 2, 4, 5` | `0, 2, 3, 4` | `{1, 3}` sloučeny ve výšce `2`; `{1, 3} ∪ {2}` ve výšce `3`; `{4, 5}` sloučeny ve výšce `3`; finální sloučení `{1, 2, 3} ∪ {4, 5}` ve výšce `4`. |
| **C** | `1, 3, 2, 4, 5` | `0, 2, 3, 9` | `{1, 3}` sloučeny ve výšce `2`; `{1, 3} ∪ {2}` ve výšce `3`; `{4, 5}` sloučeny ve výšce `3`; finální sloučení `{1, 2, 3} ∪ {4, 5}` ve výšce `9`. |
| **D** | `1, 2, 3, 4, 5` | `0, 2, 3` | `{1, 2, 3}` sloučeny ve výšce `2`; `{4, 5}` sloučeny ve výšce `2`; finální sloučení `{1, 2, 3} ∪ {4, 5}` ve výšce `3`. |

> **Mini připomínka:**
> - $L_1(\mathbf{x}, \mathbf{y}) = |x_1 - y_1| + |x_2 - y_2|$ *(Manhattan)*
> - $L_\infty(\mathbf{x}, \mathbf{y}) = \max(|x_1 - y_1|, |x_2 - y_2|)$ *(Čebyšev)*
> - **SL** = $\min$ vzdáleností mezi shluky · **CL** = $\max$ vzdáleností mezi shluky

---

### ✏️ Tvoje mikro-úkoly (odpověz sem do chatu)
1. Spočti $L_1$ a $L_\infty$ pro 3 klíčové dvojice: `(1, 3)`, `(1, 2)`, `(4, 5)`. *(Odhalí, které 2 dendrogramy jsou $L_1$ a které $L_\infty$.)*
2. Pro finální sloučení `{1, 2, 3}` a `{4, 5}` spočti vzdálenost nejbližší dvojice `(3, 4)` (SL) a nejvzdálenější dvojice `(1, 5)` (CL) v $L_1$ i $L_\infty$.
3. Přiřaď ke každému písmenu `A, B, C, D` jednu kombinaci z `{SL, CL} × {L1, L∞}`.
