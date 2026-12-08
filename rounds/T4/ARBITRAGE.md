# Table ronde 4 — Arbitrage (architecte IA)

Sources : `ux.md`, `design.md`, `architecte.md`. Maquette : artefact « NoraH — maquette de modernisation » (6 planches).

## Retenu
1. **Direction visuelle « feuille technique cotée »** (design) : une seule marque graphique, le trait de cote chaud (sélection, chargement, échéance). Aucune ombre, aucun dégradé, aucune carte dans une carte.
2. **Gabarit liste + fiche** pour Inventaire, Extincteurs et Documents : liste d'environ 902 px, fiche de 400 px, 0 défilement horizontal à 1366 px. Les colonnes de localisation quittent les tableaux.
3. **Barre de contexte commune** (UX P1 + design) : Pôle (facultatif) › Site (Combobox avec recherche) › Bloc › Étage (facultatif), tous libellés ; `gCtx` mémorise la localisation ; l'accueil propose « Reprendre l'inventaire ».
4. **Fiche à onglets** (Tab list) ; édition par un bouton « Modifier » explicite ; l'icône Agrandir ne bascule plus l'édition.
5. **Extincteurs** : badge de statut, échéance calculée et colorée, onglets de statut avec effectifs réels, règle d'échéance dans la fiche.
6. **Recherche** : onglets par source avec effectifs, tableau à en-têtes, Entrée ouvre un résultat unique.
7. **Chargement** : trait de cote tracé une fois (pas de Spinner, qui boucle).

## Contrôles (architecte)
- Combobox moderne (`ModernCombobox`, `SelectMultiple = false`) à la place des Dropdown ; Tab list ; Text input ; Button ; Badge.
- **Data Grid** (`ModernDataGrid`, GA) pour Inventaire et Recherche **après un essai** sur un écran jetable (SharePoint direct ou collection), le contrôle Table étant déprécié. Repli : galerie à colonnes jetonnées (`TColonne`).
- Galeries conservées pour Extincteurs (photo, badges) et la liste des documents.
- En-tête maison conservé (le contrôle Header moderne ne se colore pas).

## Socle (accord d'Anand du 8/12 : UDF, UDT, composants)
- Composants : `cmpEntete`, `cmpContexte`, `cmpEtat`.
- Types : `TLoc`, `TColonne`, `TEcheance`.
- Fonctions : `Echeance(date)`, `BadgeSvg`, `CoteSvg`, `FilAriane`.

## Ordre de mise en œuvre proposé
Essai Data Grid → Recherche → composants et barre de contexte → Inventaire → Extincteurs → Documents. Les formulaires qui écrivent restent ceux de la V3 tant que l'essai n'a pas été validé.

## Écarté
Contrôle Table (déprécié), Dropdown moderne (préversion), Header moderne, Spinner, compteurs décoratifs à l'accueil.
