---
id: "41822"
title: "Parcourir chaque route exactement une fois"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, degre, chemin-eulerien, connexite, parite, demonstration]
adapted_from: null
see_also: ["0234", "41818", "41821", "41823", "41824", "41825", "41826", "41843", "41914"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 31095 ; Иванов С.В., Математический кружок, гл. 5 «Графы», задача 27 ; Euler, problème des ponts de Königsberg"
  url: "https://problems.ru/view_problem_details_new.php?id=31095"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/31095.html"
---

## Statement

Dans un pays, certaines villes sont reliées par des routes (deux villes peuvent même être reliées par plusieurs routes, et chaque ville a au moins une route). On appelle **parcours d'Euler** un trajet qui emprunte **chaque route exactement une fois** ; il peut commencer et finir dans des villes différentes, ou revenir à son départ.

On dit que le pays est **connexe** si l'on peut aller de n'importe quelle ville à n'importe quelle autre en suivant des routes.

a) Montrer que, si le pays a un parcours d'Euler, alors il est connexe et il y a **au plus deux** villes d'où part un nombre impair de routes.

b) Réciproquement, montrer que si le pays est connexe et qu'il y a au plus deux villes d'où part un nombre impair de routes, alors il existe un parcours d'Euler.

## Hints

1. a) Que se passe-t-il, pour les routes qui aboutissent à une ville, chaque fois que le trajet traverse cette ville sans y commencer ni y finir ?
2. b) Commence par le cas où **toutes** les villes ont un nombre pair de routes. Pars d'une ville $A$ et avance sans jamais repasser par une route : où peut-on rester bloqué ?
3. b) Si ce circuit ne passe pas par toutes les routes, il passe par une ville d'où part une route non utilisée. Recommence à partir de là, et recolle.
4. b) S'il y a deux villes $P$ et $Q$ à nombre impair de routes, ajoute une route provisoire entre elles.

## Solution

**a)** Un parcours d'Euler traverse toutes les routes, donc toute ville (qui a une route) est visitée : on peut donc aller de n'importe quelle ville à n'importe quelle autre en suivant le parcours. Le pays est connexe.

Regardons une ville $V$ qui n'est ni le départ ni l'arrivée du parcours. Chaque fois que le parcours y passe, il arrive par une route et repart par une autre. Les routes qui aboutissent à $V$ sont ainsi utilisées **deux par deux** : leur nombre est **pair**. Un nombre impair de routes n'est donc possible que pour le départ ou l'arrivée : il y a au plus deux telles villes.

**b) Cas où toutes les villes ont un nombre pair de routes.** Partons d'une ville $A$ et avançons le long des routes en ne reprenant jamais une route déjà utilisée, aussi longtemps que possible. Si l'on arrive dans une ville $V \neq A$, on y est entré une fois de plus qu'on en est sorti, donc on a utilisé un nombre impair de ses routes ; comme $V$ en a un nombre pair, il en reste une disponible, et l'on peut repartir. On ne peut donc être bloqué qu'en $A$ : on obtient un **circuit fermé** $C$.

Si $C$ ne passe pas par toutes les routes, il en reste une non utilisée. Comme le pays est connexe, il existe une ville $W$ **sur** $C$ d'où part une route non utilisée (on suit un chemin d'une ville de $C$ vers l'extrémité de la route non utilisée : on s'arrête à la dernière ville de ce chemin qui est sur $C$). Les routes non utilisées forment un réseau où toutes les villes ont encore un nombre pair de routes (le circuit $C$ utilise un nombre pair de routes en chaque ville). En repartant de $W$ avec les mêmes règles, on obtient un nouveau circuit fermé $C'$ qui revient en $W$, sans route commune avec $C$. On insère $C'$ dans $C$ au moment où $C$ passe par $W$ : on obtient un circuit plus long. On recommence jusqu'à avoir utilisé toutes les routes : c'est un parcours d'Euler fermé.

**Cas de deux villes $P$ et $Q$ à nombre impair de routes.** (Le nombre de villes à nombre impair de routes est toujours pair, d'après le lemme des poignées de main : il y en a donc $0$ ou $2$.) Ajoutons une route **provisoire** entre $P$ et $Q$. Toutes les villes ont maintenant un nombre pair de routes, et le pays est toujours connexe. Il a donc un circuit fermé qui emprunte chaque route une fois. Retirons la route provisoire : le circuit est coupé en un trajet qui va de $P$ à $Q$ (ou de $Q$ à $P$) et emprunte chaque route d'origine exactement une fois.

**Conclusion :** un pays connexe a un parcours d'Euler si et seulement s'il a au plus deux villes d'où part un nombre impair de routes. Si ce nombre est $0$, on peut même revenir au départ.
