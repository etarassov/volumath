# Exercice 9 — solutions, variantes, impasses

**Énoncé.** $x, y, z > 0$, $x + y + z = 3$. Montrer que
$$\frac{x^3}{y^3+8}+\frac{y^3}{z^3+8}+\frac{z^3}{x^3+8} \ge \frac19+\frac{2}{27}(xy+yz+zx).$$

Notations : $p = x+y+z = 3$, $q = xy+yz+zx$, $S = x^2+y^2+z^2 = 9-2q$, $C = x^3+y^3+z^3$, $L$ le membre de gauche, $R$ le membre de droite.

**Remarque clé (pour le parent).** Comme $q \le p^2/3 = 3$, on a $R \le \frac19 + \frac{6}{27} = \frac13$, et $L \ge \frac13$ est **vrai** (vérifié numériquement, prouvé ci-dessous, solution 3). Le membre de droite « compliqué » est donc plus faible que la borne simple $\frac13$ : il est taillé sur mesure pour la solution 1 (AM-GM terme à terme), qui produit exactement $\frac19 + \frac{2q}{27}$. Les solutions 2 et 3 montrent la chaîne $L \ge \frac13 \ge R$.

---

## Solution 1 — IAG à trois termes après factorisation (solution « officielle »)

$y^3 + 8 = (y+2)(y^2-2y+4)$, et les deux facteurs valent $3$ en $y = 1$. Par IAG à trois termes :
$$\frac{x^3}{(y+2)(y^2-2y+4)} + \frac{y+2}{27} + \frac{y^2-2y+4}{27} \ge 3\sqrt[3]{\frac{x^3}{27^2}} = \frac{x}{3}.$$
Donc $\dfrac{x^3}{y^3+8} \ge \dfrac{x}{3} - \dfrac{y^2-y+6}{27}$. On somme cycliquement :
$$L \ge \frac{3}{3} - \frac{S - 3 + 18}{27} = 1 - \frac{(9-2q)+15}{27} = \frac19 + \frac{2q}{27}.$$
Égalité pour $x=y=z=1$.

**Techniques :** factorisation $a^3+b^3$ ; IAG à 3 termes avec « compagnons » choisis pour tuer le dénominateur ; choix des constantes par le cas d'égalité ($x=y=1$ : chaque terme vaut $\frac19$) ; somme cyclique ; $S = p^2 - 2q$.

### Variante 1' — la même borne en deux étapes, chacune avec un sens

1. *Tangente / IAG en $x$ à dénominateur fixé.* Pour $a > 0$ fixé, $x \mapsto x^3/a$ est convexe ; IAG : $\frac{x^3}{a} + \frac{\sqrt a}{27} + \frac{\sqrt a}{27} \ge 3\sqrt[3]{\frac{x^3}{729}} = \frac{x}{3}$, d'où $\dfrac{x^3}{a} \ge \dfrac{x}{3} - \dfrac{2\sqrt a}{27}$.
2. *Majorer le dénominateur.* IAG à deux termes sur les facteurs : $\sqrt{y^3+8} = \sqrt{(y+2)(y^2-2y+4)} \le \dfrac{y^2-y+6}{2}$ (en effet $\left(\frac{y^2-y+6}{2}\right)^2 - (y^3+8) = \frac{(y-1)^2(y-2)^2}{4} \ge 0$).

On retrouve $\dfrac{x^3}{y^3+8} \ge \dfrac{x}{3} - \dfrac{y^2-y+6}{27}$, puis la même fin. Ce n'est pas une preuve vraiment différente, mais c'est une bonne façon d'*expliquer d'où vient* la solution 1 : « on veut un minorant linéaire en $x$, on paie avec $\sqrt{\text{dénominateur}}$, puis on majore ce dénominateur par un polynôme de degré 2 ».

---

## Solution 2 — Cauchy-Schwarz (Titu) avec numérateurs $x^4$, puis $L \ge \frac13$

$$L = \sum \frac{x^4}{xy^3 + 8x} \ge \frac{(x^2+y^2+z^2)^2}{(xy^3+yz^3+zx^3) + 8(x+y+z)} = \frac{S^2}{\sum xy^3 + 24}.$$

*Majorer la somme cyclique.* $xy \le \frac{x^2+y^2}{2}$ donne $xy^3 = xy\cdot y^2 \le \frac{x^2y^2 + y^4}{2}$, donc, avec $T = x^2y^2+y^2z^2+z^2x^2$ et $\sum y^4 = S^2 - 2T$ :
$$\sum xy^3 \le \frac{T + S^2 - 2T}{2} = \frac{S^2 - T}{2}.$$
D'où $L \ge \dfrac{2S^2}{S^2 - T + 48}$, et $L \ge \frac13 \iff 5S^2 + T \ge 48$.

*Conclure.* $T \ge \frac{q^2}{3}$ (car $(a+b+c)^2 \le 3(a^2+b^2+c^2)$ avec $a = xy$, …) et $q = \frac{9-S}{2}$ :
$$12\left(5S^2 + \frac{(9-S)^2}{12} - 48\right) = 61S^2 - 18S - 495 = (S-3)(61S+165) \ge 0,$$
car $S \ge \frac{p^2}{3} = 3$. Donc $L \ge \frac13 \ge \frac19 + \frac{2q}{27} = R$ (puisque $q \le 3$).

**Techniques :** Titu/Engel avec un numérateur bien choisi (on « multiplie haut et bas par $x$ ») ; IAG à 2 termes pour majorer une somme cyclique $\sum xy^3$ par des sommes symétriques ; identités $S = p^2-2q$, $\sum x^4 = S^2-2T$ ; QM-AM $T \ge q^2/3$ ; $S \ge 3$, $q \le 3$ ; factorisation d'un trinôme ayant la racine connue $S=3$. Plus lourde que la solution 3, mais montre comment on se débarrasse d'une somme cyclique.

---

## Solution 3 — Titu avec numérateurs $(x^3)^2$ : la plus courte

Posons $a = x^3$, $b = y^3$, $c = z^3$ et $C = a+b+c$. Alors
$$L = \frac{a}{b+8} + \frac{b}{c+8} + \frac{c}{a+8} = \sum \frac{a^2}{ab + 8a} \ge \frac{(a+b+c)^2}{(ab+bc+ca) + 8(a+b+c)}.$$
Or $ab+bc+ca \le \frac{(a+b+c)^2}{3}$, donc
$$L \ge \frac{C^2}{\frac{C^2}{3} + 8C} = \frac{3C}{C+24} = 3 - \frac{72}{C+24}.$$
Cette fonction croît avec $C$. Enfin $x^3 + 1 + 1 \ge 3x$ (IAG), donc $C \ge 3(x+y+z) - 6 = 3$, et
$$L \ge \frac{9}{27} = \frac13 \ge \frac19 + \frac{2q}{27} = R \quad (\text{car } q \le \tfrac{(x+y+z)^2}{3} = 3).$$
Égalité pour $x=y=z=1$.

**Techniques :** changement de variable $a = x^3$ (voir « au travers » des cubes) ; Titu/Engel avec numérateur $a^2$ (écrire $\frac{a}{b+8} = \frac{a^2}{ab+8a}$) ; $ab+bc+ca \le \frac{(a+b+c)^2}{3}$ ; monotonie d'une fonction homographique ; IAG $x^3+2 \ge 3x$ (ou inégalité de la moyenne d'ordre 3) ; $q \le p^2/3$ ; « **intercaler une constante** » : prouver $L \ge \frac13 \ge R$.

Pourquoi elle est remarquable : elle n'utilise jamais le caractère cyclique (la même preuve marche pour n'importe quelle permutation des dénominateurs), et elle montre que l'énoncé n'est pas serré au-delà du point d'égalité. **Recommandée** comme solution « de référence » à côté de la solution 1, qui est celle qui correspond le mieux à la forme du membre de droite.

---

## Impasses naturelles (tentatives qui échouent) et ce qu'on en apprend

### A. IAG « trop simple » : $\dfrac{x^3}{y^3+8} + \dfrac{y^3+8}{81} + \dfrac19 \ge \dfrac{x}{3}$
Serrée en $x=y=1$, donc semble bonne. Après somme : $L \ge 1 - \frac{C + 24}{81} - \frac13$, et il faut alors $C$ **petit**, alors que $C \ge 3$ seulement. Concrètement, il faudrait $(1-x)(1-y)(1-z) \ge 0$ (avec $p=3$), faux en $(0,0,3)$ (vaut $-2$).
*Pourquoi :* le compagnon $(y^3+8)/81$ est de degré 3 ; on le paie avec un $-C$, qui est trop gros loin du centre. *Leçon :* le compagnon doit être de degré $\le 2$, pour que la somme se ramène à $p$ et $q$. *Récupération :* découper $y^3+8$ en deux facteurs de degré 1 et 2 (solution 1), ou majorer $\sqrt{y^3+8}$ par un polynôme de degré 2 (variante 1').

### B. Plan tangent terme à terme : $\dfrac{x^3}{y^3+8} \ge \dfrac19 + \dfrac{x-1}{3} - \dfrac{y-1}{27}$
Le « tangent line trick » à deux variables : la somme du membre de droite vaut exactement $\frac13$. Mais l'inégalité terme à terme est **fausse** : en $(x,y) = (1, 2)$ (avec $z = 0$), $\frac{1}{16} = 0{,}0625 < \frac19 - \frac1{27} \approx 0{,}074$. Marge minimale trouvée : $-0{,}024$.
*Pourquoi :* $y \mapsto \frac{1}{y^3+8}$ n'est pas convexe sur $[0,3]$ (point d'inflexion en $y = 2^{2/3} \approx 1{,}59$), donc la tangente en $y$ n'est pas un minorant. *Leçon :* le tangent line trick exige une fonction du bon côté de sa tangente sur **tout** le domaine ; vérifier en un point loin du centre. *Récupération :* garder l'aspect linéaire en $x$ mais mettre une correction **quadratique** en $y$ : c'est exactement $\frac x3 - \frac{y^2-y+6}{27}$ (solution 1).

### C. Version quadratique : $\dfrac{x^3}{y^3+8} \ge \dfrac{9x^2 - y^2 - 2}{54}$
Tangent à l'égalité, et la somme donnerait $\frac{4S}{27} - \frac19 \ge \frac13$. **Fausse** terme à terme : marge minimale $-0{,}021$ (paire $(a,b) \approx (1{,}29;\ 1{,}71)$, c'est-à-dire numérateur $1{,}29$, dénominateur avec $1{,}71$). *Leçon :* toutes les bornes séparées tangentes ne se valent pas ; celle de la solution 1 est linéaire en $x$ précisément parce que $x^3/a$ est convexe en $x$ (minorant affine garanti) — on ne peut pas exiger plus en $x$ sans le payer.

### D. Cauchy-Schwarz « directement » : numérateurs $x^{3/2}$
$L = \sum \frac{(x^{3/2})^2}{y^3+8} \ge \frac{(\sum x^{3/2})^2}{C + 24}$. Numériquement c'est encore $\ge \frac13$ (marge minimale $0$, au centre), mais on reste bloqué avec des puissances $\frac32$ et un $C$ au dénominateur qui croît : impasse pratique. *Leçon :* dans Titu, choisir le numérateur pour que le dénominateur obtenu soit **contrôlable** : avec $\frac{a^2}{ab+8a}$, le dénominateur $ab+bc+ca + 8C$ se majore par $C$ seul (solution 3).

### E. Figer les dénominateurs et appliquer $x^3 \ge 3x - 2$
$\sum \frac{3x-2}{y^3+8} \ge R$ est vrai numériquement, mais rien n'est gagné : les dénominateurs cycliques sont toujours là, et $3x-2$ change de signe, donc on ne peut plus majorer les dénominateurs. *Leçon :* on simplifie un numérateur seulement si on sait traiter le dénominateur ensuite ; ici c'est le dénominateur qui est le vrai problème.

### F. Ordonner les variables (Tchebychev / réordonnement)
« Supposons $x \ge y \ge z$ » : interdit sans précaution, car l'expression est **cyclique**, pas symétrique (on peut supposer $x$ maximal, pas l'ordre complet). Et même avec un ordre, les numérateurs $x^3$ et les dénominateurs $y^3+8$ ne sont pas rangés de façon cohérente. *Leçon :* repérer cyclique vs symétrique avant de « WLOG » ; une stratégie qui sépare les variables (terme à terme) ou qui symétrise (Titu, solution 3) évite le problème.

---

## Vérifications numériques (python3)

Échantillon : 400 000 points uniformes sur le simplexe $x+y+z = 3$, plus toutes les permutations (l'expression est cyclique) de $(2{,}9;0{,}05;0{,}05)$, $(1{,}5;1{,}5;0)$, $(3;0;0)$, $(2;1;0)$, $(1{,}2;1;0{,}8)$, $(1;1;1)$ (zéros remplacés par $10^{-12}$). Marge = membre de gauche − membre de droite de chaque étape.

| Étape | Marge minimale | Atteinte en |
|---|---|---|
| $L - R$ | $0$ | $(1,1,1)$ |
| $L - \frac13$ | $0$ | $(1,1,1)$ |
| $\frac13 - R$ | $0$ | $(1,1,1)$ |
| Sol. 1 : $\frac{x^3}{y^3+8} - \frac x3 + \frac{y^2-y+6}{27}$ (min sur les 3 termes) | $0$ | $(1,1,1)$ |
| Var. 1' : $\frac{x^3}{a} \ge \frac x3 - \frac{2\sqrt a}{27}$ | $0$ | $(1,1,1)$ |
| Var. 1' : $\sqrt{y^3+8} \le \frac{y^2-y+6}{2}$ | $0$ | $y = 2$ (aussi $y=1$) |
| Sol. 2 : Titu $x^4$ | $0$ | $(1,1,1)$ |
| Sol. 2 : $\sum xy^3 \le \frac{S^2-T}{2}$ | $0$ | $(1,1,1)$ |
| Sol. 2 : $T \ge q^2/3$ | $0$ | $(1,1,1)$ |
| Sol. 2 : $5S^2 + T \ge 48$ | $0$ | $(1,1,1)$ |
| Sol. 3 : Titu $(x^3)^2$ | $0$ | $(1,1,1)$ et $(0,0,3)$ |
| Sol. 3 : $\sum x^3y^3 \le C^2/3$ | $0$ | $(1,1,1)$ |
| Sol. 3 : $C \ge 3$ | $0$ | $(1,1,1)$ |
| Sol. 3 : $L \ge \frac{3C}{C+24}$ | $0$ | $(1,1,1)$ |
| Impasse A : $(1-x)(1-y)(1-z) \ge 0$ | **$-2$** | $(0,0,3)$ |
| Impasse B : plan tangent | **$-0{,}024$** | $(0;2{,}06;0{,}94)$ |
| Impasse C : borne quadratique | **$-0{,}021$** | $(1{,}71;0;1{,}29)$ |
| Impasse D : Titu $x^{3/2}$, $\ge \frac13$ | $0$ (vrai mais inexploitable) | $(1,1,1)$ |
| Impasse E : $\sum\frac{3x-2}{y^3+8} \ge R$ | $0$ (vrai mais inexploitable) | $(1,1,1)$ |

Identités vérifiées à la main : $61S^2-18S-495 = (S-3)(61S+165)$ ; $\left(\frac{y^2-y+6}{2}\right)^2-(y^3+8) = \frac{(y-1)^2(y-2)^2}{4}$ ; $\sum\left(\frac x3 - \frac{y^2-y+6}{27}\right) = \frac19 + \frac{2q}{27}$ quand $p = 3$.
