# Apprentis d'Auteuil - Carte des Zones de Vie

Application Streamlit interactive visualisant les établissements Apprentis d'Auteuil et leurs zones de couverture géographique par tranche d'âge.

## 🚀 Déploiement sur Streamlit Community Cloud

### Prérequis
- Un compte GitHub
- Un compte Streamlit Cloud (gratuit) : https://share.streamlit.io/

### Étapes de déploiement

1. **Créer un nouveau repository GitHub**
   - Allez sur https://github.com/new
   - Nommez-le (ex: `apprentis-auteuil-map`)
   - Laissez-le public (requis pour le tier gratuit)

2. **Uploader les fichiers**
   
   Uploadez tous les fichiers de ce dossier (`streamlit_cloud/`) à la racine de votre repository:
   ```
   ├── .streamlit/
   │   └── config.toml
   ├── app.py
   ├── Draft etablissements.csv
   ├── requirements.txt
   └── README.md
   ```

3. **Déployer sur Streamlit Cloud**
   - Allez sur https://share.streamlit.io/
   - Cliquez sur "New app"
   - Sélectionnez votre repository GitHub
   - Branch: `main`
   - Main file path: `app.py`
   - Cliquez sur "Deploy!"

4. **Attendre le déploiement**
   - La première construction prend 2-5 minutes
   - Votre app sera accessible via une URL comme: `https://votre-app.streamlit.app`

## 📋 Fonctionnalités

- **Carte interactive** avec les établissements et leurs zones de vie
- **Filtres par tranche d'âge** avec rayons personnalisables
- **Upload CSV** pour remplacer les données
- **Édition en direct** des établissements
- **Export CSV** des données modifiées

## 🎨 Tranches d'âge

| Tranche | Rayon par défaut | Couleur |
|---------|------------------|---------|
| Très petits (0-6 ans) | 1 km | Rouge foncé |
| Petits (5-11 ans) | 10 km | Cramoisi |
| Moyens (10-15 ans) | 14.5 km | Orange rouge |
| Grands (14-18 ans) | 25 km | Tomate |
| Jeunes Adultes (17-21 ans) | 30 km | Rose vif |
| Adultes (21+ ans) | 30 km | Rose clair |

## 📁 Format CSV requis

Le fichier CSV doit contenir les colonnes suivantes:
- `title` : Nom de l'établissement
- `lat` : Latitude (nombre)
- `lng` : Longitude (nombre)
- `Très petits (0-6 ans)` : TRUE/FALSE
- `Petits (5-11 ans)` : TRUE/FALSE
- `Moyens (10-15 ans)` : TRUE/FALSE
- `Grands (14-18 ans)` : TRUE/FALSE
- `Jeunes Adultes (17-21 ans)` : TRUE/FALSE
- `Adultes (sup 21 ans)` : TRUE/FALSE

## ⚠️ Notes importantes

- **Données non persistantes** : Les modifications via l'interface ne sont pas sauvegardées entre les sessions. Utilisez le bouton "Télécharger CSV" pour sauvegarder vos changements.
- **Tier gratuit** : Streamlit Community Cloud est gratuit pour les repos publics avec des ressources limitées.

## 🛠️ Développement local

```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
streamlit run app.py
```

## 📝 Licence

© Apprentis d'Auteuil

