#!/usr/bin/env python3
"""Contrastes WCAG 2.2 de la palette Th (siège design, T1/design.md).

Usage : python3 accessibilite_contrastes.py
Seuils : texte normal 4,5:1 ; grand texte (>= 18 pt ou >= 14 pt gras) et
éléments non textuels (picto, bordure de champ, anneau de focus, indicateur
d'état) 3:1 (WCAG 1.4.3 / 1.4.11).
"""

Th = {
    "Fond": "#F3F6F6", "Surface": "#FFFFFF", "Trait": "#D6E0E1",
    "Encre": "#0F2A2F", "Encre2": "#4A6166",
    "Marque": "#044550", "MarqueSurvol": "#06363F", "MarqueAppui": "#022E36",
    "Accent": "#009E99", "AccentTexte": "#007A75", "Selection": "#E6F4F3",
    "Succes": "#1E7B4A", "Alerte": "#9A5B00", "Danger": "#B3261E",
    "Desactive": "#EEF2F2", "Blanc": "#FFFFFF",
}


def lum(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted((lum(Th[a]), lum(Th[b])), reverse=True)
    return (la + 0.05) / (lb + 0.05)


CLAIRS = ["Surface", "Fond", "Selection", "Trait", "Desactive"]
SOMBRES = ["Marque", "MarqueSurvol", "MarqueAppui"]

# (premier plan, fonds, seuil, usage)
CAS = [
    ("Encre", CLAIRS, 4.5, "texte"),
    ("Encre2", CLAIRS, 4.5, "texte secondaire / désactivé"),
    ("Marque", CLAIRS[:3], 4.5, "texte marque"),
    ("AccentTexte", CLAIRS[:3], 4.5, "lien, onglet actif"),
    ("Succes", CLAIRS[:3], 4.5, "texte d'état"),
    ("Alerte", CLAIRS[:3], 4.5, "texte d'état"),
    ("Danger", CLAIRS[:3], 4.5, "texte d'erreur"),
    ("Blanc", SOMBRES + ["AccentTexte", "Succes", "Alerte", "Danger", "Accent"], 4.5, "texte sur aplat"),
    ("Accent", CLAIRS[:3] + SOMBRES, 3.0, "picto, focus, cote (non-texte)"),
    ("Trait", ["Surface", "Fond"], 3.0, "bordure de champ (non-texte)"),
    ("Encre2", ["Surface", "Fond"], 3.0, "bordure de champ (non-texte)"),
    ("Selection", ["Surface", "Fond"], 3.0, "état sélectionné par fond seul"),
    ("Desactive", ["Fond", "Surface"], 3.0, "limite tuile désactivée"),
    ("Blanc", SOMBRES, 3.0, "focus blanc sur en-tête"),
    ("Marque", ["Accent"], 4.5, "texte marque sur accent (Scr_Loading:17)"),
]

if __name__ == "__main__":
    ko = 0
    for fg, fonds, seuil, usage in CAS:
        for bg in fonds:
            r = ratio(fg, bg)
            ok = r >= seuil
            ko += not ok
            print(f"{'OK ' if ok else 'KO '} {fg:12} / {bg:12} {r:5.2f}:1  (>= {seuil}) {usage}")
    # anneau de focus : contraste avec le fond extérieur ET l'aplat du bouton
    print("\nAnneau de focus Accent sur bouton Marque posé sur :")
    for bg in ["Surface", "Fond", "Selection"]:
        print(f"  {bg:10} ext {ratio('Accent', bg):.2f} / int {ratio('Accent', 'Marque'):.2f}")
    print(f"\n{ko} paire(s) sous le seuil")
