#!/usr/bin/env bash
# Checks the rules of CONTRIBUTING.md that a program can check.
# Run in the top directory: bash .github/check-structure.sh
set -u
bad=0
err() { echo "::error file=$1::$2"; bad=1; }

while IFS= read -r f; do
  case "$f" in
    .github/lean/*) continue ;;
    TetrationForum/Basics/*/*.lean|TetrationForum/Classics/*/*.lean|TetrationForum/ForumMethods/*/*.lean) ;;
    *) err "$f" "$f: put Lean files into a topic folder, for example TetrationForum/ForumMethods/YourTopic/"; continue ;;
  esac
  head -n 10 "$f" | grep -qE '^Authors: *[^ ]' || err "$f" "$f: the line 'Authors: ...' is missing at the top. Copy the first lines of TetrationForum/Basics/Introduction/Tetration.lean"
  case "$f" in
    TetrationForum/Basics/*) forbidden='Classics|ForumMethods' ;;
    TetrationForum/Classics/*) forbidden='ForumMethods' ;;
    *) continue ;;
  esac
  ! grep -qE "^[a-z ]*import +(all +)?TetrationForum\.($forbidden)\b" "$f" || err "$f" "$f: must not import $forbidden, see the table 'Structure' in README.md"
done < <(git ls-files --cached --others --exclude-standard '*.lean')

for d in TetrationForum/*/*/; do
  [ -d "$d" ] || continue
  r="${d}README.md"
  if [ ! -f "$r" ]; then err "$r" "$r is missing. Copy the one of TetrationForum/Basics/Introduction"; continue; fi
  for h in 'What is proved' 'What is not proved'; do
    grep -qxF "## $h" "$r" || err "$r" "$r: the section '## $h' is missing"
  done
  grep -qF "]($r)" README.md || err README.md "README.md: add a row for ${d%/} to the table, with a link to $r"
  case "$d" in TetrationForum/ForumMethods/*)
    # only a hint
    [ -n "$(ls "${d}text" 2>/dev/null)" ] || echo "::notice file=$r::${d%/}: a readable proof in the folder 'text' would help readers, see CONTRIBUTING.md" ;;
  esac
done

[ $bad = 0 ] && echo 'Structure is fine.'
exit $bad
