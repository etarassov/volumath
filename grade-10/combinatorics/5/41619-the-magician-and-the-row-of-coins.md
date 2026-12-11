---
id: "41619"
title: "Le magicien et la rangée de pièces"
grade: 10
theme: combinatorics
difficulty: 5
duration_min: 60
tags: [tour-de-magie, strategie, double-comptage, puissances-de-deux, parite, construction]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 64585 et 64591, réunies ici ; Турнир городов, XXIX турнир (2007/2008), осенний тур, сложный вариант, 8-9 класс, задача 6 et 10-11 класс, задача 5 (автор Грибок С.)"
  url: "https://problems.ru/view_problem_details_new.php?id=64585"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/64585.html"
---

## Statement

On bande les yeux d'un magicien. Un spectateur aligne $N$ pièces identiques, en choisissant
lui-même lesquelles sont côté pile et lesquelles côté face. Il écrit ensuite sur une feuille un
entier de $1$ à $N$ et le montre à tous. En voyant ce nombre, l'assistant du magicien désigne
une des pièces de la rangée, et le spectateur la retourne. On enlève alors le bandeau du
magicien : il regarde la rangée et annonce le nombre écrit, sans jamais se tromper.

Le magicien et son assistant se sont mis d'accord sur une méthode avant le spectacle, mais ne
communiquent ensuite que par la pièce retournée.

1. Montrer que le tour est possible pour $N = 2$.
2. Montrer que si le tour est possible pour $N = k$, il est aussi possible pour $N = 2k$.
3. Trouver toutes les valeurs de $N$ pour lesquelles le tour est possible.

## Hints

1. Pour $N = 2$, le magicien peut ne regarder qu'une seule des deux pièces.
2. Pour $N = 2k$, range mentalement les pièces en deux lignes de $k$. Sous chaque colonne,
   note si les deux pièces sont du même côté ou non : cela donne une rangée de $k$
   « pièces » virtuelles. Retourner une vraie pièce de la colonne $j$ retourne la pièce
   virtuelle $j$, quelle que soit la ligne choisie. Le choix de la ligne peut servir à autre
   chose.
3. Pour la question 3 : une méthode associe à chaque disposition des $N$ pièces un nombre de
   $1$ à $N$. Quand on retourne une pièce d'une disposition, on obtient une de ses $N$
   « voisines ». Que doivent valoir les nombres associés aux $N$ voisines d'une disposition ?
4. Compte combien de dispositions sont associées à chaque nombre.

## Solution

Une méthode, c'est une règle $f$ qui associe à chaque disposition des pièces le nombre annoncé
par le magicien, plus une règle pour l'assistant. Le tour marche quand, pour toute disposition
de départ et tout nombre $m$ de $1$ à $N$, l'assistant peut retourner une pièce de façon que la
nouvelle disposition $D'$ vérifie $f(D') = m$.

**1. Pour $N = 2$.** Le magicien regarde seulement la première pièce : pile, il annonce $1$ ;
face, il annonce $2$. Si la première pièce indique déjà le bon nombre, l'assistant fait retourner
la seconde pièce ; sinon, il fait retourner la première.

**2. De $k$ à $2k$.** On numérote les pièces de $1$ à $2k$ et on les range mentalement en deux
lignes : les pièces $1$ à $k$ en haut, les pièces $k + 1$ à $2k$ en bas, la pièce $j$ au-dessus
de la pièce $k + j$. Sous la colonne $j$, on écrit « pile » si les deux pièces de la colonne sont
du même côté, « face » sinon. On obtient une rangée virtuelle $V$ de $k$ pièces.

*Règle du magicien.* Il applique la méthode pour $k$ pièces à la rangée virtuelle $V$ et obtient
un nombre $n$ entre $1$ et $k$. Si la ligne du haut contient un nombre pair de faces, il annonce
$n$ ; sinon il annonce $n + k$.

*Règle de l'assistant.* Le spectateur a écrit $m$. On pose $m' = m$ si $m \leq k$, et
$m' = m - k$ sinon. Retourner une pièce de la colonne $j$, en haut ou en bas, retourne la pièce
virtuelle $j$ et seulement elle. La méthode pour $k$ pièces indique donc une colonne $j$ telle
qu'après avoir retourné une pièce de cette colonne, le magicien trouvera $n = m'$. Reste à choisir
la ligne : retourner la pièce du haut change la parité du nombre de faces de la ligne du haut,
retourner celle du bas ne la change pas. L'assistant choisit donc la ligne qui donne la parité
voulue : paire si $m \leq k$, impaire si $m > k$.

Le magicien retrouve alors $n = m'$ et la bonne parité, donc il annonce $m$.

**3. Les valeurs possibles.** D'après 1 et 2, le tour est possible pour $N = 2, 4, 8, 16, \ldots$,
et aussi pour $N = 1$, où il n'y a rien à deviner. Il est donc possible pour toutes les
puissances de $2$. Montrons qu'il est impossible pour les autres valeurs.

Supposons que le tour marche pour $N$ pièces, avec la règle $f$. Il y a $2^N$ dispositions, et
chacune a exactement $N$ **voisines**, obtenues en retournant une pièce. Partant d'une
disposition $D$, l'assistant doit pouvoir atteindre chacun des $N$ nombres, et il n'a que $N$
voisines à sa disposition. Donc les $N$ voisines de $D$ reçoivent les $N$ nombres $1, 2, \ldots, N$,
**chacun exactement une fois**.

Notons $G_i$ l'ensemble des dispositions $D$ telles que $f(D) = i$, et $g_i$ leur nombre.
Prenons deux nombres $i \neq j$ et comptons les couples $(D, E)$ de dispositions voisines avec
$D$ dans $G_i$ et $E$ dans $G_j$.

- Chaque $D$ de $G_i$ a exactement une voisine dans $G_j$ : il y a $g_i$ couples.
- Chaque $E$ de $G_j$ a exactement une voisine dans $G_i$ : il y a $g_j$ couples.

Donc $g_i = g_j$ : tous les $g_i$ sont égaux à un même nombre $g$. Comme chaque disposition est
dans un des $N$ ensembles, $N \times g = 2^N$. Ainsi $N$ divise $2^N$, et les seuls diviseurs de
$2^N$ sont des puissances de $2$.

**Le tour est possible exactement quand $N$ est une puissance de $2$** ($N = 1, 2, 4, 8, \ldots$).

## Going further

On peut généraliser la question 2 : si le tour est possible pour $N = a$ et pour $N = b$, il est
possible pour $N = ab$. On range les pièces en un rectangle de $a$ lignes et $b$ colonnes ; à
droite de chaque ligne on note pile si elle contient un nombre pair de faces, face sinon, et de
même sous chaque colonne. Retourner la pièce située à l'intersection de la ligne $r$ et de la
colonne $c$ retourne exactement la pièce virtuelle $r$ de la rangée de droite et la pièce
virtuelle $c$ de la rangée du bas.
