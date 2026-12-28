**Exercice 1.** *Soient $a, b > 0$. Montrer que* $\frac{a^3 + b^3}{a^2 + b^2} \ge \frac{a + b}{2}$.

**Solution 1 (produit en croix).** Comme $a^2 + b^2 > 0$, il faut montrer $2(a^3 + b^3) \ge (a + b)(a^2 + b^2)$. Or

$$2(a^3 + b^3) - (a + b)(a^2 + b^2) = a^3 + b^3 - a^2 b - ab^2 = a^2(a - b) - b^2(a - b) = (a - b)^2(a + b) \ge 0.$$

Égalité si et seulement si $a = b$.

**Solution 2 (on factorise d'abord).** On a $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$. On divise par $a + b > 0$ : il reste à montrer $2(a^2 - ab + b^2) \ge a^2 + b^2$, c'est-à-dire $(a - b)^2 \ge 0$.

**Solution 3 (on intercale une fraction).** On montre

$$\frac{a^3 + b^3}{a^2 + b^2} \ge \frac{a^2 + b^2}{a + b} \ge \frac{a + b}{2}.$$

À gauche, le produit en croix donne $(a^3 + b^3)(a + b) - (a^2 + b^2)^2 = ab(a - b)^2 \ge 0$. À droite, il donne $2(a^2 + b^2) - (a + b)^2 = (a - b)^2 \ge 0$.

---

**Exercice 2.** *Existe-t-il trois entiers $a, b, c$ deux à deux distincts tels que $a + 2b$, $b + 2c$, $c + 2a$ soient, dans un certain ordre, trois entiers consécutifs ?*

**Réponse : non.**

**Solution 1 (le nombre du milieu).** Trois entiers consécutifs $n - 1, n, n + 1$ ont pour somme $3n$. Ici la somme vaut $3(a + b + c)$, donc le nombre du milieu est $n = a + b + c$. Les écarts des trois nombres au milieu sont

$$(a + 2b) - n = b - c, \qquad (b + 2c) - n = c - a, \qquad (c + 2a) - n = a - b.$$

L'un des trois nombres est celui du milieu, donc l'un de ces écarts est nul : deux des entiers $a, b, c$ sont égaux. Contradiction.

**Solution 2 (le plus grand).** L'énoncé ne change pas quand on remplace $a, b, c$ par $b, c, a$. On peut donc supposer que $a$ est le plus grand. Alors

$$(c + 2a) - (b + 2c) = (a - b) + (a - c).$$

Les entiers $a - b$ et $a - c$ sont strictement positifs et distincts, donc leur somme vaut au moins $1 + 2 = 3$. Or deux nombres parmi trois entiers consécutifs diffèrent d'au plus $2$. Contradiction.

---

**Exercice 3.** *Soient $x, y, z > 0$ tels que $x^2 + y^2 + z^2 = 12$. Montrer que* $x + y + z + \frac{32}{xyz} \ge 10$.

Il y a égalité pour $x = y = z = 2$ : $6 + 4 = 10$. Chaque inégalité utilisée doit être une égalité en ce point.

**Une borne utile.** Par IAG, $x^2 y^2 z^2 \le \left(\frac{x^2 + y^2 + z^2}{3}\right)^3 = 4^3 = 64$, donc $xyz \le 8$.

**Solution 1 (on coupe la fraction en deux).** Pour $x = y = z = 2$, on a $\frac{16}{xyz} = 2$, la même valeur que $x$, $y$ et $z$. L'IAG à quatre termes donne

$$x + y + z + \frac{16}{xyz} \ge 4\sqrt[4]{xyz \cdot \frac{16}{xyz}} = 4\sqrt[4]{16} = 8.$$

Et $xyz \le 8$ donne $\frac{16}{xyz} \ge 2$. On additionne : la somme est au moins $8 + 2 = 10$.

**Solution 2 (une seule variable).** Posons $t = \sqrt[3]{xyz}$. Alors $0 < t \le 2$ et, par IAG, $x + y + z \ge 3t$. Il suffit donc de montrer $3t + \frac{32}{t^3} \ge 10$, c'est-à-dire $3t^4 - 10t^3 + 32 \ge 0$. Le nombre $2$ est une racine :

$$3t^4 - 10t^3 + 32 = (t - 2)(3t^3 - 4t^2 - 8t - 16).$$

Le premier facteur est négatif ou nul. Le second est strictement négatif : comme $t \le 2$, on a $3t^3 \le 6t^2$, donc il est au plus égal à $2t^2 - 8t - 16 = 2t(t - 4) - 16 < 0$. Le produit est positif ou nul.

---

**Exercice 4.** *Soient $a, b, c, d$ des réels distincts et non nuls tels que $a + b + c + d = 0$ et $\frac1a + \frac1b + \frac1c + \frac1d = 0$. Montrer que deux des quatre nombres ont une somme nulle.*

**Solution 1 (on élimine $d$).** On a $d = -(a + b + c)$, donc $a + b + c \ne 0$ et

$$\frac1a + \frac1b = \frac{1}{a + b + c} - \frac1c, \qquad\text{soit}\qquad \frac{a + b}{ab} = \frac{-(a + b)}{c(a + b + c)}.$$

On passe tout à gauche et on réduit au même dénominateur :

$$(a + b) \cdot \frac{c(a + b + c) + ab}{abc(a + b + c)} = 0.$$

Or $c(a + b + c) + ab = c^2 + ac + bc + ab = (c + a)(c + b)$. Donc $(a + b)(b + c)(c + a) = 0$, et l'une des trois sommes est nulle.

**Solution 2 (une identité).** On multiplie la seconde condition par $abcd$ : $bcd + acd + abd + abc = 0$. On développe ensuite

$$(a + b)(a + c)(a + d) = a^3 + a^2(b + c + d) + (abc + abd + acd) + bcd.$$

Comme $b + c + d = -a$, les deux premiers termes s'annulent. Il reste $abc + abd + acd + bcd = 0$. L'un des trois facteurs est donc nul.

**Solution 3 (par paires).** Comme $c + d = -(a + b)$, la seconde condition s'écrit $(a + b)\left(\frac{1}{ab} - \frac{1}{cd}\right) = 0$, donc $a + b = 0$ ou $ab = cd$. De même, $a + c = 0$ ou $ac = bd$. Si aucune des deux sommes n'est nulle, alors $ab = cd$ et $ac = bd$. En divisant, $\frac bc = \frac cb$, donc $b^2 = c^2$. Comme $b \ne c$, on obtient $b + c = 0$.

---

**Exercice 5.** *Soient $a, b, c > 0$ tels que $abc = 1$. Montrer que*

$$2(a^2 + b^2 + c^2)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) \ge 3(a + b + c + ab + bc + ca).$$

**Notations.** $S = a + b + c$, $Q = ab + bc + ca$, $X = a^2 + b^2 + c^2$ et $Y = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}$. Comme $abc = 1$, on a $\frac1a + \frac1b + \frac1c = Q$. Par IAG, $S \ge 3$ et $Q \ge 3$, car les produits valent $1$.

**Solution.** *Étape 1 : $X \ge S$.* On sait que $3X \ge S^2$, donc $X \ge S \cdot \frac S3 \ge S$, puisque $S \ge 3$.

*Étape 2 : $Y \ge Q$.* C'est l'étape 1 appliquée à $\frac1a, \frac1b, \frac1c$, qui sont positifs, de produit $1$ et de somme $Q$.

*Étape 3 : on coupe le produit en deux.* On a $XY \ge SQ$, donc

$$2XY \ge SQ + SQ \ge 3Q + 3S,$$

en utilisant $S \ge 3$ dans le premier produit et $Q \ge 3$ dans le second. Égalité pour $a = b = c = 1$.

---

**Exercice 6.** *Soient $a, b, c$ des réels non nuls tels que $a^2 + b + c = \frac1a$, $b^2 + c + a = \frac1b$ et $c^2 + a + b = \frac1c$. Montrer que $a, b, c$ ne peuvent pas être distincts deux à deux.*

On suppose $a, b, c$ distincts deux à deux, et on pose $s = a + b + c$. On multiplie la première équation par $a$, avec $b + c = s - a$ :

$$a^3 - a^2 + sa = 1, \qquad\text{et de même}\qquad b^3 - b^2 + sb = 1, \qquad c^3 - c^2 + sc = 1.$$

**Solution 1 (on soustrait deux fois).** On soustrait les deux premières et on divise par $a - b \ne 0$ :

$$a^2 + ab + b^2 - (a + b) + s = 0.$$

De même, avec $b$ et $c$ : $b^2 + bc + c^2 - (b + c) + s = 0$. On soustrait ces deux égalités :

$$a^2 - c^2 + b(a - c) - (a - c) = 0.$$

On divise par $a - c \ne 0$ : $a + b + c = 1$, donc $s = 1$. L'équation de $a$ devient $a^3 - a^2 + a - 1 = 0$, soit $(a - 1)(a^2 + 1) = 0$, donc $a = 1$. De même $b = 1$. Contradiction.

**Solution 2 (un polynôme).** Les nombres $a, b, c$ sont trois racines distinctes de $P(t) = t^3 - t^2 + st - 1$, donc $P(t) = (t - a)(t - b)(t - c)$. Le coefficient de $t^2$ donne $a + b + c = 1$, donc $s = 1$. Alors $P(t) = (t - 1)(t^2 + 1)$ n'a qu'une seule racine réelle. Contradiction.

---

**Exercice 7.** *Soient $a_1 \le a_2 \le \cdots \le a_{672}$ des réels de somme $2018$. On suppose que, pour tout $n \le 672$, on peut choisir $n$ de ces nombres dont la somme est entière. Quelle est la plus petite valeur que peut prendre $a_{672}$ ?*

**Réponse :** $3 + \frac{1}{224} = \frac{673}{224}$.

**Minoration, solution 1 (directe).** Notons $M = a_{672}$ le plus grand nombre. On choisit $224$ nombres dont la somme $A$ est entière. Les $448$ autres ont pour somme $2018 - A$. Donc $A \le 224M$ et $2018 - A \le 448M$.

- Si $A \ge 673$, alors $M \ge \frac{673}{224}$.
- Sinon $A \le 672$, car $A$ est entier. Alors $448M \ge 2018 - 672 = 1346$, donc $M \ge \frac{1346}{448} = \frac{673}{224}$.

**Minoration, solution 2 (on retire $3$).** On pose $b_i = a_i - 3$. La somme des $b_i$ vaut $2018 - 2016 = 2$, et une somme de $b_i$ est entière exactement quand la somme des $a_i$ correspondants l'est. Supposons tous les $b_i < \frac{1}{224}$. On choisit $224$ nombres $b_i$ dont la somme $T$ est entière. Alors $T < 1$, donc $T \le 0$. Les $448$ autres ont une somme $2 - T \ge 2$, mais aussi strictement inférieure à $448 \times \frac{1}{224} = 2$. Contradiction.

**Exemple.** On prend $224$ nombres égaux à $3$ et $448$ nombres égaux à $3 + \frac{1}{224}$. Leur somme est $2016 + 2 = 2018$. Pour choisir $n$ nombres :

- si $n \le 224$, on prend $n$ fois le nombre $3$ ;
- si $224 < n \le 448$, on prend $224$ grands nombres et $n - 224$ fois le nombre $3$ ;
- si $n > 448$, on prend les $448$ grands nombres et $n - 448$ fois le nombre $3$.

**D'où vient $224$ ?** Avec $n$ nombres au lieu de $224$, la solution 2 montre que le plus grand $b_i$ vaut au moins le plus petit des deux nombres $\frac1n$ et $\frac{2}{672 - n}$. Cette borne est la meilleure quand les deux sont égaux : $672 - n = 2n$, soit $n = 224$.

---

**Exercice 8.** *Déterminer toutes les suites de réels telles que $a_1 = 1$, $a_2 = 2$ et que, pour tous entiers $m, n, k \ge 1$ deux à deux distincts, au moins l'une des égalités $a_n + a_m = a_{m+n}$, $a_n + a_k = a_{n+k}$, $a_m + a_k = a_{m+k}$ soit vraie.*

**Réponse :** la seule suite est $a_n = n$. Elle convient, car les trois égalités sont alors toujours vraies.

**Vocabulaire.** On pose $d_n = a_n - n$. Alors $d_1 = d_2 = 0$, et $a_x + a_y = a_{x+y}$ équivaut à $d_x + d_y = d_{x+y}$. Pour $x \ne y$, la paire $\{x, y\}$ est *bonne* si cette égalité est vraie, *mauvaise* sinon. L'hypothèse devient :

> **(T)** Si $\{u, v\}$ et $\{u, w\}$ sont mauvaises, avec $u, v, w$ distincts, alors $\{v, w\}$ est bonne.

Une suite $d$ est *admissible* si elle vérifie (T) et $d_1 = d_2 = 0$. On va montrer que toute suite admissible est nulle.

Un entier $k \ge 2$ est un *saut* si $d_{k+1} \ne d_k$, c'est-à-dire si $\{1, k\}$ est mauvaise. Par (T) avec $u = 1$ :

> **(S)** Si $j$ et $k$ sont deux sauts distincts, alors $d_{j+k} = d_j + d_k$.

**Lemme 0.** *Si $d$ est constante, égale à $c$, à partir d'un certain rang, alors $c = 0$.* En effet, si $c \ne 0$, on a $c + c \ne c$, et trois grands indices distincts forment trois mauvaises paires.

**Lemme 1.** *$d_3 = 0$.* Supposons $d_3 \ne 0$. Alors $\{1, 2\}$ est mauvaise. Pour tout $k \ge 3$, l'une des paires $\{1, k\}$, $\{2, k\}$ est donc bonne : $d_{k+1} = d_k$ ou $d_{k+2} = d_k$.

S'il n'y a aucun saut $k \ge 3$, la suite est constante et non nulle à partir du rang $3$, ce que le lemme 0 interdit. Sinon, soit $k \ge 3$ un saut. Alors $d_{k+2} = d_k \ne d_{k+1}$, donc $k + 1$ est aussi un saut. De proche en proche, tous les entiers à partir de $k$ sont des sauts, et la suite alterne entre une valeur $\alpha$ aux grands indices pairs et une valeur $\beta \ne \alpha$ aux grands indices impairs. Par (S) avec deux indices pairs, $\alpha = 2\alpha$, donc $\alpha = 0$. Avec deux indices impairs, $\alpha = 2\beta$, donc $\beta = 0$. Contradiction.

**Lemme 2.** *$d_4 = 0$.* Supposons $e = d_4 \ne 0$. Comme $d_3 = 0$, l'entier $3$ est un saut. Par (S), pour tout saut $k \ne 3$, on a $d_{k+3} = d_k$. Par le lemme 0, il existe un saut $k \ge 4$. On prend le plus petit :

$$d_4 = \cdots = d_k = e \qquad\text{et}\qquad g = d_{k+1} \ne e.$$

*Cas $k \ge 5$.*

1. $\{2, 3\}$ est mauvaise, car $d_5 = e \ne 0$. $\{2, k - 1\}$ aussi, car $d_{k+1} = g \ne e$. Donc $\{3, k - 1\}$ est bonne : $d_{k+2} = e$.
2. Donc $k + 1$ est un saut, car $d_{k+2} = e \ne g$. Avec le saut $3$ : $d_{k+4} = d_{k+1} = g$. Avec le saut $k$ : $d_{2k+1} = e + g$.
3. $\{2, k + 2\}$ est mauvaise, car $d_{k+4} = g \ne e$. Avec $\{2, k - 1\}$, on en déduit que $\{k - 1, k + 2\}$ est bonne : $d_{2k+1} = 2e$.
4. Donc $e + g = 2e$, soit $g = e$. Contradiction.

*Cas $k = 4$.* On a $d_5 = g \ne e$, et les sauts $3$ et $4$ donnent $d_7 = e$.

- Si $d_6 = g$ : $\{2, 4\}$ est mauvaise ($d_6 = g \ne e$) et $\{2, 5\}$ aussi ($d_7 = e \ne g$), donc $d_9 = d_4 + d_5 = e + g$. Mais $6$ est un saut, donc avec $3$ : $d_9 = d_6 = g$. Ainsi $e = 0$, contradiction.
- Si $d_6 \ne g$ : $5$ est un saut. Avec $3$ : $d_8 = g$. Avec $4$ : $d_9 = e + g$. Comme $d_8 = g \ne e = d_7$, $7$ est un saut. Avec $3$ : $d_{10} = e$. Avec $4$ : $d_{11} = 2e$. Les paires $\{2, 5\}$ ($d_7 = e \ne g$) et $\{2, 6\}$ ($d_8 = g \ne d_6$) sont mauvaises, donc $d_{11} = d_5 + d_6$, d'où $d_6 = 2e - g$. Comme $g \ne e$, on a $d_6 \ne e = d_7$ : $6$ est un saut. Avec $4$ : $d_{10} = e + d_6$, donc $d_6 = 0$ et $g = 2e$. Avec $3$ : $d_9 = d_6 = 0$, donc $e + g = 3e = 0$. Contradiction.

**Conclusion, par récurrence.** Pour $M \ge 4$, on note $S(M)$ : « *toute* suite admissible vérifie $d_1 = \cdots = d_M = 0$ ». Les lemmes donnent $S(4)$. Soit $M \ge 5$ tel que $S(M - 1)$ soit vraie, et soit $d$ une suite admissible.

*La demi-suite.* La suite $b_n = \frac{d_{2n}}{2}$ vérifie aussi (T) : il suffit d'appliquer (T) à $d$ avec les indices $2m, 2n, 2k$. De plus $b_1 = \frac{d_2}{2} = 0$ et $b_2 = \frac{d_4}{2} = 0$, donc $b$ est admissible. Par $S(M - 1)$, $b_1 = \cdots = b_{M-1} = 0$. Ainsi $d$ est nulle en tout indice **pair** inférieur ou égal à $2M - 2$.

*Si $M$ est pair*, alors $d_M = 0$, car $M \le 2M - 2$.

*Si $M$ est impair*, supposons $e = d_M \ne 0$.

1. Soit $j = 2$ ou $j = 4$. $\{j, M - j\}$ est mauvaise, car $0 + 0 \ne e$. $\{M - j, M\}$ est mauvaise, car $2M - j$ est pair et inférieur ou égal à $2M - 2$, donc $d_{2M-j} = 0 \ne e$. Donc $\{j, M\}$ est bonne. On obtient $d_{M+2} = e$ et $d_{M+4} = e$.
2. $\{1, M\}$ est mauvaise, car $d_{M+1} = 0 \ne e$. $\{1, M + 2\}$ aussi, car $d_{M+3} = 0 \ne e$ (on a $M + 3 \le 2M - 2$). Donc $\{M, M + 2\}$ est bonne : $d_{2M+2} = 2e$.
3. Les trois paires formées avec $1$, $M - 1$ et $M + 3$ sont alors mauvaises. En effet $d_1 = d_{M-1} = d_{M+3} = 0$, tandis que $d_M = e$, $d_{M+4} = e$ et $d_{2M+2} = 2e$ ne sont pas nuls. C'est interdit par (T).

Donc $d_M = 0$, et $S(M)$ est vraie. Toute suite admissible est nulle, c'est-à-dire $a_n = n$ pour tout $n$.

---

**Exercice 9.** *Soient $x, y, z > 0$ tels que $x + y + z = 3$. Montrer que*

$$\frac{x^3}{y^3 + 8} + \frac{y^3}{z^3 + 8} + \frac{z^3}{x^3 + 8} \ge \frac19 + \frac{2}{27}(xy + yz + zx).$$

On note $L$ le côté gauche et $q = xy + yz + zx$. Il y a égalité pour $x = y = z = 1$.

**Solution 1 (une constante entre les deux côtés).** On montre que $L \ge \frac13$ et que le côté droit est au plus $\frac13$.

*Côté droit.* On a $3q \le (x + y + z)^2 = 9$, donc $q \le 3$ et $\frac19 + \frac{2q}{27} \le \frac19 + \frac29 = \frac13$.

*Côté gauche.* On pose $a = x^3$, $b = y^3$, $c = z^3$ et $C = a + b + c$. On fait apparaître des carrés en haut, puis on applique l'inégalité des mauvais élèves :

$$L = \frac{a^2}{ab + 8a} + \frac{b^2}{bc + 8b} + \frac{c^2}{ca + 8c} \ge \frac{C^2}{(ab + bc + ca) + 8C}.$$

Comme $ab + bc + ca \le \frac{C^2}{3}$, on obtient

$$L \ge \frac{C^2}{\frac{C^2}{3} + 8C} = \frac{3C}{C + 24}.$$

L'inégalité $\frac{3C}{C + 24} \ge \frac13$ équivaut à $9C \ge C + 24$, soit $C \ge 3$. Or, par IAG, $x^3 + 1 + 1 \ge 3x$. En additionnant les trois inégalités de ce type, $C + 6 \ge 9$, donc $C \ge 3$.

**Solution 2 (IAG sur chaque fraction).** On factorise $y^3 + 8 = (y + 2)(y^2 - 2y + 4)$. Pour $y = 1$, les deux facteurs valent $3$. L'IAG à trois termes, tous égaux à $\frac19$ quand $x = y = 1$, donne

$$\frac{x^3}{(y + 2)(y^2 - 2y + 4)} + \frac{y + 2}{27} + \frac{y^2 - 2y + 4}{27} \ge 3\sqrt[3]{\frac{x^3}{27^2}} = \frac x3.$$

Donc $\frac{x^3}{y^3 + 8} \ge \frac x3 - \frac{y^2 - y + 6}{27}$. On additionne les trois inégalités de ce type, avec $x + y + z = 3$ et $x^2 + y^2 + z^2 = 9 - 2q$ :

$$L \ge 1 - \frac{(9 - 2q) - 3 + 18}{27} = 1 - \frac{24 - 2q}{27} = \frac19 + \frac{2q}{27}.$$
