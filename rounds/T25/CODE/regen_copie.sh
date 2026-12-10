#!/bin/bash
# T25, rôle CODE : preuve de reproductibilité de rounds/T25/app/ SANS toucher au dépôt.
# Copie le dépôt dans /tmp (sans images), remplace les chemins absolus des générateurs (/home/claude/norah, /home/claude/miha)
# par la copie, relance la chaîne (miha_t21 -> v10 ; t23_c -> T23/C/sortie ; t23_phase1 -> T23/F1), assemble v10 + F1
# comme rounds/T25/app/ et compare octet par octet. N'écrit que dans /tmp.
# Usage : bash rounds/T25/CODE/regen_copie.sh [dossier_copie]   (défaut /tmp/miha_copie)
set -euo pipefail
REEL=/home/claude/miha
COPIE=${1:-/tmp/miha_copie}
case "$COPIE" in /tmp/*) ;; *) echo "refus : la copie doit être sous /tmp" >&2; exit 2;; esac
rm -rf "$COPIE" "$COPIE.app" && mkdir -p "$COPIE"
( cd "$REEL" && tar --exclude='*.png' --exclude='*.jpg' --exclude='*.gif' --exclude='*.pdf' --exclude='./tmp' -cf - . ) | tar -xf - -C "$COPIE"
grep -rl "/home/claude/norah\|/home/claude/miha" --include=*.py --include=*.sh "$COPIE" \
  | xargs sed -i "s#/home/claude/norah#$COPIE#g; s#/home/claude/miha#$COPIE#g"
cd "$COPIE"
mv v10 v10_disque
python3 -B tools/miha_t21.py > /dev/null
diff -rq v10 "$REEL/v10" && echo "v10 : régénéré identique"
python3 -B rounds/T23/C/t23_c.py > /dev/null
diff -rq rounds/T23/C/sortie "$REEL/rounds/T23/C/sortie" || echo "(T23/C/sortie : écarts ci-dessus ; ce dossier n'est pas collé)"
python3 -B tools/t23_phase1.py > /dev/null
diff -rq rounds/T23/F1 "$REEL/rounds/T23/F1" && echo "T23/F1 : régénéré identique"
mkdir -p "$COPIE.app/screens"
cp v10/screens/*.yaml "$COPIE.app/screens/"
cp rounds/T23/F1/screens/*.yaml "$COPIE.app/screens/"
cp rounds/T23/F1/App.Formulas.*.pfx "$COPIE.app/"
diff -rq "$COPIE.app" "$REEL/rounds/T25/app" && echo "rounds/T25/app : régénéré identique ($(ls "$COPIE.app/screens" | wc -l) écrans + 2 App.Formulas)"
