**1.1** *Idée : tout passer du même côté.* $a^2 + b^2 - 2ab = (a - b)^2 \ge 0$. Égalité si et seulement si $a = b$.

**1.2** C'est 1.1 avec $b = 1$, puis $b = 3$, puis avec $2u$ et $1$ :
$x^2 + 1 - 2x = (x - 1)^2$, $t^2 + 9 - 6t = (t - 3)^2$, $4u^2 + 1 - 4u = (2u - 1)^2$.
Égalités : $x = 1$, $t = 3$, $u = 1/2$.

**1.3** *Idée : compléter le carré.* $x^2 - 6x + 10 = (x - 3)^2 + 1 \ge 1$, minimum $1$ en $x = 3$.
$y^2 + 4y + 7 = (y + 2)^2 + 3 \ge 3$, minimum $3$ en $y = -2$.

**1.4**

1. Vrai : $a^2 + b^2 - ab = \frac{1}{2}\left((a - b)^2 + a^2 + b^2\right) \ge 0$.
2. Vrai : $a^2 + b^2 + 2ab = (a + b)^2 \ge 0$.
3. Faux : $a = b = 1$ donne $2 \ge 3$.
4. Vrai : c'est le 1.

**1.5** $2(p^2 + q^2) - (p + q)^2 = p^2 + q^2 - 2pq = (p - q)^2 \ge 0$. Si $p + q = 1$, alors $2(p^2 + q^2) \ge 1$. Égalité pour $p = q = 1/2$, donc $1/2$ est le minimum.

**1.6** $k = 2$ : on a $a^2 + b^2 \ge 2ab$, et pour $k > 2$ le choix $a = b = 1$ donne $2 \ge k$, faux.
$m = 2$ : on a $(a + b)^2 \le 2(a^2 + b^2)$ (1.5), et $a = b = 1$ donne $4 \le 2m$, donc $m \ge 2$.

**2.1** On multiplie par $x > 0$ : $x^2 + 1 \ge 2x$, c'est-à-dire $(x - 1)^2 \ge 0$. Égalité pour $x = 1$.
Pour $x < 0$, on applique le résultat à $-x > 0$ : $x + \frac{1}{x} \le -2$.

**2.2** C'est 2.1 avec $x = a/b > 0$.

**2.3** $x + \frac{9}{x} - 6 = \frac{(x - 3)^2}{x} \ge 0$ : minimum $6$ en $x = 3$.
$2x + \frac{8}{x} = 2\left(x + \frac{4}{x}\right) \ge 2 \times 4 = 8$, en $x = 2$.
$x + \frac{1}{4x} \ge 2\sqrt{\frac{1}{4}} = 1$, en $x = \frac{1}{2}$.

**2.4** *Idée : faire apparaître $y + 1/y$.*

1. Avec $y = x - 1 > 0$ : $x + \frac{1}{x - 1} = 1 + y + \frac{1}{y} \ge 3$. Égalité pour $x = 2$.
2. $x^2 + 2x + 2 = (x + 1)^2 + 1$, donc la fraction vaut $(x + 1) + \frac{1}{x + 1} \ge 2$. Égalité pour $x = 0$.

**2.5** Avec $y = \sqrt{x^2 + 1} > 0$ : $x^2 + 2 = y^2 + 1$, donc la fraction vaut $y + \frac{1}{y} \ge 2$. Égalité pour $y = 1$, soit $x = 0$.

**2.6** Pour $x = 0$, la fraction vaut $0$. Sinon on divise en haut et en bas par $x^2$ :

$$\frac{x^2}{x^4 + 1} = \frac{1}{x^2 + \frac{1}{x^2}} \le \frac{1}{2}.$$

Maximum $1/2$, atteint en $x = 1$ et $x = -1$.

**2.7** *Idée : élever au carré, ou multiplier deux expressions connues.*

- $\left(x + \frac{1}{x}\right)^2 = x^2 + 2 + \frac{1}{x^2}$, donc $x^2 + \frac{1}{x^2} = 9 - 2 = 7$.
- $\left(x + \frac{1}{x}\right)^3 = x^3 + \frac{1}{x^3} + 3\left(x + \frac{1}{x}\right)$, donc $x^3 + \frac{1}{x^3} = 27 - 9 = 18$.
- $x^4 + \frac{1}{x^4} = \left(x^2 + \frac{1}{x^2}\right)^2 - 2 = 49 - 2 = 47$.
- $\left(\sqrt{x} + \frac{1}{\sqrt{x}}\right)^2 = x + 2 + \frac{1}{x} = 5$, et cette somme est positive, donc elle vaut $\sqrt{5}$.
- $\left(x - \frac{1}{x}\right)^2 = x^2 - 2 + \frac{1}{x^2} = 5$, donc $x - \frac{1}{x} = \sqrt{5}$ ou $-\sqrt{5}$. Les deux arrivent : $x = \frac{3 + \sqrt{5}}{2}$ et son inverse $\frac{3 - \sqrt{5}}{2}$ vérifient tous deux $x + 1/x = 3$.

**2.8** $\left(t + \frac{1}{t}\right)^2 = 14 + 2 = 16$ et $t + \frac{1}{t} > 0$, donc $t + \frac{1}{t} = 4$. Puis $t^3 + \frac{1}{t^3} = 4^3 - 3 \times 4 = 52$.

**2.9** Non, car $x + \frac{1}{x} \ge 2 > \frac{19}{10}$. Non plus : $y^2 + \frac{1}{y^2} \ge 2$ (2.1 appliqué à $y^2 > 0$).

**2.10** Chaque facteur est positif et $\ge 2$, donc le produit est $\ge 4$. Ensuite $(1 + a)\left(1 + \frac{1}{a}\right) = 2 + a + \frac{1}{a} \ge 4$. Égalité pour $a = b = 1$.

**2.11** *Idée : poser $s = x + 1/x$, qui vérifie $s \ge 2$ (2.1) et $x^2 + 1/x^2 = s^2 - 2$ (2.7).*
Il faut montrer $s^2 - 2 \ge s$, soit $s^2 - s - 2 = (s - 2)(s + 1) \ge 0$. Vrai car $s - 2 \ge 0$ et $s + 1 > 0$. Égalité pour $s = 2$, soit $x = 1$.

**3.1** Avec $s = 5$ et $p = 3$ :
$a^2 + b^2 = s^2 - 2p = 19$ ; $\frac{1}{a} + \frac{1}{b} = \frac{s}{p} = \frac{5}{3}$ ; $a^2 b + ab^2 = ps = 15$ ;
$(a - b)^2 = s^2 - 4p = 13$ ; $a^3 + b^3 = s^3 - 3ps = 125 - 45 = 80$ ; $\frac{a}{b} + \frac{b}{a} = \frac{a^2 + b^2}{ab} = \frac{19}{3}$.

**3.2** $x^2 + y^2 = 49 - 20 = 29$. $x^4 + y^4 = (x^2 + y^2)^2 - 2x^2 y^2 = 841 - 200 = 641$. (Contrôle : $x, y$ sont $2$ et $5$, et $16 + 625 = 641$.)

**3.3** $u^2 + v^2 = (u - v)^2 + 2uv = 9 + 8 = 17$. $(u + v)^2 = u^2 + v^2 + 2uv = 25$.
$u^3 - v^3 = (u - v)(u^2 + uv + v^2) = 3 \times 21 = 63$. (Contrôle : $u = 4$, $v = 1$.)

**3.4** *Idée : $(a - b)^2 = s^2 - 4p$ doit être positif.* Avec $s = 2$, $p = 2$ : $4 - 8 < 0$, impossible.
Avec $s = 6$ : il faut $36 - 4p \ge 0$, soit $p \le 9$. Réciproquement, pour $p \le 9$, les racines de $X^2 - 6X + p$ conviennent.

**3.5** $ab \le \frac{(a+b)^2}{4} = 25$, atteint pour $a = b = 5$.
$a + b \ge 2\sqrt{ab} = 8$, atteint pour $a = b = 4$. Pas de plus grande somme : $a = n$, $b = 16/n$ donne une somme aussi grande qu'on veut.

**3.6** Côtés de somme $10$ : aire $\le 25$ cm² (le carré de côté $5$). Aire $36$ : demi-périmètre $\ge 2\sqrt{36} = 12$, périmètre $\ge 24$ cm (le carré de côté $6$).

**3.7** $a^2 + ab + b^2 = (a + b)^2 - ab = 1 - ab$, et $ab \le \frac{1}{4}$. Minimum $\frac{3}{4}$ en $a = b = \frac{1}{2}$.

**3.8**

1. $\frac{1}{a} + \frac{1}{b} = \frac{a + b}{ab} = \frac{1}{ab}$, et $ab \le \frac{1}{4}$, donc c'est $\ge 4$.
2. En développant, $1 + \frac{1}{a} + \frac{1}{b} + \frac{1}{ab} = 1 + \frac{2}{ab} \ge 1 + 8 = 9$.

Égalité pour $a = b = 1/2$.

**4.1** $a + b - 2\sqrt{ab} = (\sqrt{a} - \sqrt{b})^2 \ge 0$.

**4.2** En développant : $2 + \frac{x}{y} + \frac{y}{x} \ge 4$ par 2.2. Ou bien $x + y \ge 2\sqrt{xy}$ et $\frac{1}{x} + \frac{1}{y} \ge \frac{2}{\sqrt{xy}}$, et on multiplie.

**4.3** $a + b \ge 2\sqrt{ab}$, $b + c \ge 2\sqrt{bc}$, $c + a \ge 2\sqrt{ca}$. Tout est positif, on multiplie : $\ge 8\sqrt{a^2 b^2 c^2} = 8abc$. Égalité pour $a = b = c$.

**4.4** *Idée : découper le côté gauche en morceaux qui donnent chacun du $ab$.*
$a^2 b^2 + 1 \ge 2ab$ et $a^2 + b^2 \ge 2ab$, on additionne. Égalité pour $a = b$ et $ab = 1$ : $a = b = 1$ ou $a = b = -1$.
$x^4 + y^4 \ge 2x^2 y^2$, puis $2x^2 y^2 + 8 = 2(x^2 y^2 + 4) \ge 2 \times 4\lvert xy \rvert \ge 8xy$. Égalité pour $x = y$ et $x^2 y^2 = 4$ : $x = y = \sqrt{2}$ ou $x = y = -\sqrt{2}$.

**4.5** *Idée : rendre la somme des deux facteurs constante.* $x(3 - 2x) = \frac{1}{2} \cdot 2x \cdot (3 - 2x)$ et $2x + (3 - 2x) = 3$, donc $2x(3 - 2x) \le \frac{9}{4}$. Maximum $\frac{9}{8}$, quand $2x = 3 - 2x$, soit $x = \frac{3}{4}$.

**4.6** $x + 4y \ge 2\sqrt{4xy} = 8$. Égalité pour $x = 4y$ et $xy = 4$ : $y = 1$, $x = 4$.

**4.7**

- À gauche : $\frac{2ab}{a+b} \le \sqrt{ab}$ revient à $2\sqrt{ab} \le a + b$ (on divise par $\sqrt{ab}$), c'est 4.1.
- Au milieu : 4.1.
- À droite : les deux côtés sont positifs, on élève au carré : $\frac{(a+b)^2}{4} \le \frac{a^2+b^2}{2}$, c'est 1.5.

Égalité partout si et seulement si $a = b$.

**5.1** $2(a^2 + b^2 + c^2) - 2(ab + bc + ca) = (a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$. Égalité pour $a = b = c$.

**5.2** C'est 5.1 avec $(a, b, c) = (x, y, 1)$. Égalité pour $x = y = 1$ seulement.

**5.3** $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$. Avec 5.1, on remplace $a^2 + b^2 + c^2$ par plus petit pour la première, et $ab + bc + ca$ par plus grand pour la seconde.

**5.4** $a^2 + b^2 + c^2 = 36 - 22 = 14$. (Contrôle : $1, 2, 3$.) Si $a + b + c = 0$, alors $ab + bc + ca = -\frac{1}{2}(a^2 + b^2 + c^2) \le 0$.

**5.5** Par 5.3, $ab + bc + ca \le \frac{9}{3} = 3$ et $a^2 + b^2 + c^2 \ge \frac{9}{3} = 3$. Les deux atteints en $a = b = c = 1$.

**5.6** Ici $3(a^2 + b^2 + c^2) = 36 = (a + b + c)^2$ : c'est le cas d'égalité de 5.3, donc $a = b = c = 2$.

**5.7** *Idée : appliquer le tourniquet deux fois, à des nombres différents.*
À gauche, 5.1 avec $a^2, b^2, c^2$. À droite, 5.1 avec $ab, bc, ca$ :
$(ab)^2 + (bc)^2 + (ca)^2 \ge ab \cdot bc + bc \cdot ca + ca \cdot ab = abc(a + b + c)$.

**5.8** 5.1 avec $\frac{1}{a}, \frac{1}{b}, \frac{1}{c}$ donne $\ge \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}$. Comme $abc = 1$, $\frac{1}{ab} = c$, etc. Égalité pour $a = b = c = 1$.

**6.1** On développe le côté droit, les termes croisés s'annulent. Pour $a, b, c \ge 0$, le premier facteur est positif et le second aussi (5.1). Enfin on pose $a = \sqrt[3]{x}$, $b = \sqrt[3]{y}$, $c = \sqrt[3]{z}$.

**6.2** Le produit des trois fractions vaut $1$, donc la somme est $\ge 3\sqrt[3]{1} = 3$. Pareil pour la deuxième.

**6.3** $a + b + c \ge 3\sqrt[3]{abc}$ et $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \ge \frac{3}{\sqrt[3]{abc}}$ ; on multiplie.
De même $a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2 b^2 c^2}$, et le produit donne $9\sqrt[3]{a^3 b^3 c^3} = 9abc$.

**6.4** $x + y + z \ge 3\sqrt[3]{8} = 6$. Les trois nombres $xy, yz, zx$ ont pour produit $(xyz)^2 = 64$, donc $xy + yz + zx \ge 3\sqrt[3]{64} = 12$. Égalités pour $x = y = z = 2$.
La somme n'a pas de maximum : $(n, 1, 8/n)$.

**6.5** $abc \le \left(\frac{12}{3}\right)^3 = 64$ (le cube d'arête $4$). Surface $2(ab + bc + ca) \ge 6\sqrt[3]{a^2 b^2 c^2} = 6$ : impossible, le cube d'arête $1$ m est le meilleur.

**6.6** *Idée : on choisit le découpage pour que le produit soit une constante.* L'élève compare avec $2\sqrt{2x}$, qui dépend de $x$ : ce n'est pas une borne. Avec le découpage :

$$x^2 + \frac{1}{x} + \frac{1}{x} \ge 3\sqrt[3]{x^2 \cdot \frac{1}{x} \cdot \frac{1}{x}} = 3,$$

égalité quand les trois termes sont égaux : $x^2 = \frac{1}{x}$, soit $x = 1$. Minimum $3$.
$x^2 + \frac{8}{x} + \frac{8}{x} \ge 3\sqrt[3]{64} = 12$, en $x = 2$.
$\frac{x}{2} + \frac{x}{2} + \frac{4}{x^2} \ge 3\sqrt[3]{1} = 3$, en $x = 2$.

**6.7** $x^2(3 - x) = \frac{1}{2} \cdot x \cdot x \cdot (6 - 2x)$ et $x + x + (6 - 2x) = 6$, donc $x \cdot x \cdot (6 - 2x) \le 2^3 = 8$. Maximum $4$, quand $x = 6 - 2x$, soit $x = 2$.

**6.8** On développe : $1 + (x + y + z) + (xy + yz + zx) + xyz \ge 1 + 6 + 12 + 8 = 27$ par 6.4. Égalité en $x = y = z = 2$.

**6.9** $\frac{1}{a} - 1 = \frac{1 - a}{a} = \frac{b + c}{a}$. Le produit vaut $\frac{(a + b)(b + c)(c + a)}{abc} \ge 8$ par 4.3.

**7.1** IAG à quatre nombres : le produit vaut $t^{12}$, donc la somme est $\ge 4\lvert t \rvert^3 \ge 4t^3$.
En groupant : $t^6 + 1 \ge 2t^3$ et $t^4 + t^2 - 2t^3 = t^2(t - 1)^2 \ge 0$.

**7.2** IAG à quatre nombres : $\ge 4\sqrt[4]{x^4 y^4 z^4} = 4\lvert xyz \rvert \ge 4xyz$.

**7.3** $1 + a_i \ge 2\sqrt{a_i}$ ; en multipliant, $\ge 2^n \sqrt{a_1 \cdots a_n} = 2^n$.
$2 + a_i = 1 + 1 + a_i \ge 3\sqrt[3]{a_i}$, d'où $\ge 3^n$. Égalité quand tous les $a_i$ valent $1$.

**7.4** $n = a_1 + \cdots + a_n \ge n\sqrt[n]{a_1 \cdots a_n}$, donc le produit est $\le 1$. Puis la somme des inverses est $\ge n$ divisé par la racine $n$-ième du produit, donc $\ge n$.

**7.5** À gauche, 4.3. À droite, IAG avec $a + b$, $b + c$, $c + a$, dont la somme vaut $2s$ :

$$(a + b)(b + c)(c + a) \le \left(\frac{2s}{3}\right)^3.$$

**7.6** *Idée : IAG sur chaque facteur, puis majorer le produit des $a_i$ avec 7.4.*

1. $1 + \frac{1}{a} \ge \frac{2}{\sqrt{a}}$, donc le produit est $\ge \frac{8}{\sqrt{abc}}$. Par IAG, $abc \le \left(\frac{3}{3}\right)^3 = 1$, donc $\ge 8$. Égalité en $a = b = c = 1$.
2. Même chose : le produit est $\ge \frac{2^n}{\sqrt{a_1 \cdots a_n}} \ge 2^n$, car $a_1 \cdots a_n \le 1$ (7.4).
3. $2 + \frac{1}{a_i} = 1 + 1 + \frac{1}{a_i} \ge \frac{3}{\sqrt[3]{a_i}}$, puis on conclut de la même façon.
4. En 3.8, la somme vaut $1$ et non $n = 2$ : les nombres sont plus petits, leurs inverses plus grands. Avec $a + b = 1$, le produit $ab \le \frac{1}{4}$ et la même méthode donne $\ge \frac{4}{\sqrt{ab}} \ge 8$ ; le calcul exact de 3.8 donne même $9$, qui est atteint.

**8.1** On développe les deux côtés : il reste $a^2 y^2 + b^2 x^2 - 2abxy = (ay - bx)^2$. Égalité quand $ay = bx$, c'est-à-dire quand $(a, b)$ et $(x, y)$ sont proportionnels.

**8.2** $(3x + 4y)^2 \le (9 + 16)(x^2 + y^2) = 25$, donc $3x + 4y \le 5$. Égalité pour $(x, y)$ proportionnel à $(3, 4)$ sur le cercle : $\left(\frac{3}{5}, \frac{4}{5}\right)$.

**8.3** $100 = (3x + 4y)^2 \le 25(x^2 + y^2)$, donc $x^2 + y^2 \ge 4$, atteint en $\left(\frac{6}{5}, \frac{8}{5}\right)$. La distance de l'origine à la droite $3x + 4y = 10$ vaut $2$.

**8.4** $(x + 2y + 2z)^2 \le (1 + 4 + 4)(x^2 + y^2 + z^2) = 9$. Maximum $3$, en $\left(\frac{1}{3}, \frac{2}{3}, \frac{2}{3}\right)$.

**8.5** CS avec $(1, 1, 1)$ : $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$, on divise par $9$ et on prend la racine. C'est exactement la seconde inégalité de 5.3 : deux chemins vers le même résultat. Avec $a + b + c = 6$ : $a^2 + b^2 + c^2 \ge 36/3 = 12$.

**8.6** CS avec $(1, 1, 1)$ et $(\sqrt{a}, \sqrt{b}, \sqrt{c})$ : $(\sqrt{a} + \sqrt{b} + \sqrt{c})^2 \le 3(a + b + c) = 3$. Maximum $\sqrt{3}$, en $a = b = c = \frac{1}{3}$.

**8.7** *Idée : la somme sous les racines est constante.* CS avec $(3, 4)$ et $(\sqrt{x - 1}, \sqrt{5 - x})$ :

$$\left(3\sqrt{x - 1} + 4\sqrt{5 - x}\right)^2 \le 25\left((x - 1) + (5 - x)\right) = 100.$$

Maximum $10$, quand $\frac{\sqrt{x - 1}}{3} = \frac{\sqrt{5 - x}}{4}$, soit $16(x - 1) = 9(5 - x)$, $x = \frac{61}{25}$.

**8.8** CS avec $(\sqrt{x}, \sqrt{2y}, \sqrt{3z})$ et $\left(\frac{1}{\sqrt{x}}, \frac{\sqrt{2}}{\sqrt{y}}, \frac{\sqrt{3}}{\sqrt{z}}\right)$ : les produits terme à terme valent $1$, $2$, $3$, donc le produit des sommes est $\ge (1 + 2 + 3)^2 = 36$.

**9.1** On multiplie par $xy(x + y) > 0$ et on développe ; il reste $a^2 y^2 + b^2 x^2 \ge 2abxy$, soit $(ay - bx)^2 \ge 0$.
Pour trois fractions : $\frac{a^2}{x} + \frac{b^2}{y} + \frac{c^2}{z} \ge \frac{(a + b)^2}{x + y} + \frac{c^2}{z} \ge \frac{(a + b + c)^2}{x + y + z}$.

**9.2** Mauvais élèves avec les numérateurs $1^2, 1^2, 1^2$. C'est 6.3 écrit autrement.

**9.3** On écrit $\frac{1^2}{a} + \frac{2^2}{b} + \frac{3^2}{c} \ge \frac{(1 + 2 + 3)^2}{a + b + c} = 36$. Égalité quand $\frac{1}{a} = \frac{2}{b} = \frac{3}{c}$, soit $a = \frac{1}{6}$, $b = \frac{1}{3}$, $c = \frac{1}{2}$ : on trouve bien $6 + 12 + 18 = 36$.

**9.4** $\ge \frac{(x + y)^2}{x + y + 2} = \frac{4}{4} = 1$. Égalité en $x = y = 1$.

**9.5** $\ge \frac{(a + b + c)^2}{2(a + b + c)} = \frac{a + b + c}{2}$.

**9.6** *Idée : faire apparaître des carrés en haut, puis finir avec le tourniquet.*

$$\sum \frac{a^2}{a(b + c)} \ge \frac{(a + b + c)^2}{2(ab + bc + ca)} \ge \frac{3}{2},$$

la dernière étape étant $(a + b + c)^2 \ge 3(ab + bc + ca)$, c'est 5.3.

**10.1** Soit $s = a + b + c$. Par 5.3, $a^2 + b^2 + c^2 \ge \frac{s^2}{3} = s \cdot \frac{s}{3}$. Par IAG, $s \ge 3\sqrt[3]{abc} = 3$, donc $\frac{s}{3} \ge 1$ et le tout est $\ge s$.

**10.2** Avec $u = a + \frac{1}{a}$ et $v = b + \frac{1}{b}$ : $u^2 + v^2 \ge \frac{(u + v)^2}{2}$ (1.5). Or $u + v = 1 + \frac{1}{a} + \frac{1}{b} \ge 1 + 4 = 5$ (3.8). Donc $\ge \frac{25}{2}$, égalité en $a = b = \frac{1}{2}$.

**10.3** Avec $p = xy$ : $p \le 1$ (car $x + y = 2$) et $x^2 + y^2 = 4 - 2p$. Il faut $p^2(4 - 2p) \le 2$, soit

$$p^3 - 2p^2 + 1 = (p - 1)(p^2 - p - 1) \ge 0.$$

Pour $0 < p \le 1$ : $p - 1 \le 0$ et $p^2 - p - 1 = p(p - 1) - 1 < 0$, donc le produit est positif. Égalité en $x = y = 1$.

**10.4** L'expression vaut $(a + b + c)^2 - (ab + bc + ca) = 9 - (ab + bc + ca) \ge 9 - 3 = 6$ par 5.5. Minimum $6$ en $a = b = c = 1$.

**10.5** Soit $q = ab + bc + ca$. À gauche, $\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = \frac{q}{abc}$, et il faut $q^2 \ge 9abc$. Par 5.7 (le tourniquet sur $ab, bc, ca$), $q^2 \ge 3abc(a + b + c) = 9abc$.
À droite, $\frac{9}{q} \ge 3$ revient à $q \le 3$, c'est 5.5.
