#!/bin/sh
# gzip+base64 de chaque fichier v4 a coller dans Studio
cd "$(dirname "$0")/../${1:-v4}" || exit 1
mkdir -p b64
gzip -9 -n -c App.Formulas.fr.pfx | base64 -w0 > b64/App.Formulas.fr.pfx.b64
for f in screens/*.yaml; do n=$(basename "$f"); gzip -9 -n -c "$f" | base64 -w0 > "b64/$n.b64"; done
