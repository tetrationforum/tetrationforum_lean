# How to contribute

| You know | You can |
|---|---|
| mathematics, but not Lean | suggest a theorem in the [forum](https://tetrationforum.org), or read a statement and check that it says what its description promises |
| some Lean, but not Git | post your code in the forum and add "Published under Apache 2.0". Somebody transfers it, under your name |
| Lean and Git | open a pull request |

## Four rules

1. **One folder per entry.** An entry is what one would write in one paper: a main result and what belongs to it. Copy
   [`TetrationForum/Introduction`](TetrationForum/Introduction) to `TetrationForum/YourEntry` and replace the content. The name says what is
   proved, for example `KneserUniqueness`. Choose it well, it never changes. The README says what is proved and what is not.
2. **Explain it for readers who do not know Lean.** Describe each main theorem in words, in a comment directly above it.
   Normally there is also a classical proof, as in a paper, in the folder `text`: LaTeX source and PDF. An AI system may write
   it. At the top it says which Lean theorems it describes, and whether a person has read it.
3. **Name the people**, at the top of the README of your entry: who found the theorem, with the publication if there is one, and who
   wrote the Lean proof. Your forum name is fine. If an AI system helped, say so.
4. **Be able to explain your statement.** You do not have to explain every step of the proof, Lean has checked it.

Use the [definitions that exist already](README.md#definitions-to-use), and put your code into `namespace TetrationForum.YourEntry`.
There are no rules on style. By contributing you publish your work under the [Apache 2.0](LICENSE) license.

## Changing an entry

- **Improve:** you may correct, shorten and add to every entry, also those of others. Add your name.
- **Keep:** theorems that are listed in the README keep their name and their meaning. Put a stronger version next to the old one.
- **New entry instead:** if it is a different main result, or if it needs an entry that itself builds on this one. For
  example, that two constructions give the same function is an entry of its own.

## What happens with a pull request

GitHub checks automatically, and tells you what is missing:

- everything compiles, without `sorry` and without additional axioms, and no name is used twice;
- each Lean file names its authors at the top;
- each entry has a README with the people, "What is proved" and "What is not proved", and the theorems named there exist;
- no entry was renamed or removed, and entries do not use each other in a circle;
- the table in the main README is up to date. `python3 .github/check.py --write` writes it, and if it is not, the check shows the
  lines to copy.

If the text or its PDF is missing, you only get a hint. It does not stop the pull request.

A person then reads the statements and definitions, not the proofs, and looks whether a definition exists already. If nobody finds
the time within two weeks, the proof is accepted anyway, and the table says "not yet" under "Statement read by".

## Names of people

Everybody who contributed something essential is named, also without a pull request: for an idea, a proof on paper, the Lean
proof, or reading the statement. Use your real name or your forum name, as you like. To change or remove your name later,
write in the forum or open an issue.
