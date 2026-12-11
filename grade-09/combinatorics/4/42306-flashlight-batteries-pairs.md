---
id: "42306"
title: "Allumer la lampe de poche avec des piles"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, minimum, construction, principe-des-tiroirs, majoration]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 65731 ; Турнир городов, 37-й, 2015/16, весенний тур, сложный вариант, 8-9 класс, задача 7"
  url: "https://problems.ru/view_problem_details_new.php?id=65731"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/65731.html"
---

## Statement

a) On dispose de $2n + 1$ piles ($n > 2$). On sait qu'il y a une pile bonne de plus que de piles mauvaises, mais on ne sait pas lesquelles sont bonnes. On place deux piles dans une lampe de poche : elle s'allume seulement si **les deux** sont bonnes. Quel est le plus petit nombre d'essais qui garantit d'obtenir de la lumière ?

b) Même question avec $2n$ piles ($n > 2$), dont exactement la moitié sont bonnes.

## Hints

1. Un essai est une paire de piles. Pour montrer qu'un nombre d'essais ne suffit pas, il faut choisir les mauvaises piles de façon à « casser » tous les essais. Combien de mauvaises piles avez-vous le droit d'utiliser ?
2. Une mauvaise pile qui sert dans deux essais en casse deux d'un coup. Pourquoi, avec trop peu d'essais, deux essais ont-ils forcément une pile commune ?
3. Pour réussir, partagez les piles en petits groupes et testez toutes les paires à l'intérieur de chaque groupe. Combien de groupes faut-il pour être sûr qu'un groupe contienne deux bonnes piles ?

## Solution

**Réponses : a) $n + 2$ essais ; b) $n + 3$ essais.**

Un essai est une paire de piles ; il rate si l'une au moins des deux est mauvaise. Un ensemble d'essais **échoue** si on peut choisir les mauvaises piles de façon que tous les essais ratent.

**a) Avec $n + 1$ essais, on peut échouer.** Il y a $n$ mauvaises piles. Les $n + 1$ essais utilisent $2n + 2$ places de piles, alors qu'il n'y a que $2n + 1$ piles : deux essais utilisent une même pile. Déclarons cette pile mauvaise : elle ruine déjà deux essais. Pour chacun des $n - 1$ essais restants, déclarons mauvaise l'une de ses piles. On a utilisé au plus $1 + (n - 1) = n$ mauvaises piles (on en ajoute au besoin pour atteindre $n$), et tous les essais ratent. Il faut donc au moins $n + 2$ essais.

**a) Avec $n + 2$ essais, on réussit.** Partageons les $2n + 1$ piles en $n$ groupes : un groupe de $3$ piles et $n - 1$ groupes de $2$. Il y a $n + 1$ bonnes piles et seulement $n$ groupes : par le principe des tiroirs, un groupe contient au moins deux bonnes piles. On teste toutes les paires de chaque groupe : $3$ paires pour le groupe de trois et $1$ pour chacun des autres, soit $3 + (n - 1) = n + 2$ essais, et la lampe s'allume.

**b) Avec $n + 2$ essais, on peut échouer.** Il y a $n$ mauvaises piles parmi $2n$. Si deux essais ont une pile commune $v$, déclarons-la mauvaise ; elle ruine au moins deux essais. Il reste au plus $n$ essais, qui ne contiennent pas $v$.

- S'il en reste moins de $n$, on déclare une pile mauvaise dans chacun : en tout au plus $1 + (n - 1) = n$ mauvaises piles.
- S'il en reste exactement $n$ (c'est le cas où $v$ est dans exactement deux essais), ils utilisent $2n$ places de piles parmi les $2n - 1$ piles autres que $v$ : deux d'entre eux ont une pile commune $w$. On déclare mauvaises $v$ et $w$, puis une pile de chacun des $n - 2$ autres essais : au plus $2 + (n - 2) = n$ mauvaises piles.

Enfin, si les $n + 2$ essais étaient deux à deux sans pile commune, ils utiliseraient $2n + 4 > 2n$ piles : impossible. Dans tous les cas, au plus $n$ mauvaises piles ruinent tous les essais (on en ajoute pour obtenir exactement $n$). Il faut donc au moins $n + 3$ essais.

**b) Avec $n + 3$ essais, on réussit.** Partageons les $2n$ piles en $n - 1$ groupes : deux groupes de $3$ piles et $n - 3$ groupes de $2$ (cela fait $6 + 2(n - 3) = 2n$ piles, et $n - 1 \geq 2$ car $n > 2$). Il y a $n$ bonnes piles et $n - 1$ groupes : un groupe contient deux bonnes piles. On teste toutes les paires de chaque groupe : $3 + 3 + (n - 3) = n + 3$ essais.
