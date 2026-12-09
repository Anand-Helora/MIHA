# T14 — Mesures avant / après (9 décembre 2026)

Sonde : intervalle de 50 ms dans la page Studio ; on additionne les pauses de plus de 150 ms du fil principal (temps où
l'appli est figée), jusqu'à 6 s de calme. Aperçu Studio (plus lent que l'appli publiée), CHJ/A/N00/001, référentiels déjà lus.

| Geste | Avant (T13) | Après (T14) |
|---|---|---|
| Changer de local dans la liste de gauche | ≈ 55 s figé (deux mesures : 39,4 s + 16,3 s) | 1,0 à 1,2 s |
| Local → Éléments | 9,6 s figé, prêt à 15 s | 1,8 s, prêt à 2,7 s |
| Éléments → Local | 17,9 s | 2,0 s |
| Local → Influences | 4,0 s | 0,9 s |
| Local → Étage | non mesuré | 1,0 s |
| Étage → autre local | non mesuré | 1,9 s |
| Première ouverture d'un local (rien en cache) | non mesuré | 1,6 s figé, prêt à 3,2 s |

Contrôles visuels faits : fiche (28/30, 22/30, 18/30), journal, titres, influences 17/17, éléments et photos, fiche A4,
Modifier puis Annuler sur Influences (aucune écriture), étage et liste des services.

Incident de collage corrigé : `IfError(ClearCollect(...); Set(...), Clear(col))` — la branche d'erreur rendait une table,
Studio refusait tout l'OnVisible de Scr_Local (fiche vide). Corrigé en `Clear(col); Set(clé, "")` (générateur et Studio, 12 endroits).

Non collés (restent en version T13, fonctionnels) : Scr_Coupe (garde gBlocs, gain mineur), Scr_FicheInfl (colonne Prem).
