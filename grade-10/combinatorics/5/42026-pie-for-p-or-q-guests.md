---
id: "42026"
title: "Une tarte pour p ou q invités : combien de morceaux ?"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 40
tags: [graphe, connexite, minimum, partage, pgcd, demonstration]
adapted_from: null
see_also: ["42027", "2025", "42028"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 98057 ; Турнир городов, 11-й (1989/90), весенний тур, основной вариант, 10-11 класс, задача 3 (Фомин Д.)"
  url: "https://problems.ru/view_problem_details_new.php?id=98057"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/98057.html"
---

## Statement

Une hôtesse a préparé une tarte. À table, il peut y avoir $p$ personnes, ou $q$ personnes, où $p$ et $q$ sont deux entiers **premiers entre eux**. En combien de morceaux (pas nécessairement égaux) faut-il couper la tarte **à l'avance** au minimum pour pouvoir, dans les deux cas, distribuer la tarte entière à parts égales ? (Un morceau n'est pas recoupé : on le donne entier à un invité.)

## Hints

1. Pour une construction, pensez à la tarte comme à une longue bande de longueur $pq$, que l'on découpe d'abord en $p$ parts égales, puis en $q$ parts égales.
2. Pour la borne inférieure, dessinez $p + q$ points : $p$ invités du premier cas et $q$ invités du second. Reliez deux invités par un trait quand ils reçoivent le même morceau.
3. Regardez une composante connexe : la quantité de tarte distribuée dans le premier cas doit être égale à celle distribuée dans le second.

## Solution

**Réponse : $p + q - 1$ morceaux.**

**Construction.** Représentons la tarte par un segment de longueur $pq$. Le premier cas demande des coupes aux positions $q, 2q, \ldots, (p-1)q$ ($p - 1$ coupes), le second aux positions $p, 2p, \ldots, (q-1)p$ ($q - 1$ coupes). Une même position ne peut pas être coupée dans les deux listes (sauf $0$ et $pq$, qui sont les extrémités) : un multiple de $q$ égal à un multiple de $p$ strictement compris entre $0$ et $pq$ serait un multiple commun de $p$ et $q$ plus petit que $pq$, ce qui est impossible puisque $p$ et $q$ sont premiers entre eux (leur PPCM est $pq$). Il y a donc $p + q - 2$ coupes distinctes, donc $p + q - 1$ morceaux. En regroupant les morceaux pour les $p$ invités (ou les $q$ invités), chacun reçoit $q$ (respectivement $p$) unités, c'est-à-dire la bonne part.

**Borne inférieure.** Prenons une découpe quelconque de la tarte qui permet les deux distributions. Dessinons $p + q$ points : $p$ points pour les invités du premier cas, $q$ points pour ceux du second. Pour chaque morceau, on trace un trait entre l'invité qui le reçoit dans le premier cas et celui qui le reçoit dans le second cas.

Considérons une composante connexe du dessin, contenant $a$ invités du premier cas et $b$ du second (avec $a + b \ge 1$, et chaque invité reçoit au moins un morceau, donc chaque point a un trait). Les morceaux représentés par ses traits sont donnés intégralement aux invités de cette composante dans chacun des deux cas. Leur masse totale vaut donc $a \cdot \dfrac{1}{p}$ (part des $a$ invités du premier cas) et aussi $b \cdot \dfrac{1}{q}$ (part des $b$ invités du second cas), en prenant la tarte pour unité. D'où
$$\frac{a}{p} = \frac{b}{q}, \qquad\text{donc}\qquad aq = bp .$$
Comme $p$ et $q$ sont premiers entre eux, $p$ divise $a$, avec $a \le p$ et $a \ge 1$ (sinon $b = 0$ aussi, ce qui est exclu) : $a = p$ puis $b = q$. La composante contient donc **tous** les invités : le dessin est connexe.

Or un dessin connexe à $p + q$ points a au moins $p + q - 1$ traits (en partant d'un point et en ajoutant les autres dans l'ordre où l'on les atteint, chacun est atteint par un trait nouveau). Il y a donc au moins $p + q - 1$ morceaux.

**Conclusion.** Il faut et il suffit de $p + q - 1$ morceaux.
