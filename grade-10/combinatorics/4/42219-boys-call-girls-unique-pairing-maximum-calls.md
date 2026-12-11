---
id: "42219"
title: "Les appels de la Saint-Valentin : un seul appariement possible"
grade: 10
theme: combinatorics
difficulty: 4
duration_min: 35
tags: [graphe, appariement, denombrement, maximum, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 111793 ; олимпиада Название Всероссийская олимпиада по математике год Год 2007 Этап Вариант 4 Класс Класс 8 задача Номер 07.4.8.8"
  url: "https://problems.ru/view_problem_details_new.php?id=111793"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/111793.html"
---
## Statement

Une classe compte $15$ garçons et $15$ filles. Pour la Saint-Valentin, certains garçons ont téléphoné à certaines filles pour leur souhaiter une bonne Saint-Valentin (un garçon n'a jamais téléphoné deux fois à la même fille).

On constate qu'il n'y a qu'**une seule** façon de former $15$ paires, chacune composée d'un garçon et d'une fille à qui il a téléphoné, de sorte que chaque enfant soit dans exactement une paire.

Quel est le plus grand nombre possible d'appels ?

## Hints

1. Essaie d'abord avec $2$ puis $3$ garçons et $3$ filles. Quel est le nombre maximal d'appels ? Cherche une formule.
2. Si tous les garçons avaient téléphoné à au moins deux filles, pourrais-tu former une deuxième répartition en paires ? Dessine une flèche de chaque fille vers son partenaire, et de chaque garçon vers une autre fille qu'il a appelée, puis suis les flèches.
3. Il existe donc un garçon qui n'a téléphoné qu'à une fille. Retire ce garçon et sa partenaire : combien d'appels disparaissent au plus ?
4. Pour construire l'exemple, fais appeler la fille $i$ par les garçons $1, 2, \ldots, i$.

## Solution

Notons les garçons $G_1, \ldots, G_{15}$ et les filles $F_1, \ldots, F_{15}$ de sorte que la répartition unique en paires soit $G_1 F_1$, $G_2 F_2$, …, $G_{15}F_{15}$.

**Étape 1 : un garçon n'a appelé qu'une seule fille.** Supposons que chaque garçon ait appelé au moins deux filles. Dessinons, pour chaque fille $F_i$, une flèche vers son partenaire $G_i$, et pour chaque garçon $G_i$ une flèche vers une fille qu'il a appelée **autre que** $F_i$. Chaque enfant a alors une flèche qui part de lui. En suivant les flèches à partir d'une fille quelconque, on finit par revenir sur un enfant déjà rencontré : il y a un circuit
$$F_a \to G_a \to F_b \to G_b \to \cdots \to F_a.$$
Faisons maintenant former à chaque garçon du circuit une paire avec la fille vers laquelle il pointe (c'est-à-dire $G_a$ avec $F_b$, etc.), et gardons les autres paires telles quelles. Cela donne une deuxième répartition en paires valide, ce qui contredit l'unicité. Donc un garçon, disons $G_k$, n'a appelé qu'une fille, nécessairement sa partenaire $F_k$.

**Étape 2 : récurrence.** Retirons la paire $G_k F_k$. Il reste $14$ garçons, $14$ filles, et la répartition en paires des autres reste unique (sinon, ajouter $G_kF_k$ donnerait une deuxième répartition en paires pour la classe entière). On peut donc recommencer. Combien d'appels disparaissent quand on retire $G_k$ et $F_k$ ? Les appels de $G_k$ (un seul), et les appels reçus par $F_k$ de la part des autres garçons : au total, au plus $15$ appels, puisque $F_k$ ne peut avoir reçu que $15$ appels au maximum, y compris celui de $G_k$. Au deuxième tour, il disparaît au plus $14$ appels, puis $13$, et ainsi de suite.

Le nombre total d'appels est donc au plus
$$15 + 14 + \cdots + 2 + 1 = 120.$$

**Étape 3 : $120$ est atteint.** Faisons appeler la fille $F_i$ par les garçons $G_1, G_2, \ldots, G_i$, pour tout $i$. Il y a $1 + 2 + \cdots + 15 = 120$ appels. Le garçon $G_{15}$ n'a appelé que $F_{15}$ ; il est donc forcément en paire avec elle. Puis $G_{14}$ n'a appelé que $F_{14}$ et $F_{15}$, dont $F_{15}$ est prise : il est avec $F_{14}$. Et ainsi de suite jusqu'à $G_1$ avec $F_1$. La répartition en paires est bien unique.

**Réponse.** Le plus grand nombre possible d'appels est $120$.
