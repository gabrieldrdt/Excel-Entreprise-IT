# Export 1000 entreprises informatiques — Métropole de Toulouse (méthode INSEE/Sirene)

Ce paquet génère un fichier Excel avec **jusqu’à 1000 entreprises** liées à l’informatique autour de Toulouse
(NAF 62.* et 63.*). Il interroge **l’API officielle INSEE Sirene** (version V3).

## Étapes rapides

1) **Créer un compte** sur le portail INSEE API et récupérer vos **identifiants** (client_id / client_secret).
   - Portail : https://api.insee.fr/catalogue (créez une application et abonnez-la à l’API Sirene)
2) **Copier** `config.example.json` en `config.json` et **renseigner** `client_id` et `client_secret`.
3) (Optionnel) Vérifiez la **liste des communes** couvertes dans `sirene_toulouse_it_export.py` (Toulouse, Blagnac, Labège, Colomiers, Balma, Ramonville, etc.).
4) Installer les dépendances et **lancer l’export** :

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python sirene_toulouse_it_export.py --max 1000 --outfile entreprises_informatique_toulouse.xlsx
```

Le script crée un **Excel** avec les colonnes : `Entreprise, SIREN, SIRET, Commune, CodePostal, NAF, Catégorie`.

## Détails techniques

- **NAF ciblés** par défaut : 62.01Z, 62.02A, 62.03Z, 62.09Z, 63.11Z, 63.12Z
- **Périmètre géographique** : listé via **codes INSEE communes** (Toulouse métropole). Ajustable facilement.
- **Déduplication** : par SIREN (on garde le 1er établissement trouvé) pour éviter les doublons.
- **Pagination** : itération par pages jusqu’à atteindre le plafond `--max` (1000 par défaut).
- **Catégorisation** : mappage simple NAF → catégorie (modifiable dans le script).

## Notes

- Les résultats dépendent de l’INSEE (statut actif/inactif, libellés, etc.).
- Vous pouvez étendre à d’autres NAF (ex: 61.* télécoms) ou communes (Muret, Pibrac...) en modifiant les listes.
- Pour relancer avec 5000 entrées : `--max 5000` (attention au temps / quotas).

Bon export !
