#!/bin/sh
# Usage : ou_generer.sh "chaîne distinctive" -> fichiers générateurs (.py) qui la contiennent, avec n° de ligne
cd /home/claude/miha
grep -rnF -- "$1" tools/*.py rounds/T1*/*/*.py rounds/T2*/*/*.py rounds/T13/*/*.py 2>/dev/null | grep -v "/sortie/\|essai\|controle_\|rendu_\|/T25/" | cut -c1-220
