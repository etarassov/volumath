---
id: "41513"
title: "Des produits de deux nombres de cinq chiffres"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 15
tags: [denombrement, comparaison, majoration, chiffres, paires]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 97962 ; Турнир городов, 9-й турнир (1987/88), весенний тур, тренировочный вариант, 9-10 класс, задача 3 (автор Фомин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=97962"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/97962.html"
---

## Statement

Parmi les nombres de $10$ chiffres, y en a-t-il davantage qui sont le produit de deux nombres de $5$ chiffres, ou davantage qui ne le sont pas ?

## Hints

1. Combien y a-t-il de nombres de $10$ chiffres ? Combien de nombres de $5$ chiffres ?
2. Combien de produits différents peut-on former au plus avec des nombres de $5$ chiffres ? Un produit $A \times B$ est le même que $B \times A$.
3. Comparer ce nombre avec la moitié du nombre de nombres de $10$ chiffres.

## Solution

**Les nombres de $10$ chiffres.** Il y en a $9 \times 10^9$ (le premier chiffre n'est pas $0$ : $9$ choix, puis $10$ choix pour chacun des $9$ autres chiffres). Leur moitié est $\text{4,5} \times 10^9$.

**Les nombres de $5$ chiffres.** Il y en a $9 \times 10^4 = 90\,000$.

**Le nombre de produits.** Un produit $A \times B$ de deux nombres de $5$ chiffres est le même que $B \times A$. Le nombre de produits distincts est donc au plus le nombre de façons de choisir deux nombres de $5$ chiffres sans tenir compte de l'ordre, éventuellement égaux : $90\,000$ paires $(A, A)$, plus $\frac{90\,000 \times 89\,999}{2}$ paires de nombres différents, c'est-à-dire
$$\frac{90\,000 \times 90\,001}{2} = 45\,000 \times 90\,001 = 4\,050\,045\,000.$$

**Comparaison.** $4\,050\,045\,000$ est plus petit que $4\,500\,000\,000$, la moitié du nombre de nombres de $10$ chiffres. En réalité, la borne est très large : beaucoup de ces produits n'ont pas $10$ chiffres, et deux paires différentes peuvent donner le même produit.

Il y a donc **moins de la moitié** des nombres de $10$ chiffres qui sont des produits de deux nombres de $5$ chiffres.

**Conclusion.** Il y a davantage de nombres de $10$ chiffres qui **ne sont pas** le produit de deux nombres de $5$ chiffres.
