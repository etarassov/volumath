---
id: "41223"
title: "Quinze invités et quatre chambres, aucune vide"
grade: 12
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [denombrement, inclusion-exclusion, complementaire, principe-multiplicatif]
adapted_from: null
see_also: ["41217", "41208"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 60442 ; Алфутова Н.Б., Устинов А.В., «Алгебра и теория чисел», МЦНМО, 2002, гл. 2, § 4 «Формула включений и исключений», задача 2.108"
  url: "https://problems.ru/view_problem_details_new.php?id=60442"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60442.html"
---

## Statement

Un hôtel loue quatre chambres, numérotées de $1$ à $4$, pour accueillir $15$ invités. Chaque
chambre est assez grande pour accueillir tout le monde.

De combien de façons peut-on répartir les $15$ invités dans les quatre chambres de sorte
qu'**aucune chambre ne reste vide** ?

## Hints

1. Sans la contrainte, chaque invité choisit sa chambre : combien de répartitions ?
2. Compte les répartitions « mauvaises », où au moins une chambre est vide. Attention : une répartition où les chambres $1$ et $2$ sont vides ne doit être retirée qu'une seule fois.
3. Note $V_i$ l'ensemble des répartitions où la chambre $i$ est vide, et utilise la formule du crible pour $|V_1 \cup V_2 \cup V_3 \cup V_4|$.

## Solution

**Toutes les répartitions.** Chaque invité va dans l'une des $4$ chambres : $4^{15}$
répartitions.

**Les répartitions où une chambre est vide.** Notons $V_i$ l'ensemble des répartitions où la
chambre $i$ est vide. On veut retirer $|V_1 \cup V_2 \cup V_3 \cup V_4|$.

- Si la chambre $i$ est vide, chaque invité a $3$ choix : $|V_i| = 3^{15}$.
- Si deux chambres données sont vides : $|V_i \cap V_j| = 2^{15}$. Il y a $\binom{4}{2} = 6$ paires de chambres.
- Si trois chambres données sont vides, tout le monde est dans la quatrième : $1$ répartition, pour chacun des $4$ triplets de chambres.
- Les quatre chambres ne peuvent pas être vides en même temps.

La formule du crible (inclusion-exclusion) donne

$$|V_1 \cup V_2 \cup V_3 \cup V_4| = 4 \times 3^{15} - 6 \times 2^{15} + 4 \times 1 - 0 .$$

*Pourquoi cette formule compte juste.* Une répartition où exactement $j$ chambres sont vides
($1 \leq j \leq 3$) est comptée $j$ fois dans le premier terme, $\binom{j}{2}$ fois dans le
deuxième, $\binom{j}{3}$ fois dans le troisième, soit au total
$j - \binom{j}{2} + \binom{j}{3} = 1$ fois : on trouve $1 - 0 + 0 = 1$ pour $j = 1$,
$2 - 1 + 0 = 1$ pour $j = 2$ et $3 - 3 + 1 = 1$ pour $j = 3$.

**Les bonnes répartitions.**

$$4^{15} - 4 \times 3^{15} + 6 \times 2^{15} - 4 = 1\,073\,741\,824 - 57\,395\,628 + 196\,608 - 4 = 1\,016\,542\,800 .$$

**Il y a $4^{15} - 4 \times 3^{15} + 6 \times 2^{15} - 4 = 1\,016\,542\,800$ répartitions.**
