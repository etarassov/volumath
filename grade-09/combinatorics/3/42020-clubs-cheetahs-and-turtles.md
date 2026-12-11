---
id: "42020"
title: "Les clubs « Guépards » et « Tortues »"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 25
tags: [graphe, construction, contre-exemple, amities]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 67175 ; Математический праздник, 2023, 7 класс, задача 5 (Клепцын В.А., Раскин М.А.)"
  url: "https://problems.ru/view_problem_details_new.php?id=67175"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/67175.html"
---

## Statement

Dans une classe de $100$ élèves, certains sont amis (l'amitié est réciproque). Le $1^{\text{er}}$ septembre, plusieurs clubs sont fondés, chacun par **trois** élèves (chaque club a ses propres fondateurs). Ensuite, **chaque jour**, dans chaque club entrent tous les élèves qui sont amis avec au moins trois membres de ce club.

Le $19$ février, le club « Guépards » compte tous les élèves de la classe. Est-il possible que, le même jour, le club « Tortues » compte exactement $50$ élèves ?

## Hints

1. La réponse est oui : il faut construire un exemple d'amitiés. Pensez à deux groupes de $50$ élèves.
2. Dans chaque groupe, que se passe-t-il si tous les élèves sont amis entre eux ?
3. Il faut que le club « Guépards » arrive à « passer » d'un groupe à l'autre, mais pas le club « Tortues » : réglez le nombre d'amis que les trois fondateurs des « Tortues » ont dans l'autre groupe.

## Solution

**Réponse : oui, c'est possible.**

Séparons les élèves en deux groupes de $50$, le groupe $G_1$ et le groupe $G_2$. Dans chaque groupe, tous les élèves sont amis deux à deux. Entre les deux groupes, choisissons trois élèves $A$, $B$, $C$ du groupe $G_1$ et donnons à chacun **trois amis différents** dans $G_2$ (neuf amis en tout, tous distincts). Il n'y a aucune autre amitié.

*Le club « Guépards ».* Fondé par trois élèves de $G_2$.

- Après le $1^{\text{er}}$ jour : tout élève de $G_2$ est ami avec les trois fondateurs, donc le club contient tout $G_2$. Aucun élève de $G_1$ n'entre ce jour-là : la veille, le club ne comptait que ses trois fondateurs, et aucun élève de $G_1$ n'est ami avec trois d'entre eux. Le club a donc $50$ membres, ceux de $G_2$.
- Après le $2^{\text{e}}$ jour : $A$, $B$ et $C$ ont chacun trois amis dans $G_2$, tous membres du club : ils entrent. Un autre élève de $G_1$ n'a aucun ami dans $G_2$ : il n'entre pas.
- Après le $3^{\text{e}}$ jour : tout autre élève de $G_1$ est ami avec $A$, $B$ et $C$, qui sont membres : il entre. Le club compte alors les $100$ élèves, et cela reste vrai ensuite.

*Le club « Tortues ».* Fondé par $A$, $B$ et $C$.

- Après le $1^{\text{er}}$ jour : tout autre élève de $G_1$ est ami avec $A$, $B$ et $C$ : il entre. Le club contient $G_1$.
- Ensuite, tout élève de $G_2$ a au plus un ami dans $G_1$ (les neuf amis de $A$, $B$ et $C$ sont différents, donc chacun n'est ami que d'un seul des trois). Il n'a donc jamais trois amis dans le club : personne de $G_2$ n'entre jamais.

Le club « Tortues » compte donc exactement $50$ élèves à partir du $1^{\text{er}}$ jour, donc encore le $19$ février, alors que « Guépards » compte les $100$ élèves.
