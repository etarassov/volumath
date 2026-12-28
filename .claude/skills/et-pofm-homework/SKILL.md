---
name: et-pofm-homework
description: Turn a POFM (or similar olympiad) assignment into a study path - solutions, analysis of the techniques, failed attempts, then two progressions of exercises with hints and solutions that lead a student to the assignment.
argument-hint: <assignment file> [instructions]
disable-model-invocation: true
---

# From an assignment to a study path

Arguments: $ARGUMENTS

The arguments, or a file attached to the message, give the assignment. With no file, ask for
it. Anything else in the message is an instruction and wins over this page.

The goal is not to solve the assignment for the student. It is to teach them the techniques, and
the intuition for when each one works, so that they can solve it themselves.

**Worked example.** `drafts/algebre-analyse.md`, `drafts/algebre-impasses.md`,
`drafts/partie1-*.md`, `drafts/partie2-*.md` and `drafts/pofm-solutions-canoniques.md` are the
result on an inequalities sheet, and the level of quality to match. Before writing a document,
read its counterpart there. Copy the form, not the inequality content.

## What to produce

Everything goes in `drafts/<yyyy-mm>-<topic>/`, a new folder per assignment.

| File | Language | For | Content |
|---|---|---|---|
| `analyse.md` | English | parent | every solution found, the one to teach, the toolbox, the scope |
| `impasses.md` | English | parent | failed attempts, why they fail, how to recover |
| `solutions.md` + PDF | French | parent, then student | simplest solutions of every exercise |
| `partie1-enonces`, `-indices`, `-corrige` + PDF | French | student | 30 to 50 small problems, technique by technique |
| `partie2-enonces`, `-indices`, `-corrige` + PDF | French | student | about 30 problems that chain techniques |

## Phase 1: understand the assignment

1. **Read it twice**, as text and with your own eyes:
   `python3 .claude/skills/et-pofm-homework/homework.py read <file.pdf> <scratch folder>`,
   then look at every page image. Text extraction loses exponents, bars and signs. For an image, just look at it.
2. **Check that each statement is correct** before solving it. Handouts contain mistakes: a
   missing hypothesis, a trivial bound, swapped letters. Test with numbers. Report what you find.
3. **Look at what exists.** Search `drafts/` for the same assignment already solved, and read the
   toolbox of earlier `analyse.md` files: that is what the student has already practised.
4. **Solve every exercise in several ways**, at least 2, better 3 or more. Say so plainly when only
   one exists; never pad the list with a rewording. Look for the solution with the most familiar
   tools, not the cleverest.
5. **For the hard ones, start subagents in parallel**, one per exercise, when you have fewer than
   two solutions or an incomplete one. Running this command is the user's agreement to that. Give
   each agent the full statement, what is known, the level of the student, and ask for complete
   proofs, numerical checks, and failed attempts. One search for an official solution is fine.
6. **Verify every proof yourself, line by line**, those of the agents and those found in older files
   too. A step checked only by computer is a gap, and must be called one.
7. **Choose the solution to teach** for each exercise: the simplest and clearest, the one that uses
   the techniques of the theme.

### `impasses.md`

For each exercise, two or three naive attempts a student would really make with the techniques of
the theme. For each one:

- what goes wrong, with an explicit counterexample or number;
- *why* it fails, and what that teaches;
- *how to recover*: how the failure itself points to a working solution.

End with the numbered list of recurring lessons. They are the backbone of part 1.

### `analyse.md`

An overview table (kind, number of solutions, the one to teach, techniques, difficulty), every
solution in a few lines, then the toolbox: one line per technique with a code, the exercises that
use it, **what the student must really understand**, and whether earlier sheets cover it. Finish
with the proposed scope: which exercises the path leads to, which to leave out and why.

### Stop here, once

Summarise in the chat: mistakes in the assignment, solutions found, the techniques that are new to
the student, the proposed scope. Then ask whether to build the exercises on that scope. The user
wants to refine it at this point. Go on without asking only if they said so in advance.

## Phase 2: part 1, the techniques

30 to 50 small problems, one group per technique, from the most direct to the most delicate. If the
theme is new to the student, start with the basic results themselves.

Within a group, show **the same idea in different clothes**:

- other variable names, other kinds of terms ($x^2 + 2x + 1$ and not only $x^2 + 2xy + y^2$);
- other questions: prove, find the best bound, compute from known values, "does it exist?", true or
  false, find the mistake in a student's argument;
- a more general version, and a more special one.

Build the intuition, not only the skill. Each group needs problems on **when the technique works,
when it does not, and which hypotheses matter**. Turn the failed attempts and lessons of
`impasses.md` into problems: a wrong argument to diagnose, a step that can never be part of the
proof, a choice that fails next to one that works.

## Phase 3: part 2, chaining

About 30 problems, in one short ladder per exercise of the assignment. The basic techniques are
acquired; each problem chains at least two. The first number is the target exercise: 3.1, 3.2, 3.3
lead to exercise 3. The last step is a close variant, so that the real exercise feels familiar,
but **never the exercise itself, nor its key step given away**.

## Rules for the sheets

- **Statements and hints carry no title, no introduction, no section header.** Only the numbers and
  the exercises: `**2.3** ★★ Soient...`. The first number is the group. One to four stars.
- **Hints are on their own sheet**, one per problem, one short line. A hint is a nudge, not the first
  step of the solution. It can be a question, a special case, or just another exercise
  ("Exercice 2.7."). Reading it must still leave the problem to solve.
- **Solutions**: short but complete, with the equality case or the example that shows a bound is
  reached. Part 1: then the lesson in one line, and the exercise of the assignment it prepares.
  Part 2: the techniques chained, and the link with the assignment.
- **`solutions.md`**: for each exercise the statement, the recommended solution first, then the other
  simple ones. Every proof complete.
- French as a French student reads it, and the maths rules of `CLAUDE.md` (« What survives the trip to
  Typst »): no `\dfrac`, `\text{2,5}` for decimals, no `\left]`. A tall fraction goes on its own `$$` line:
  inside a list, two of them on neighbouring lines touch. Outside maths, no rare symbols: they
  print as empty boxes.

## Check before saying it is done

1. **Every claim.** With a short script: random points for an inequality (near the edges too),
   brute force for integers, both sides of an identity. Test the counterexamples as well. Then
   reread the proofs: a numerical check is not a proof.
2. **Build**: `python3 .claude/skills/et-pofm-homework/homework.py build drafts/<folder>`. It refuses to build when the three sheets of a part
   do not have the same exercises, a reference points nowhere, a list is badly spaced, or pandoc
   warns.
3. **Look at every page** in `build/homework/<folder>/`. The build cannot see an ugly page.
4. Read the hints next to the statements once more, and shorten those that say too much.

Finish with links to the PDFs, the table of groups, and what you could not settle.

## Committing

Only when asked. The repository is **public**: never write who the student is, and never add the
assignment file itself, which belongs to its authors.
