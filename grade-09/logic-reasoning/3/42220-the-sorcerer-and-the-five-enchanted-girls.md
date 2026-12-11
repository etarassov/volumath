---
id: "42220"
title: "Le sorcier et les cinq jeunes filles ensorcelées"
grade: 9
theme: logic-reasoning
difficulty: 3
duration_min: 30
tags: [graphe, graphe-oriente, strategie, logique, denombrement]
adapted_from: null
see_also: []
same_as: []
created: 2026-12-11
source:
  name: "problems.ru (МЦНМО)"
  reference: "problems.ru, задача 109427 ; олимпиада Название Математический праздник год Дата 2007 класс Класс 6 задача Номер 6"
  url: "https://problems.ru/view_problem_details_new.php?id=109427"
  original_language: "ru"
  local_copy: "sources/originals/problems-ru-192/details/109427.html"
---
## Statement

Un sorcier a enlevé les trois filles d'un roi. Le prince Ivan vient les délivrer. Le sorcier lui dit :

« Demain matin, tu verras cinq jeunes filles ensorcelées : les trois filles du roi et deux des miennes. Tu ne pourras pas les distinguer, mais elles se reconnaîtront entre elles. Je m'approcherai de l'une d'elles et je lui demanderai, pour chacune des cinq : « Est-ce une princesse ? » Elle pourra répondre la vérité ou mentir, mais elle devra désigner comme princesses **exactement deux** jeunes filles (elle peut se désigner elle-même). Ensuite, j'interrogerai de la même façon chacune des autres. Si alors tu devines qui sont les trois princesses, je te laisse partir sain et sauf. Et si, de plus, tu devines laquelle est l'aînée, laquelle est la cadette et laquelle est la benjamine, tu pourras les emmener. »

Ivan peut remettre aux princesses un message pour leur dire qui désigner. Peut-il, **quelles que soient les réponses des filles du sorcier** :

a) s'en tirer sain et sauf ?

b) emmener les princesses avec lui ?

## Hints

1. Une réponse est une liste de deux noms. Combien de fois chaque jeune fille est-elle nommée en tout ?
2. a) Pense à faire désigner par toutes les princesses les mêmes deux personnes.
3. b) Cherche un schéma où chaque princesse a un rôle reconnaissable à la façon dont elle est désignée par les autres et se désigne elle-même.
4. b) Il faut que les filles du sorcier ne puissent pas imiter ce que fait la princesse « repérable ».

## Solution

On note les princesses $A$ (l'aînée), $M$ (la cadette) et $B$ (la benjamine), et les filles du sorcier $S_1$ et $S_2$. Ivan voit toutes les réponses. Chaque jeune fille désigne deux personnes : on peut dessiner une flèche de la jeune fille qui répond vers chacune des deux personnes qu'elle désigne.

**a) Oui.** Les jeunes filles se reconnaissent entre elles : les princesses savent donc qui sont les filles du sorcier. Ivan leur écrit : « Chacune de vous désigne comme princesses les deux filles du sorcier. »

Comptons alors combien de fois chacune est désignée.

- Les trois princesses désignent chacune $S_1$ et $S_2$. Donc $S_1$ et $S_2$ sont désignées chacune **au moins $3$ fois**.
- Une princesse n'est jamais désignée par une princesse : seules $S_1$ et $S_2$ peuvent la désigner. Elle est donc désignée **au plus $2$ fois**.

Ivan compte les désignations : les deux jeunes filles désignées au moins $3$ fois sont les filles du sorcier ; les trois autres sont les princesses. Il peut repartir sain et sauf.

**b) Oui.** Voici le message à remettre :

- l'aînée $A$ désigne la cadette $M$ et la benjamine $B$ ;
- la benjamine $B$ désigne la cadette $M$ et l'aînée $A$ ;
- la cadette $M$ se désigne elle-même et désigne la benjamine $B$.

*Retrouver $M$.* Cherchons une jeune fille qui se désigne elle-même **et** qui est désignée par au moins deux autres jeunes filles. $M$ est dans ce cas : elle se désigne, et elle est désignée par $A$ et par $B$. Une fille du sorcier ne peut pas l'être : les princesses ne désignent jamais les filles du sorcier (dans le message de a) comme ici), donc une fille du sorcier n'est désignée que par l'autre fille du sorcier, c'est-à-dire par au plus une personne. Ivan identifie donc $M$ sans erreur.

*Retrouver $B$ puis $A$.* $M$ désigne $M$ et $B$ : l'autre jeune fille désignée par $M$ est $B$. Ensuite $B$ désigne $M$ et $A$ : l'autre jeune fille désignée par $B$ est $A$. Ivan connaît ainsi $M$, puis $B$, puis $A$.

**Conclusion.** Dans les deux cas, Ivan s'en sort : il peut quitter le sorcier sain et sauf, et même emmener les trois princesses.
