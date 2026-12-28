*Les exercices sont groupés par exercice de la feuille principale : $1.x$ prépare l'exercice 1, et ainsi de suite (pas d'exercice 8). Pour chacun : la solution, les techniques enchaînées, puis le lien avec la feuille principale.*

**1.1** Produit en croix : $(a + b)^2 \le 2(a^2 + b^2)$, c'est-à-dire $(a - b)^2 \ge 0$.
Pour la comparaison, avec $Q = a^2 + b^2$ et $s = a + b$ : les deux nombres sont positifs, et $\frac{Q^2}{s^2} \ge \frac Q2$ revient à $2Q \ge s^2$, qui est la même inégalité. Donc $\frac{a^2+b^2}{a+b} \ge \sqrt{\frac{a^2+b^2}{2}}$.

*Techniques :* produit en croix, élever au carré deux nombres positifs. *Lien :* exercice 1, solution « on intercale ».

**1.2** Produit en croix : $2(a^4 + b^4) \ge (a + b)(a^3 + b^3)$, soit $a^4 + b^4 \ge a^3 b + a b^3$, soit $(a - b)(a^3 - b^3) \ge 0$. Les deux facteurs ont le même signe.

*Techniques :* produit en croix, regroupement, « même signe ». *Lien :* exercice 1, même démonstration un cran plus haut.

**1.3**

1. $u_0 = \frac{a + b}{2}$.
2. Produit en croix : $(a^{n+2} + b^{n+2})(a^n + b^n) \ge (a^{n+1} + b^{n+1})^2$. Après simplification, il reste $a^{n+2} b^n + a^n b^{n+2} \ge 2a^{n+1}b^{n+1}$, soit $a^n b^n (a - b)^2 \ge 0$.
3. La suite est croissante, donc $u_n \ge u_0$.

*Techniques :* produit en croix, carré, récurrence. *Lien :* l'exercice 1 est le cas $n = 2$ ; on voit qu'il fait partie d'une famille.

**1.4** On multiplie par $3(a^2 + b^2 + c^2)$ :

$$3(a^3 + b^3 + c^3) - (a + b + c)(a^2 + b^2 + c^2) = (a - b)(a^2 - b^2) + (b - c)(b^2 - c^2) + (c - a)(c^2 - a^2).$$

(Développer les deux côtés.) Chaque terme est positif, par le « même signe ».

*Techniques :* produit en croix, regroupement par paires, même signe. *Lien :* exercice 1 avec trois variables.

**2.1** La somme des quatre nombres vaut $0$, et celle de quatre entiers consécutifs $n, \ldots, n + 3$ vaut $4n + 6$. Il faudrait $n = -\frac32$ : impossible.

*Lien :* exercice 2, « additionner tout ».

**2.2** Non. La somme vaut $a + b + c$, donc le nombre du milieu est $n = \frac{a + b + c}{3}$, et l'écart de $a + b - c$ au milieu vaut $\frac{2(a + b - 2c)}{3}$. Les trois écarts sont $-1$, $0$, $1$ dans un certain ordre. Si l'écart nul est celui de $a + b - c$, alors $a + b = 2c$, et l'écart de $b + c - a$ vaut alors $\frac{2(3c - 3a)}{3} = 2(c - a)$ : c'est un nombre pair, il ne peut pas valoir $\pm1$. Les autres cas sont pareils.

*Techniques :* additionner, écarts au milieu, parité. *Lien :* exercice 2, avec une étape de plus.

**2.3** Non, même sans supposer $a, b, c$ distincts. La somme vaut $4(a + b + c)$, et les écarts au milieu ne s'écrivent plus simplement : la méthode de 2.2 ne marche plus.
Avec $u = a + 3b$, $v = b + 3c$, $w = c + 3a$, on a $u - 3v + 9w = 28a$. Si $u, v, w$ valent $n + \varepsilon_u$, $n + \varepsilon_v$, $n + \varepsilon_w$ avec $\{\varepsilon_u, \varepsilon_v, \varepsilon_w\} = \{-1, 0, 1\}$, alors $28a = 7n + (\varepsilon_u - 3\varepsilon_v + 9\varepsilon_w)$, donc $\varepsilon_u - 3\varepsilon_v + 9\varepsilon_w$ est un multiple de $7$. Les six ordres donnent $8, -4, 12, -12, 4, -8$ : aucun ne convient.

*Techniques :* éliminer des variables par combinaison, divisibilité. *Lien :* exercice 2 ; l'exercice principal marche si bien parce que $1 + 2 = 3$ est exactement le nombre de termes.

**3.1** Égalité en $x = y = 2$, où les termes valent $2$, $2$ et $4$. On coupe : $x + y + \frac{8}{xy} \ge 3\sqrt[3]{8} = 6$, et $xy \le \frac{x^2 + y^2}{2} = 4$ donne $\frac{8}{xy} \ge 2$.

*Lien :* exercice 3 en deux variables.

**3.2** *Première façon :* $x + y + z + \frac{1}{xyz} \ge 4$, et $xyz \le 1$ (IAG sur $x^2, y^2, z^2$) donne $\frac{3}{xyz} \ge 3$.
*Seconde façon :* $x + y + z \ge 3t$ et $0 < t \le 1$. Il suffit que $3t + \frac{4}{t^3} \ge 7$, soit $3t^4 - 7t^3 + 4 \ge 0$. Or $3t^4 - 7t^3 + 4 = (t - 1)(3t^3 - 4t^2 - 4t - 4)$. Pour $t \le 1$, le premier facteur est $\le 0$ et le second est $< 0$ (car $3t^3 \le 3 < 4$). Le produit est positif.

*Techniques :* découpage et IAG ; ou deux bornes dans le bon sens puis une variable. *Lien :* exercice 3, solutions 1 et 3.

**3.3** Égalité en $1, 1, 1$. Attention, $xy + yz + zx \le 3$ : il ne faut pas le minorer seul. On applique l'IAG à $xy$, $yz$, $zx$ et $\frac{1}{(xyz)^2}$ : le produit vaut $1$, donc la somme est $\ge 4$. Et $\frac{1}{(xyz)^2} \ge 1$ car $xyz \le 1$. Total $\ge 5$.

*Techniques :* sens des bornes, exposants pour un produit constant, découpage. *Lien :* exercice 3.

**3.4** Égalité en $2, 2, 2$, où $\frac{x}{2} = 1$ et $\frac{64}{(xyz)^2} = 1$. L'IAG sur les sept nombres $\frac x2, \frac x2, \frac y2, \frac y2, \frac z2, \frac z2, \frac{64}{(xyz)^2}$, de produit $1$, donne $x + y + z + \frac{64}{(xyz)^2} \ge 7$. Et $xyz \le 8$ donne $\frac{64}{(xyz)^2} \ge 1$.

*Techniques :* couper les variables pour équilibrer les exposants, découpage de la fraction, sens des bornes. *Lien :* exercice 3, en plus difficile.

**4.1** $\frac1a + \frac1b = \frac{a + b}{ab}$ et $\frac{1}{a+b+c} - \frac1c = \frac{-(a + b)}{c(a + b + c)}$. Donc

$$(a + b)\left(\frac{1}{ab} + \frac{1}{c(a+b+c)}\right) = 0, \quad\text{soit}\quad (a + b)\,\frac{c^2 + ac + bc + ab}{abc(a+b+c)} = 0,$$

et $c^2 + ac + bc + ab = (c + a)(c + b)$. Donc $(a + b)(b + c)(c + a) = 0$.

*Lien :* c'est le cœur de l'exercice 4 (après avoir éliminé $d$).

**4.2** Par 4.1, on peut supposer $a + b = 0$, donc $b = -a$ et, $n$ étant impair, $b^n = -a^n$. Alors les deux côtés valent $\frac{1}{c^n}$.

*Techniques :* utiliser un résultat, parité de l'exposant.

**4.3** Avec $t = a + b = -(c + d)$ : $a^3 + b^3 = t^3 - 3abt$ et $c^3 + d^3 = -t^3 + 3cdt$, donc la somme vaut $3t(cd - ab)$.
Et $abc + abd + acd + bcd = ab(c + d) + cd(a + b) = -abt + cdt = t(cd - ab)$.

*Techniques :* grouper par paires, identités remarquables. *Lien :* exercice 4, solution « par paires ».

**4.4** Par 4.3, $abc + abd + acd + bcd = 0$. On développe : $(a + b)(a + c)(a + d) = a^3 + a^2(b + c + d) + a(bc + bd + cd) + bcd$. Comme $b + c + d = -a$, les deux premiers termes s'annulent et il reste $abc + abd + acd + bcd = 0$. Un des trois facteurs est nul.

*Techniques :* « l'un est nul » devient « le produit est nul », identité. *Lien :* exercice 4, solution 4 (la plus courte).

**5.1** Avec $S = a + b + c \ge 3$ et $Q = ab + bc + ca \ge 3$ : $SQ \ge 3Q$ et $SQ \ge 3S$. On fait la moyenne : $SQ \ge \frac32(S + Q)$.

*Technique :* couper un produit en deux moitiés. *Lien :* exercice 5, dernière étape.

**5.2** Avec $u = \frac1a$, etc., on a $uvw = 1$ et il faut $u^2 + v^2 + w^2 \ge u + v + w$ : c'est l'exercice 3.2 de la première partie.

*Lien :* exercice 5, l'inégalité $Y \ge Q$.

**5.3** Par 1.4, $a^3 + b^3 + c^3 \ge \frac{(a + b + c)(a^2 + b^2 + c^2)}{3}$, et $a + b + c \ge 3$.

*Techniques :* utiliser 1.4, puis la contrainte. *Lien :* exercice 5 et exercice 1.

**5.4** Comme $abc = 1$, $\frac1a + \frac1b + \frac1c = ab + bc + ca = Q$. Avec $X = a^2 + b^2 + c^2 \ge 3$ et $X \ge S$ (exercice 3.2 de la première partie) :
$XQ \ge 3X \ge 3S$ et $XQ \ge 3Q$. On additionne : $2XQ \ge 3(S + Q)$.

*Lien :* c'est l'exercice 5 avec $Q$ au lieu de $\sum \frac{1}{a^2}$ ; avec 5.2 on obtient l'exercice 5 lui-même.

**6.1** Non. En multipliant : $a^3 + ab = 1$ et $b^3 + ab = 1$, donc $a^3 = b^3$, donc $a = b$.

*Technique :* multiplier par la variable pour faire disparaître les fractions. *Lien :* exercice 6, solution 3.

**6.2** Non. $(a^2 + bc) - (b^2 + ca) = (a - b)(a + b - c)$, donc $c = a + b$. De même $a = b + c$ et $b = c + a$. En additionnant, $a + b + c = 0$, puis $c = a + b = -c$, donc $c = 0$, et de même $a = 0$ : $a = c$.

*Techniques :* soustraire, factoriser, diviser par la différence. *Lien :* exercice 6.

**6.3** $a - b = \frac1c - \frac1b = \frac{b - c}{bc}$, de même $b - c = \frac{c - a}{ca}$ et $c - a = \frac{a - b}{ab}$. On multiplie les trois :

$$(a - b)(b - c)(c - a) = \frac{(a - b)(b - c)(c - a)}{(abc)^2}.$$

Le produit des différences n'est pas nul, donc $(abc)^2 = 1$.

*Technique :* multiplier les égalités pour faire apparaître la même quantité des deux côtés. *Lien :* exercice 6.

**6.4** Avec $s = a + b + c$, en multipliant par $a$ : $a^3 - a^2 + sa = 2$, et de même pour $b$ et $c$. On soustrait et on divise par $a - b$ : $a^2 + ab + b^2 - (a + b) + s = 0$. De même avec $b, c$. On soustrait encore et on divise par $a - c$ : $a + b + c = 1$, donc $s = 1$.
Alors $a$, $b$, $c$ sont solutions de $f(t) = t^3 - t^2 + t - 2 = 0$. Or $f'(t) = 3t^2 - 2t + 1 > 0$ (discriminant négatif) : $f$ est strictement croissante et s'annule une seule fois. Donc $a = b = c$.

*Techniques :* multiplier par la variable, soustraire deux fois, fonction monotone. *Lien :* exercice 6 ; ici la factorisation finale est remplacée par la monotonie.

**7.1** On pose $b_i = a_i - 3$ : ils ont pour somme $2$. Si tous les $b_i$ étaient $< \frac13$, prenons 3 nombres de somme entière $T$ : $T < 1$, donc $T \le 0$, et les 6 autres ont une somme $\ge 2$ mais $< 6 \times \frac13 = 2$. Donc $a_9 \ge 3 + \frac13$.
Exemple : trois fois $3$ et six fois $\frac{10}{3}$. Pour $n \le 3$, on prend des $3$ ; pour $3 \le n \le 6$, trois $\frac{10}{3}$ et des $3$ ; pour $n \ge 6$, les six $\frac{10}{3}$ et des $3$.

*Lien :* exercice 7 avec $9$ au lieu de $672$.

**7.2** Ici les $b_i = a_i - 3$ ont pour somme $1$. Avec $n$ nombres, on obtient $\max b_i \ge \min\left(\frac1n, \frac{1}{6 - n}\right)$, maximal pour $n = 3$ : $a_6 \ge 3 + \frac13$.
Exemple : trois fois $3$ et trois fois $\frac{10}{3}$.

*Lien :* le meilleur $n$ dépend du reste : $6 - n = n$ ici, au lieu de $6 - n = 2n$.

**7.3** $a_{3k} \ge 3 + \frac1k$. Avec $n$ nombres on obtient $\min\left(\frac1n, \frac{2}{3k - n}\right)$ ; le meilleur choix équilibre les deux, $3k - n = 2n$, donc $n = k$.
Exemple : $k$ fois $3$ et $2k$ fois $3 + \frac1k$.

*Lien :* exercice 7 pour $k = 224$.

**9.1** $\sum \frac{x^2}{y+1} \ge \frac{(x + y + z)^2}{(x + y + z) + 3} = \frac96 = \frac32$.

*Lien :* exercice 9, version sans cubes.

**9.2** Avec $a = x^2$, $b = y^2$, $c = z^2$ et $C = a + b + c$ : $C \ge \frac{(x+y+z)^2}{3} = 3$. Puis

$$\sum \frac{a}{b + 2} = \sum \frac{a^2}{ab + 2a} \ge \frac{C^2}{(ab + bc + ca) + 2C} \ge \frac{C^2}{\frac{C^2}{3} + 2C} = \frac{3C}{C + 6} \ge 1.$$

*Techniques :* changement de variable, mauvais élèves avec numérateur choisi, tourniquet, contrainte. *Lien :* exercice 9, solution 2.

**9.3** Le côté gauche est $\ge 1$ (9.2) et le côté droit est $\le 1$ car $xy + yz + zx \le 3$.

*Lien :* exercice 9, la constante intercalée.

**9.4** *Mauvais élèves :* avec $a = x^3$, etc., et $C = a + b + c \ge 3$ (car $x^3 + 1 + 1 \ge 3x$) :

$$\sum \frac{a^2}{ab + a} \ge \frac{C^2}{(ab + bc + ca) + C} \ge \frac{C^2}{\frac{C^2}{3} + C} = \frac{3C}{C + 3} \ge \frac32.$$

Et le côté droit vaut au plus $3 - \frac32 = \frac32$.

*IAG :* $y^3 + 1 = (y + 1)(y^2 - y + 1)$ ; en $y = 1$ les facteurs valent $2$ et $1$, et la fraction vaut $\frac12$. On choisit donc les compagnons $\frac{y+1}{4}$ et $\frac{y^2 - y + 1}{2}$, qui valent $\frac12$ :

$$\frac{x^3}{y^3 + 1} + \frac{y + 1}{4} + \frac{y^2 - y + 1}{2} \ge 3\sqrt[3]{\frac{x^3}{8}} = \frac{3x}{2}.$$

On additionne les trois et on utilise $\sum y^2 = 9 - 2q$, avec $q = xy + yz + zx$ :

$$\text{gauche} \ge \frac92 - \frac64 - \frac{(9 - 2q) - 3 + 3}{2} = q - \frac32.$$

*Lien :* c'est l'exercice 9 avec $1$ au lieu de $8$ ; les deux solutions de l'exercice principal marchent pareil.
