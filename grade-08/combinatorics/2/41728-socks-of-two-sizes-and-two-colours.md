---
id: "41728"
title: "Des chaussettes de deux tailles et de deux couleurs"
grade: 8
theme: combinatorics
difficulty: 2
duration_min: 15
tags: [principe-des-tiroirs, pire-des-cas, minimum]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 79545 ; Московская математическая олимпиада, LII (1989), 7 класс, задача 3"
  url: "https://problems.ru/view_problem_details_new.php?id=79545"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/79545.html"
---

## Statement

Dans une pièce plongée dans le noir, quatre paires de chaussettes sont posées en vrac sur une étagère. Les quatre paires sont toutes différentes : il y a deux tailles et deux couleurs, et chaque combinaison taille-couleur correspond à une paire.

Quel est le plus petit nombre de chaussettes qu'il faut mettre dans la valise, sans sortir de la pièce, pour être sûr d'y avoir deux paires complètes qui diffèrent **à la fois par la taille et par la couleur** ?

## Hints

1. Il y a $8$ chaussettes en tout. Que se passe-t-il si on en laisse une seule sur l'étagère ?
2. Avec $6$ chaussettes, essayez de choisir les deux chaussettes laissées de façon que ça ne marche pas.
3. Laissez une chaussette de chacune des deux paires d'une même couleur.

## Solution

Notons les quatre paires PB, PN, GB, GN (petite ou grande, blanche ou noire).

**$7$ chaussettes suffisent.** Si on en prend $7$, il n'en reste qu'une sur l'étagère. Seule la paire de cette chaussette est incomplète : les trois autres paires sont complètes dans la valise. Or les quatre paires vont par deux paires « opposées », qui diffèrent par la taille et par la couleur : PB avec GN, et PN avec GB. La paire incomplète n'appartient qu'à un de ces deux couples, donc l'autre couple est entièrement dans la valise. Par exemple, si la paire incomplète est PB, les paires PN et GB sont complètes, et elles sont opposées.

**$6$ chaussettes peuvent ne pas suffire.** Supposons qu'on laisse sur l'étagère une chaussette PB et une chaussette GB. Dans la valise, les seules paires complètes sont PN et GN, qui ont la même couleur. Il n'y a pas deux paires complètes de taille et de couleur différentes. Comme on est dans le noir, on ne peut pas empêcher que cela arrive.

**Réponse : il faut $7$ chaussettes.**
