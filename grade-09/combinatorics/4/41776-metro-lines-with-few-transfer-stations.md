---
id: "41776"
title: "Un métro à lignes peu connectées"
grade: 9
theme: combinatorics
difficulty: 4
duration_min: 40
tags: [graphe, maximum, majoration, construction, denombrement]
adapted_from: null
see_also: ["41775"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 78596 ; Московская математическая олимпиада, 1966 (29-я), 1-й вариант, 8 класс, 2-й тур, задача 4"
  url: "https://problems.ru/view_problem_details_new.php?id=78596"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/78596.html"
---

## Statement

Un réseau de métro est tel que :

- chaque ligne a au moins $4$ stations, dont au plus $3$ sont des stations de **correspondance** (où on peut changer de ligne) ;
- à aucune station de correspondance ne se croisent plus de deux lignes ;
- de n'importe quelle station on peut aller à n'importe quelle autre en faisant **au plus deux changements de ligne**.

Quel est le plus grand nombre de lignes d'un tel réseau ?

## Hints

1. Choisissez une ligne $\ell$ et une station de $\ell$ qui n'est pas une station de correspondance. Combien de lignes peut-on rejoindre depuis cette station sans changer de ligne ? Avec un changement ? Avec deux ?
2. Chaque station de correspondance donne accès à une seule autre ligne.
3. Pour la construction, pensez aux $10$ villes de l'exercice 41775 : les lignes sont les villes, les stations de correspondance sont les vols directs.

## Solution

**Il y a au plus $10$ lignes.** Fixons une ligne $\ell$. Elle a au moins $4$ stations et au plus $3$ de correspondance : elle a donc une station $s$ qui n'est pas une station de correspondance. Toute autre ligne doit pouvoir être rejointe depuis $s$ avec au plus deux changements.

- Sans changement, on est sur $\ell$ : $1$ ligne.
- Avec un changement, on passe par une station de correspondance de $\ell$. Il y en a au plus $3$ et chacune ne connecte que deux lignes, donc on rejoint au plus $3$ autres lignes.
- Avec deux changements, on part d'une de ces trois lignes, qui a au plus $3$ stations de correspondance, dont une est celle qui vient d'être utilisée. Il reste au plus $2$ stations de correspondance, qui mènent chacune à une seule autre ligne : au plus $3 \times 2 = 6$ lignes.

Au total, il y a au plus $1 + 3 + 6 = 10$ lignes.

**Un réseau à $10$ lignes existe.** Reprenons le réseau de $10$ villes de l'exercice 41775 (le graphe de Petersen) : $A_1, \ldots, A_5$ et $B_1, \ldots, B_5$, avec les liaisons $A_iA_{i+1}$, $B_iB_{i+2}$ et $A_iB_i$ (indices modulo $5$). Les $10$ villes deviennent les $10$ lignes du métro, et chacune des $15$ liaisons devient une station de correspondance où se croisent les deux lignes reliées. Chaque ligne a alors exactement $3$ stations de correspondance ; on lui ajoute une quatrième station ordinaire, de sorte qu'elle ait $4$ stations. À chaque station de correspondance se croisent exactement deux lignes. Enfin, dans le réseau des villes, on peut aller de n'importe quelle ville à n'importe quelle autre avec au plus deux vols, donc ici on peut aller de n'importe quelle ligne à n'importe quelle autre avec au plus un intermédiaire, c'est-à-dire au plus deux changements.

**Réponse : $10$ lignes.**
