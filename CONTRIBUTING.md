# How to contribute

| You know | You can |
|---|---|
| mathematics, but not Lean | suggest a theorem in the [forum](https://tetrationforum.org), or read a statement and check that it says what its description promises |
| some Lean, but not Git | post your code in the forum and add "Published under Apache 2.0". Somebody transfers it, under your name |
| Lean and Git | open a pull request |

## Four rules

1. **One folder per topic.** Theorems from the refereed literature go to `TetrationForum/Classics/YourTopic/`, everything
   else to `TetrationForum/ForumMethods/YourTopic/`. If you are not sure, take `ForumMethods`. The folder contains the Lean files and a
   `README.md`, a short overview that says what is proved and what is not, and links the PDF. The easiest way is to copy
   [`TetrationForum/Basics/Introduction`](TetrationForum/Basics/Introduction). If the topic exists already, add your files there.
2. **Explain it for readers who do not know Lean.** Describe each main theorem in words, in a comment directly above it.
   Normally there is also a classical proof, as in a paper, in the folder `text` of the topic: LaTeX source and PDF.
   [This one](TetrationForum/Basics/Introduction/text/introduction.tex) is a template. An AI system may write it. At the top it
   says which Lean theorems it describes, and whether a person has read it. For a classic also name the publication.
3. **Name the people.** Add a row to the table in the [README](README.md): who found the theorem, with the publication if
   it is a classic, and who wrote the Lean proof. Your forum name is fine. If an AI system helped, say so.
4. **Be able to explain your statement.** You do not have to explain every step of the proof, Lean has checked it.

There are no rules on style. To avoid clashes of names, put your code into a `namespace` with the name of your topic. By contributing you publish your work under the [Apache 2.0](LICENSE) license.

## What happens with a pull request

GitHub checks automatically, and tells you what is missing:

- everything compiles, without `sorry` and without additional axioms;
- each Lean file names its authors at the top;
- each topic has a `README.md` with the sections "What is proved" and "What is not proved", and is listed in the main README;
- classics do not import forum methods, and no name is used twice.

If the text or its PDF is missing, you only get a hint. It does not stop the pull request.

A person then reads the statements and definitions, not the proofs. If nobody finds the time within two weeks, the proof is
accepted anyway, and the table says "not yet" under "Statement read by".

## Names

Everybody who contributed something essential is named, also without a pull request: for an idea, a proof on paper, the Lean
proof, or reading the statement. Use your real name or your forum name, as you like. To change or remove your name later,
write in the forum or open an issue.
