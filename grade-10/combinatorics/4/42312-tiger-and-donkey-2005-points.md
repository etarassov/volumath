---
id: "42312"
title: "Le Tigre et l'Âne, avec deux mille cinq points"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 30
tags: [graphe, strategie, puissances-de-deux, construction, raisonnement-par-l-absurde]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 86105 ; Московская математическая олимпиада, 68-я, 2005, 8 класс, задача 6 (Автор: Конягин С.В.)"
  url: "https://problems.ru/view_problem_details_new.php?id=86105"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/86105.html"
---

## Statement

On donne $2005$ points du plan, trois à trois non alignés. Chaque paire de points est reliée par un segment. Le Tigre et l'Âne jouent à ce jeu : l'Âne écrit **d'abord** sur chaque segment un chiffre (de $0$ à $9$), puis le Tigre écrit sur chaque point un chiffre (de $0$ à $9$). L'Âne gagne s'il existe deux points qui portent chacun le même chiffre $d$ et dont le segment qui les joint porte aussi le chiffre $d$ ; sinon, il perd.

Montrer que, avec une bonne stratégie, l'Âne gagne toujours, quelle que soit la façon de jouer du Tigre.

## Hints

1. Parmi les $2005$ points, ne gardez que $1024 = 2^{10}$ d'entre eux. Le chiffre $0$ va servir à une première famille de segments.
2. Groupez ces points deux par deux, puis les paires deux par deux, etc. Utilisez un chiffre différent pour les segments qui relient deux groupes de même taille.
3. Le Tigre veut éviter chaque chiffre à tour de rôle : montrez qu'il ne peut éviter le chiffre $0$ dans chaque paire, etc.

## Solution

**Stratégie de l'Âne.** Il ne garde que $1024 = 2^{10}$ points ; les autres segments peuvent recevoir un chiffre quelconque.

- On partage ces $1024$ points en $512$ paires et on écrit $0$ sur chaque segment qui joint les deux points d'une même paire.
- On réunit les paires deux par deux : cela donne $256$ groupes de $4$ points. On écrit $1$ sur chaque segment, qui n'a pas encore de chiffre, entre deux points d'un même groupe de $4$.
- On réunit les groupes de $4$ deux par deux : $128$ groupes de $8$ ; on écrit $2$ sur les segments encore vierges entre deux points d'un même groupe.
- On continue ainsi avec les chiffres $3, 4, \ldots$. À la dernière étape, on réunit les deux groupes de $512$ points en un seul et on écrit $9$ sur les segments encore vierges entre deux points de ce grand groupe.

**Pourquoi l'Âne gagne.** Supposons que le Tigre ait trouvé un étiquetage des points où aucun segment ne porte le même chiffre que ses deux extrémités. On montre, pas à pas, que dans chaque groupe il y a un point dont le chiffre est « grand ».

- Dans chacune des $512$ paires, un des deux points n'a pas le chiffre $0$ : sinon les deux points et le segment qui les joint porteraient $0$.
- Prenons un groupe de $4$ points, réunion de deux paires. Chaque paire contient un point dont le chiffre n'est pas $0$. Si ces deux points avaient tous deux le chiffre $1$, le segment qui les joint (il est marqué $1$) donnerait la victoire à l'Âne. Donc l'un d'eux a un chiffre qui n'est ni $0$ ni $1$ : **chaque groupe de $4$ contient un point dont le chiffre n'est ni $0$ ni $1$.**
- Même raisonnement pour un groupe de $8$ points, réunion de deux groupes de $4$ : chacun contient un point dont le chiffre n'est ni $0$ ni $1$ ; si les deux avaient le chiffre $2$, leur segment, marqué $2$, ferait gagner l'Âne. Donc chaque groupe de $8$ contient un point dont le chiffre n'est ni $0$, ni $1$, ni $2$.
- On continue ainsi : chaque groupe de $2^{k+1}$ points contient un point dont le chiffre n'est dans aucun de $0, 1, \ldots, k$. Pour les deux groupes de $512 = 2^9$ points ($k = 8$), chacun contient donc un point dont le chiffre n'est dans aucun de $0, 1, \ldots, 8$ : ce chiffre est $9$.

Ces deux points ont chacun le chiffre $9$, et le segment qui les joint, entre les deux groupes de $512$ points, porte aussi $9$. L'Âne a gagné : c'est contraire à l'hypothèse faite sur le Tigre. $\blacksquare$
