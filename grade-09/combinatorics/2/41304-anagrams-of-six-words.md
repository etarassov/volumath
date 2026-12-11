---
id: "41304"
title: "Les anagrammes de six mots"
grade: 9
theme: combinatorics
difficulty: 2
duration_min: 30
tags: [denombrement, anagrammes, permutations, factorielle]
adapted_from: null
see_also: ["41311", "41321"]
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задачи 60394 et 30330 ; Алфутова Н.Б., Устинов А.В. «Алгебра и теория чисел», МЦНМО, 2002, задача 02.060 ; Генкин С.А., Итенберг И.В., Фомин Д.В. «Ленинградские математические кружки», 1994, гл. 3, задача 017. Mots russes remplacés par des mots français."
  url: "https://problems.ru/view_problem_details_new.php?id=60394"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru/details/60394.html"
---

## Statement

Une **anagramme** d'un mot est un « mot » obtenu en changeant l'ordre de ses lettres, qu'il ait
un sens ou non. Le mot lui-même compte parmi ses anagrammes : ainsi ABC a $6$ anagrammes, ABC,
ACB, BAC, BCA, CAB et CBA.

Combien d'anagrammes ont les mots suivants ?

a) POINT  b) CARRE  c) PARALLELE  d) BISSECTRICE  e) ABRACADABRA  f) COMBINATOIRE

## Hints

1. Quand toutes les lettres sont différentes, une anagramme est simplement une façon de ranger
   les lettres.
2. Pour CARRE, fais comme si les deux R étaient différents, $R_1$ et $R_2$. Combien de fois
   chaque vraie anagramme a-t-elle alors été comptée ?
3. Autre idée : commence par choisir les places des lettres répétées, puis range les autres
   lettres dans les places restantes.

## Solution

**a) POINT.** Les $5$ lettres sont différentes. On choisit la première lettre ($5$ choix), puis la
deuxième ($4$ choix), etc. : $5! = 120$ anagrammes.

**b) CARRE.** Il y a deux R. Première méthode : peignons provisoirement un R en rouge et l'autre
en bleu. Avec $5$ lettres toutes différentes, on obtient $5! = 120$ mots. Mais deux mots qui ne
diffèrent que par l'échange des deux R deviennent identiques quand on efface les couleurs : les
$120$ mots se regroupent par paires, et il y a $120 / 2 = 60$ anagrammes.

Seconde méthode : on choisit les $2$ places des R parmi les $5$. Il y a $5 \times 4 / 2 = 10$
façons (on choisit une place puis une autre, et chaque paire a été comptée deux fois). Puis on
range C, A, E dans les $3$ places restantes : $3! = 6$ façons. Total : $10 \times 6 = 60$.

**c) PARALLELE.** $9$ lettres : P, R une fois, A deux fois, E deux fois, L trois fois. Si on
rend toutes les lettres différentes, on a $9!$ mots. Effacer la différence entre les deux A
regroupe ces mots par paquets de $2! = 2$, puis effacer celle entre les deux E par paquets de
$2$, puis celle entre les trois L par paquets de $3! = 6$ (les trois L peuvent être rangés
de $6$ façons entre eux). D'où

$$\frac{9!}{2! \times 2! \times 3!} = \frac{362\,880}{24} = 15\,120.$$

**d) BISSECTRICE.** $11$ lettres : B, T, R une fois, et I, S, E, C deux fois chacune :

$$\frac{11!}{2! \times 2! \times 2! \times 2!} = \frac{39\,916\,800}{16} = 2\,494\,800.$$

**e) ABRACADABRA.** $11$ lettres : A cinq fois, B et R deux fois, C et D une fois :

$$\frac{11!}{5! \times 2! \times 2!} = \frac{39\,916\,800}{480} = 83\,160.$$

**f) COMBINATOIRE.** $12$ lettres : O et I deux fois, les huit autres une fois :

$$\frac{12!}{2! \times 2!} = \frac{479\,001\,600}{4} = 119\,750\,400.$$

**Réponses : a) $120$ ; b) $60$ ; c) $15\,120$ ; d) $2\,494\,800$ ; e) $83\,160$ ;
f) $119\,750\,400$.**

## Going further

La règle générale : un mot de $n$ lettres où une lettre apparaît $k_1$ fois, une autre $k_2$
fois, …, une dernière $k_m$ fois (avec $k_1 + \cdots + k_m = n$) a

$$\frac{n!}{k_1! \, k_2! \cdots k_m!}$$

anagrammes. On peut aussi le voir comme dans la seconde méthode de b) : on choisit les places de
la première lettre, puis celles de la deuxième parmi les places restantes, et ainsi de suite.
