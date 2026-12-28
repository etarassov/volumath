# Exercice 7 — plus petite valeur possible de $a_{672}$

**Énoncé.** $a_1 \le a_2 \le \dots \le a_{672}$ réels, $a_1 + \dots + a_{672} = 2018$, et pour tout $n \le 672$ on peut choisir $n$ nombres parmi les $a_i$ dont la somme est entière. Plus petite valeur possible de $a_{672}$ ?

**Réponse : $a_{672} = 3 + \dfrac{1}{224} = \dfrac{673}{224}$.**

Remarque : l'ordre $a_1 \le \dots \le a_{672}$ ne sert qu'à dire que $a_{672} = M$ est le **plus grand** des nombres. Les $a_i$ peuvent être négatifs ou non entiers : rien ne l'interdit.

---

## Vérifications numériques (Python, `fractions.Fraction`, exact)


- Construction $224 \times 3$ et $448 \times (3 + 1/224)$ : somme $= 2018$, et pour **chaque** $n = 1, \dots, 672$ il existe un $n$-uplet de somme entière (énumération de toutes les répartitions possibles « $i$ copies de la première valeur, $j$ de la seconde »). Aucun $n$ en échec.
- Seconde construction (voir plus bas) $222 \times 3$, $1 \times (3 - 1/224)$, $449 \times (3 + 1/224)$ : somme $2018$, tous les $n$ marchent.
- Analogues « $3k$ nombres de somme $9k + 2$ » avec $k$ copies de $3$ et $2k$ copies de $3 + 1/k$ : vérifiés pour $k = 1, \dots, 29$.
- Formule de borne inférieure « meilleur $n$ » (solution C) : $\max_n \min_T \max\left(\frac{T}{n}, \frac{2-T}{672-n}\right) = \frac{1}{224}$ calculée exactement.
- Force brute sur petits cas (valeurs sur une grille de pas $1/12$, toutes les combinaisons) : $N = 3$, somme $2$ $\to$ min du max $= 1$ (exemple $0, 1, 1$) ; $N = 6$, somme $2$ $\to$ $1/2$ (exemple $0, 0, \frac12, \frac12, \frac12, \frac12$) ; $N=4$, somme $1$ $\to$ $1/2$ ; $N = 6$, somme $1$ $\to$ $1/3$. Tout concorde avec le schéma $1/k$ pour $N = 3k$, somme $2$ (après décalage).

Aucun doute sur la réponse.

---

## Comment trouver la réponse (heuristique)

1. **Borne naïve par la moyenne.** Le plus grand est au moins la moyenne : $M \ge 2018/672 = 3 + 2/672$. Mais si tous valaient $2018/672$, aucun n'est entier : $n = 1$ échoue. Donc la réponse est un peu au-dessus de $3 + 2/672$.
2. **Décaler.** $2018 = 3 \cdot 672 + 2$. On pose $b_i = a_i - 3$ : la somme d'un $n$-uplet change de $3n$, entier, donc l'intégralité est inchangée. Maintenant $\sum b_i = 2$ et on veut un maximum $m = \max b_i$ le plus petit possible.
3. **Petits cas.** $3$ nombres de somme $2$ : $0, 1, 1$ marche ($n=1$ : $0$ ; $n=2$ : $1+1$ ; $n=3$ : tout), max $1$. $6$ nombres de somme $2$ : $0, 0, \frac12, \frac12, \frac12, \frac12$, max $\frac12$. On devine pour $3k$ nombres : $k$ zéros et $2k$ copies de $\frac1k$, max $\frac1k$. Avec $672 = 3 \cdot 224$ : max $\frac{1}{224}$.
4. **Pourquoi $n = 224$ ?** Dans la construction, les sous-ensembles « critiques » sont ceux qui contiennent $0$, $224$ ou $448$ copies de $\frac{1}{224}$ ; le partage $224 / 448$ coupe la somme $2$ en $0 + 2$ ou $1 + 1$. Pour la preuve, on cherche le $n$ qui force le plus : un $n$-uplet de somme entière $T$ et son complément (somme $2 - T$, entière aussi). Il faut couper « $2$ » en deux entiers proportionnellement à $n$ et $672 - n$ ; c'est impossible sans « arrondir » précisément quand $2n/672$ n'est pas entier, et l'arrondi coûte le plus quand $n = 224$ (voir solution C).

---

## Solution A — décalage et absurde avec $n = 224$ (la solution « officielle »)

Posons $b_i = a_i - 3$. Alors $\sum b_i = 2018 - 2016 = 2$, et une somme de $n$ nombres $a_i$ est entière si et seulement si la somme des $b_i$ correspondants l'est (elles diffèrent de $3n$).

Supposons par l'absurde $a_{672} < 3 + \frac{1}{224}$, c'est-à-dire $b_i < \frac{1}{224}$ pour tout $i$.

Par hypothèse ($n = 224$), on peut choisir $224$ nombres dont la somme des $b$, notée $T$, est entière. Comme chacun est $< \frac1{224}$, $T < 224 \cdot \frac1{224} = 1$, et $T$ entier donne $T \le 0$.

Les $448$ autres ont pour somme des $b$ : $2 - T \ge 2$. Mais chacun est $< \frac1{224}$, donc cette somme est $< 448 \cdot \frac1{224} = 2$. Contradiction. Donc $a_{672} \ge 3 + \frac1{224}$.

**Construction.** $224$ nombres égaux à $3$ et $448$ égaux à $3 + \frac1{224}$ (rangés dans l'ordre croissant). Somme : $224 \cdot 3 + 448 \cdot 3 + \frac{448}{224} = 2016 + 2 = 2018$. Pour $n$ donné :

- $n \le 224$ : prendre $n$ fois $3$, somme $3n$ entière ;
- $224 < n \le 448$ : prendre $224$ fois $3 + \frac1{224}$ (apport fractionnaire $1$) et $n - 224 \le 224$ fois $3$ ; somme $3n + 1$ ;
- $448 < n \le 672$ : prendre les $448$ nombres $3 + \frac1{224}$ et $n - 448 \le 224$ fois $3$ ; somme $3n + 2$.

Le minimum vaut donc $3 + \frac1{224} = \frac{673}{224}$.

*Techniques :* changement de variable (décalage qui préserve l'intégralité) ; raisonnement par l'absurde ; majoration d'une somme par (nombre de termes) $\times$ (maximum) ; « entier $< 1$ $\Rightarrow$ entier $\le 0$ » ; passage au complémentaire ; construction explicite + vérification cas par cas.

*Piège :* on n'a **pas** le droit de dire $T \in \{0, 1\}$ ou $T \ge 0$ : les $b_i$ peuvent être négatifs. Heureusement on n'utilise que $T \le 0$.

---

## Solution B — directe, sans décalage ni absurde (dichotomie sur un entier)

Notons $M = a_{672}$, le plus grand. Choisissons $224$ nombres de somme entière $A$ ; les $448$ autres ont pour somme $2018 - A$, entière aussi. Comme tout nombre est $\le M$ :
$$A \le 224 M \qquad \text{et} \qquad 2018 - A \le 448 M.$$
L'entier $A$ vérifie $A \ge 673$ ou $A \le 672$.

- Si $A \ge 673$ : $224 M \ge 673$, donc $M \ge \frac{673}{224}$.
- Si $A \le 672$ : $448 M \ge 2018 - 672 = 1346$, donc $M \ge \frac{1346}{448} = \frac{673}{224}$.

Dans les deux cas $M \ge \frac{673}{224}$. Même construction que A.

*Lecture « moyennes » (pour l'intuition) :* $M$ dépasse la moyenne du groupe de $224$, soit $A / 224$, et celle du groupe de $448$, soit $(2018 - A)/448$. Si $A$ pouvait valoir $2018/3 \approx 672{,}67$, les deux moyennes seraient égales à $2018/672$. Mais $A$ est entier, donc l'un des deux groupes est « trop chargé » : soit $A \ge 673$, soit le complément porte $\ge 1346$. Les deux arrondis donnent exactement la même borne $\frac{673}{224}$, signe que $224$ est le bon choix.

*Techniques :* encadrement d'une somme par le maximum ; disjonction de cas sur un entier ($A \le 672$ ou $A \ge 673$) ; complémentaire ; preuve directe (pas d'absurde) ; moyenne $\le$ maximum.

*Intérêt pédagogique :* même idée que A, mais sans décalage ni absurde : l'élève voit que la clé est uniquement « deux entiers de somme $2018$ ne peuvent pas être répartis proportionnellement $1 : 2$ ».

---

## Solution C — la version générale : quel $n$ choisir, et pourquoi $224$ est optimal

Avec $b_i = a_i - 3$ et $m = \max b_i$ (somme des $b_i$ : $2$). Fixons un $n$ entre $1$ et $671$ et un $n$-uplet de somme entière $T$. Son complément a pour somme l'entier $2 - T$. Alors
$$T \le n\,m \qquad \text{et} \qquad 2 - T \le (672 - n)\,m.$$
- Si $T \ge 1$ : $m \ge \frac1n$.
- Si $T \le 0$ : $m \ge \frac{2}{672-n}$.

Donc **pour tout $n$** : $m \ge \min\left(\frac1n, \frac{2}{672 - n}\right)$.

La première fraction décroît en $n$, la seconde croît ; le minimum des deux est le plus grand quand elles sont égales : $672 - n = 2n$, soit $n = 224$, et alors $m \ge \frac1{224}$. Exemples : $n = 1$ donne seulement $m \ge \frac{2}{671}$ (à peine mieux que la moyenne $\frac{2}{672}$) ; $n = 200$ donne $\min(\frac1{200}, \frac{2}{472}) = \frac{1}{236}$ ; $n = 300$ donne $\frac{1}{300}$ ; $n = 448$ donne $\min(\frac{1}{448}, \frac{2}{224})$ — attention, ici il faut aussi regarder $T \ge 2$ / $T \le 1$, ce qui redonne $\min(\frac{2}{448}, \frac{1}{224}) = \frac1{224}$ : c'est le complémentaire de $n = 224$.

Version générale correcte (toutes les coupures) : pour un entier $t$, « $T \ge t$ ou $T \le t - 1$ » donne $m \ge \min\left(\frac{t}{n}, \frac{2 - t + 1}{672 - n}\right)$, et on choisit le meilleur $t$. Le calcul exact (Python) du meilleur couple $(n, t)$ donne $\frac1{224}$, atteint pour $(n,t) = (224, 1)$ et $(448, 2)$ seulement. Comme la construction atteint $\frac1{224}$, aucune autre valeur de $n$ ne peut faire mieux — et une seule condition ($n = 224$) suffit pour la borne : les $671$ autres conditions ne servent que pour vérifier la construction.

**Généralisation.** $N = 3k$ nombres, somme $3 \cdot N + 2$ (ou $q N + 2$, $q$ entier) : réponse $q + \frac1k$, avec $n = k$. Plus généralement pour $N$ nombres de somme $qN + r$ ($0 < r < N$), la même méthode donne $m \ge \max_n \min_t \max\left(\frac{t}{n}, \frac{r - t + 1}{N - n}\right)$ ; mais **attention**, cette borne n'est pas toujours atteinte (force brute : $N = 5$, $r = 3$ donne $\frac34$ par la formule alors que le meilleur trouvé sur la grille est $1$). Pour $N = 3k$, $r = 2$ elle l'est. Ne pas présenter cette généralisation comme un théorème.

*Techniques :* paramétrer la preuve par $n$ ; optimisation d'un minimum de deux fonctions monotones (point d'égalité) ; recherche du « certificat » le plus fort ; méta-raisonnement : borne + construction qui coïncident $\Rightarrow$ optimum.

---

## Autre construction (pour montrer que l'extrémal n'est pas unique)

$222$ nombres égaux à $3$, un égal à $3 - \frac1{224}$, et $449$ égaux à $3 + \frac1{224}$. Somme : $2016 + \frac{449 - 1}{224} = 2018$, max $3 + \frac1{224}$. Vérifié par ordinateur pour tous les $n$. (Par exemple $n = 223$ : $221$ fois $3$, plus $3 - \frac1{224}$ et $3 + \frac1{224}$.) Le cas d'égalité de la preuve A force seulement : soit le $224$-uplet est formé de $224$ copies de $3 + \frac1{224}$, soit son complément est formé de $448$ telles copies ; le reste a de la liberté.

---

## Tentatives naïves qui échouent

### 1. « Le plus grand est au moins la moyenne. »
$M \ge 2018/672 = 3 + \frac{2}{672}$. Juste, mais pas atteint : tous égaux à $2018/672$ ne donnent aucun nombre entier ($n = 1$ échoue). **Leçon :** la borne de la moyenne ignore l'hypothèse d'intégralité ; il faut se demander *quelle* hypothèse empêche l'égalité, et l'exploiter. Récupération : l'intégralité force des sommes partielles à « sauter » à un entier, ce qui charge un groupe plus que la moyenne.

### 2. « J'utilise $n = 1$ (ou $n = 2$, $n = 671$). »
$n = 1$ : un des $a_i$ est entier, disons $a_j \le 3$ ou $a_j \ge 4$. Si $a_j \ge 4$ c'est fini... sinon les $671$ autres ont somme $\ge 2015$, donc $M \ge 2015/671 = 3 + \frac{2}{671}$. Très faible. $n = 671$ revient au même (complémentaire). **Leçon :** chaque valeur de $n$ donne une borne ; il faut calculer laquelle est la plus forte (solution C). Le choix de $n$ se lit sur les petits cas ou sur la construction : là où « l'arrondi » est le plus coûteux, c'est-à-dire $n = N/3$ quand le surplus vaut $2$.

### 3. « Je mets tout l'excédent sur un ou deux nombres » / « je l'étale sur tous ».
- $670$ fois $3$ et deux fois $4$ : marche (on prend des $3$), mais $M = 4$, très loin.
- $671$ fois $3 + \frac{2}{671}$ et un $3$ : $n = 2$ échoue (il n'y a qu'un nombre entier, et deux copies de $3 + \frac2{671}$ donnent une partie fractionnaire $\frac4{671}$).
- Tous égaux : $n = 1$ échoue.

**Leçon :** il faut étaler l'excédent $2$ sur assez de nombres pour que $M$ soit petit, mais en gardant assez de nombres « entiers » pour compléter chaque taille $n$. Le compromis : excédent par « paquets » de somme $1$ (ici $224$ copies de $\frac1{224}$) et assez de $3$ ($224$) pour combler les trous entre $0$, $224$, $448$. C'est exactement l'équilibre $224 = 672 - 448$.

### 4. Erreur de rigueur fréquente : « la somme $T$ des $224$ décalés vaut $0$ ou $1$ ».
Faux : les $b_i$ peuvent être négatifs, $T$ peut valoir $-5$. **Leçon :** n'utiliser que ce qui est démontré ($T < 1$ donc $T \le 0$), ce qui suffit.

### 5. « On peut supposer que les nombres ne prennent que deux valeurs. »
Légitime pour **chercher** la construction, pas pour la borne inférieure. **Leçon :** séparer clairement « trouver un exemple » et « prouver que l'on ne peut pas faire mieux ».
