---
id: "41216"
title: "Le coefficient de x¹⁰⁰ dans un cube"
grade: 11
theme: combinatorics
difficulty: 3
duration_min: 20
tags: [denombrement, polynome, reformulation, combinaisons-avec-repetition, developpement]
adapted_from: null
see_also: ["41221", "41204", "2802", "41228"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 35231 ; источник на сайте не указан"
  url: "https://problems.ru/view_problem_details_new.php?id=35231"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/35231.html"
---

## Statement

On développe et l'on réduit

$$\left(1 + x + x^2 + \cdots + x^{100}\right)^3 .$$

Quel est le coefficient de $x^{100}$ ?

## Hints

1. Écris le cube comme un produit de trois parenthèses. Un terme du développement s'obtient en choisissant un terme $x^p$ dans la première, $x^q$ dans la deuxième, $x^r$ dans la troisième.
2. Le coefficient de $x^{100}$ compte les triplets $(p, q, r)$ tels que… ?
3. Pour compter ces triplets, fixe $p$.

## Solution

**Ce que compte le coefficient.** Le développement de

$$\left(1 + x + \cdots + x^{100}\right)\left(1 + x + \cdots + x^{100}\right)\left(1 + x + \cdots + x^{100}\right)$$

est la somme de tous les produits $x^p \times x^q \times x^r = x^{p+q+r}$, où $p$, $q$ et $r$
varient indépendamment de $0$ à $100$. Le coefficient de $x^{100}$ est donc le nombre de
triplets $(p, q, r)$ d'entiers compris entre $0$ et $100$ tels que

$$p + q + r = 100 .$$

Comme $p$, $q$, $r$ sont positifs ou nuls et de somme $100$, la condition « au plus $100$ » est
automatique.

**Le comptage.** Fixons $p$ entre $0$ et $100$. Alors $q$ peut prendre les $101 - p$ valeurs
$0, 1, \ldots, 100 - p$, et $r$ est imposé. Le nombre de triplets vaut

$$101 + 100 + \cdots + 2 + 1 = \frac{101 \times 102}{2} = 5151 .$$

**Le coefficient de $x^{100}$ vaut $5151$.**

C'est aussi le nombre de façons de ranger $100$ boules identiques dans $3$ boîtes,
$\binom{102}{2} = 5151$.

## Going further

Quel est le coefficient de $x^{150}$ ? Attention, cette fois la contrainte $p, q, r \leq 100$
n'est plus automatique.
