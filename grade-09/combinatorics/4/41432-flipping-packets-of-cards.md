---
id: "41432"
title: "Retourner des paquets de cartes"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [recurrence, invariant, algorithme, cartes]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 105076 ; Московская математическая олимпиада, 63-я (2000), 8 класс, задача 5 ; Турнир городов, 21-й турнир (1999/2000), весенний тур, 10-11 класс, задача 3 (автор А.В. Шаповалов)"
  url: "https://problems.ru/view_problem_details_new.php?id=105076"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/105076.html"
---

## Statement

Dans un paquet de cartes, certaines cartes sont face visible et d'autres face cachée. De temps en temps, Pierre retire du paquet un bloc d'une ou plusieurs cartes **consécutives**, dont la carte du dessus et la carte du dessous sont **face visible**. Il retourne ce bloc d'un seul geste, comme un tout, et le remet à la même place dans le paquet. (Si le bloc n'a qu'une carte, il faut simplement qu'elle soit face visible.)

Montrer que, quoi que fasse Pierre, il finira forcément par ne plus pouvoir jouer, toutes les cartes étant alors face cachée.

## Hints

1. Pierre ne peut plus jouer exactement quand aucune carte n'est face visible. Il faut donc montrer que le jeu s'arrête.
2. Raisonne sur le nombre de cartes : suppose le résultat vrai pour tout paquet de $n$ cartes et regarde un paquet de $n + 1$ cartes.
3. Regarde la carte du dessus. Si elle est face cachée, peut-elle encore bouger ? Si elle est face visible, que se passe-t-il le jour où Pierre la touche ?

## Solution

Pierre peut jouer tant qu'il reste une carte face visible (il retourne au moins cette carte seule). Il suffit donc de montrer que le jeu ne peut pas durer indéfiniment.

Montrons-le pour un paquet de $n$ cartes, en commençant par $n = 1$ puis en passant de $n$ à $n + 1$.

**Une carte.** Si elle est face visible, Pierre la retourne et c'est fini. Sinon, il ne peut rien faire.

**De $n$ à $n + 1$.** Supposons que, pour tout paquet de $n$ cartes, le jeu s'arrête toujours. Prenons un paquet de $n + 1$ cartes et regardons la carte du dessus.

- *Si elle est face cachée*, elle ne peut jamais être déplacée : un bloc qui la contient l'aurait comme carte du dessus, et cette carte doit être face visible. Tout se passe donc dans les $n$ cartes du dessous, et le jeu s'arrête d'après l'hypothèse.
- *Si elle est face visible*, deux cas. Si Pierre ne la touche jamais, il joue en réalité avec les $n$ cartes du dessous, et le jeu s'arrête. S'il la touche un jour, il retourne un bloc qui commence par elle ; la carte qui arrive en haut est l'ancienne carte du dessous du bloc, qui était face visible et se retrouve donc **face cachée** après retournement. On est alors dans le premier cas, et le jeu s'arrête.

Dans tous les cas, le jeu s'arrête pour $n + 1$ cartes. De proche en proche, il s'arrête pour un paquet de n'importe quelle taille.

**Pierre finit toujours par être bloqué, avec toutes les cartes face cachée.**

## Going further

Une autre preuve consiste à lire les cartes de haut en bas comme un nombre écrit en base $2$ (chiffre $1$ pour une carte face visible, $0$ pour face cachée) : à chaque coup, ce nombre diminue strictement. Le premier chiffre qui change est en effet un $1$ qui devient $0$.
