---
id: "41319"
title: "Six couleurs pour un cube, douze pour un dodécaèdre"
grade: 9
theme: combinatorics
difficulty: 3
duration_min: 30
tags: [denombrement, cube, polyedre, rotation, regroupement, factorielle]
adapted_from: null
see_also: ["7660", "41320"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 76432 ; Московская математическая олимпиада, 1935, серия C, тур 2, задача 1 ; Турнир им. Ломоносова, 1986, задача 15"
  url: "https://problems.ru/view_problem_details_new.php?id=76432"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/76432.html"
---

## Statement

a) On a choisi $6$ couleurs différentes, et on peint chacune des $6$ faces d'un cube avec une
couleur différente, prise parmi ces six. De combien de façons géométriquement différentes peut-on
le faire ? Deux coloriages sont géométriquement différents si l'on ne peut pas passer de l'un à
l'autre en faisant tourner le cube autour de son centre.

b) Même question pour les $12$ faces d'un dodécaèdre régulier (un solide dont les faces sont
$12$ pentagones réguliers, trois se rencontrant à chaque sommet), peintes avec $12$ couleurs
différentes.

## Hints

1. Imagine qu'on peigne le cube posé dans une position fixe dans un atelier : on peint la face
   du dessous, celle du dessus, celle de devant, etc. Combien de façons ?
2. Combien de positions différentes peut-on donner au cube dans l'atelier ? Pense à la face qui
   est en dessous, puis à celle qui est devant.
3. Chaque coloriage géométriquement différent est compté autant de fois qu'il y a de positions.

## Solution

**a)** Fixons le cube dans une position, et peignons ses faces dans un ordre fixé (dessous,
dessus, devant, derrière, gauche, droite). Il y a $6! = 720$ façons.

Mais un même cube peint peut être posé de plusieurs façons dans l'atelier. On choisit la face
qui est en dessous ($6$ choix), puis, en tournant le cube autour de l'axe vertical, laquelle des
$4$ faces latérales est devant ($4$ choix). Cela fait $6 \times 4 = 24$ positions, qui donnent
$24$ coloriages « fixes » différents (deux positions différentes mettent une face au moins à une
autre place, et les couleurs sont toutes différentes). Chaque coloriage géométriquement différent
est donc compté exactement $24$ fois parmi les $720$ :

$$\frac{6!}{24} = \frac{720}{24} = 30.$$

Seconde méthode : tournons le cube pour que la face blanche soit dessous. La face du dessus peut
être de $5$ couleurs. Parmi les $4$ couleurs restantes, choisissons-en une, par exemple le rouge,
et tournons le cube autour de l'axe vertical pour que la face rouge soit devant. Les $3$ faces
latérales qui restent reçoivent les $3$ dernières couleurs de $3! = 6$ façons, et toutes ces
façons sont différentes (le cube n'a plus aucun mouvement libre). Total : $5 \times 6 = 30$.

**b)** Même raisonnement. Dans une position fixe, il y a $12!$ façons de peindre. Pour poser le
dodécaèdre, on choisit la face qui est en dessous ($12$ choix), puis on le fait tourner autour de
l'axe vertical : la face du dessous est un pentagone, il y a $5$ positions. Cela fait
$12 \times 5 = 60$ positions, et

$$\frac{12!}{60} = \frac{479\,001\,600}{60} = 7\,983\,360.$$

**Réponses : a) $30$ coloriages ; b) $12!/60 = 7\,983\,360$ coloriages.**
