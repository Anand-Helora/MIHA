#!/bin/bash
# T25, rôle SP, tour 2 : preuve des correctifs de la liste A SANS toucher au dépôt.
# Copie le dépôt dans rounds/T25/SP/regen/depot (sans images, sans rounds/T25), y remplace les chemins absolus, applique
# correctifs_source.py, relance la chaîne (miha_t21 -> v10 ; t23_c -> T23/C/sortie ; t23_phase1 -> T23/F1), assemble
# v10 + F1 dans rounds/T25/SP/regen/app (comme rounds/T25/app), puis lance controle_sp.py, verif_studio et les essais.
# Variante de rounds/T25/CODE/regen_copie.sh ; n'écrit que sous rounds/T25/SP/regen/.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
REEL=/home/claude/miha
SP=$REEL/rounds/T25/SP
BASE=$SP/regen
COPIE=$BASE/depot
APP=$BASE/app
rm -rf "$BASE" && mkdir -p "$COPIE" "$APP/screens"
( cd "$REEL" && tar --exclude='*.png' --exclude='*.jpg' --exclude='*.gif' --exclude='*.pdf' --exclude='./tmp' \
      --exclude='./rounds/T25' --exclude='__pycache__' -cf - . ) | tar -xf - -C "$COPIE"
grep -rl "/home/claude/norah\|/home/claude/miha" --include=*.py --include=*.sh "$COPIE" \
  | xargs sed -i -E "s#/home/claude/(norah|miha)#$COPIE#g"
echo "== correctifs (liste A)"
python3 -B "$SP/correctifs_source.py" "$COPIE"
cd "$COPIE"
echo "== chaîne (v9 d'abord : les essais T21 comparent la régénération en mémoire à v9/)"
python3 -B tools/miha_t20.py > "$BASE/miha_t20.log" 2>&1 || { tail -20 "$BASE/miha_t20.log"; exit 1; }
python3 -B tools/miha_t21.py > "$BASE/miha_t21.log" 2>&1 || { tail -20 "$BASE/miha_t21.log"; exit 1; }
python3 -B rounds/T23/C/t23_c.py > "$BASE/t23_c.log" 2>&1 || { tail -20 "$BASE/t23_c.log"; exit 1; }
python3 -B tools/t23_phase1.py > "$BASE/t23_phase1.log" 2>&1 || { tail -20 "$BASE/t23_phase1.log"; exit 1; }
cp v10/screens/*.yaml "$APP/screens/"
cp rounds/T23/F1/screens/*.yaml "$APP/screens/"
cp rounds/T23/F1/App.Formulas.*.pfx "$APP/"
echo "== passe finale SP (24 lectures entières)"
python3 -B "$SP/passe_finale_sp.py" "$APP"
echo "== écarts avec l'appli collée (fichiers modifiés attendus : Scr_Local, Scr_Influences, Scr_Relire, Scr_Utilisation, App.Formulas)"
diff -rq "$APP" "$REEL/rounds/T25/app" || true
echo "== controle_sp.py"
python3 -B "$SP/controle_sp.py" "$APP"
echo "== contrôleur CODE (P04 lectures entières, P09 délégation selon la règle calée sur les 65)"
python3 -B "$REEL/rounds/T25/CODE/controle_complet.py" --app "$APP" --sortie "$BASE/rapport_code.txt" > /dev/null 2>&1 || true
grep -E "^P04 |^P09 " "$BASE/rapport_code.txt"; sed -n '/^\[P09\]/,/^$/p' "$BASE/rapport_code.txt" | grep -i "relire\|utilisation" || echo "P09 : rien sur Scr_Relire ni Scr_Utilisation"
echo "== verif_studio"
python3 -B tools/verif_studio.py "$APP"/screens/*.yaml "$APP/App.Formulas.en.pfx"
echo "== essais existants (sur la copie)"
for e in "tools/verif_studio.py v10" "rounds/T21/A/essai_a.py" "rounds/T21/B/essai_b.py --avec-a" "rounds/T23/A/essai_t23a.py" \
         "rounds/T23/B/controle_t23b.py" "rounds/T23/C/essai_t23.py --autotest" "rounds/T16/F/essai.py" "rounds/T14/F/essai.py"; do
  set +e
  python3 -B $e > "$BASE/essai.log" 2>&1; rc=$?
  set -e
  echo "$e -> code $rc : $(grep -v '^\s*$' "$BASE/essai.log" | tail -2 | tr '\n' ' ' | cut -c1-260)"
done
