---
id: "42022"
title: "2n villes, au moins n liaisons chacune : combien de vols peut-on annuler ?"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 40
tags: [graphe, connexite, degre, minimum, raisonnement-par-l-absurde, disjonction-de-cas]
adapted_from: null
see_also: ["4224"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 73723 ; журнал « Квант », 1973, № 2, задача M188 (Кельманс А.К.)"
  url: "https://problems.ru/view_problem_details_new.php?id=73723"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/73723.html"
---

## Statement

Entre certaines des $2n$ villes d'un pays ($n \ge 2$) il y a des vols directs, de sorte que chaque ville est reliée directement à **au moins $n$** autres villes.

1. Montrer que, si l'on annule **$n - 1$ vols** quelconques, on peut encore aller de n'importe quelle ville à n'importe quelle autre en avion (avec des escales).
2. Trouver **tous les cas** où l'on peut empêcher de voyager entre certaines villes en annulant $n$ vols.

## Hints

1. Supposez que l'annulation sépare les villes en deux groupes sans lien. Notez $k$ le nombre de villes du plus petit groupe : $k \le n$.
2. Chaque ville de ce petit groupe avait au moins $n$ vols directs mais au plus $k - 1$ vers des villes de son groupe. Combien de vols au moins ont dû partir vers l'autre groupe ?
3. Comparez le nombre de vols annulés $k(n + 1 - k)$ à $n - 1$ et à $n$. Pour quelles valeurs de $k$ y a-t-il égalité avec $n$ ?

## Solution

Supposons qu'après l'annulation de quelques vols, on ne puisse plus aller de n'importe quelle ville à n'importe quelle autre. Les villes se répartissent alors en au moins deux « groupes » entre lesquels il n'y a plus aucun vol : prenons un groupe $M$ (les villes atteignables depuis une ville donnée) et le groupe $N$ formé de toutes les autres villes. Un des deux contient au plus $n$ villes (il y en a $2n$ en tout) : disons que c'est $M$, et notons $k$ son nombre de villes, avec $1 \le k \le n$.

**Combien de vols annulés au moins ?** Une ville de $M$ avait au moins $n$ vols directs. Elle pouvait en avoir au plus $k - 1$ vers les autres villes de $M$. Elle en avait donc au moins $n - (k - 1) = n + 1 - k$ vers des villes de $N$ : tous ces vols ont été annulés, puisqu'il n'y en a plus entre $M$ et $N$. Il y a $k$ villes dans $M$, et chaque vol entre $M$ et $N$ n'est compté que pour la ville de $M$ qu'il touche. Il a donc été annulé **au moins $k(n + 1 - k)$ vols**.

**Question 1.** Pour $1 \le k \le n$, on a
$$k(n + 1 - k) - n = (k - 1)(n - k) \ge 0 ,$$
donc $k(n + 1 - k) \ge n > n - 1$. Il faut donc avoir annulé au moins $n$ vols pour séparer les villes. Avec $n - 1$ vols annulés, les villes restent toutes reliées entre elles.

**Question 2.** Si l'on annule $n$ vols et que les villes sont séparées, alors $k(n + 1 - k) \le n$, donc $(k-1)(n-k) \le 0$, donc $k = 1$ ou $k = n$.

- **$k = 1$.** Une ville $V$ est isolée : elle avait au moins $n$ vols, et on les a tous annulés (il y en a au plus $n$ annulés au total), donc $V$ avait **exactement $n$ vols**, tous annulés.
- **$k = n$.** Chaque ville de $M$ a au plus $n - 1$ vols vers $M$ et au moins $n$ en tout, donc au moins un vers $N$ ; or il n'y a que $n$ vols annulés au total pour $n$ villes dans $M$. Donc chaque ville de $M$ a **exactement un** vol vers $N$, et elle est donc liée à toutes les $n - 1$ autres villes de $M$ (sinon elle aurait besoin de plus d'un vol vers $N$). Le groupe $N$ a aussi $n$ villes et reçoit les mêmes $n$ vols : chacune de ses villes a exactement un vol vers $M$, et elle est liée à toutes les autres villes de $N$.

**Résultat.** On peut séparer les villes en annulant $n$ vols dans exactement les deux situations suivantes.

- Une ville $V$ n'est reliée qu'à $n$ autres villes, et on annule ces $n$ vols (cette ville est alors isolée).
- Les villes forment deux groupes de $n$ villes ; dans chaque groupe, toutes les villes sont reliées deux à deux ; et il y a $n$ autres vols qui relient chaque ville du premier groupe à une seule ville du second (chaque ville du second recevant un seul vol) ; on annule ces $n$ vols qui relient les deux groupes.

## Going further

Pour $n = 2$, il y a $4$ villes, et le deuxième cas est un carré (deux groupes de deux villes reliées, plus deux liaisons entre les groupes). Un contrôle systématique par ordinateur pour $n = 2$ et $n = 3$ confirme ce résultat.
