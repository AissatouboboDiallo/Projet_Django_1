# Copilot Instructions for AstouShop Django Project

## Architecture Overview
- **Django project** with modular apps: `Accounts`, `Dashboard`, `Shop`.
- **App boundaries**:
  - `Accounts`: gestion des utilisateurs, authentification, formulaires personnalisés.
  - `Dashboard`: vues et modèles pour l'administration, gestion des adresses.
  - `Shop`: gestion des produits, catégories, collections, images, services, context processors.
- **Configuration centrale** dans `config/settings.py` et `config/urls.py`.
- **Données**: base SQLite (`astouShop.db`), fichiers JSON dans `databases/` pour les produits.
- **Médias**: stockés dans `media/` (images produits, sliders, etc.), statiques dans `static/` et `staticfiles/`.

## Développement & Workflows
- **Démarrage serveur**: `python manage.py runserver` depuis la racine du projet.
- **Migrations**: `python manage.py makemigrations` puis `python manage.py migrate`.
- **Tests**: chaque app a un fichier `tests.py` (ex: `Dashboard/tests.py`).
- **Débogage**: point d'entrée `manage.py`, breakpoints possibles dans les vues (ex: `Dashboard/views/dashboard_view.py`).

## Conventions & Patterns
- **Organisation**: chaque app a ses propres sous-dossiers pour `models/`, `views/`, `forms/`, `migrations/`.
- **Import des vues**: souvent importées comme modules (ex: `from Dashboard.views import dashboard_view`).
- **Routage**: chaque app a son propre `urls.py`, inclus dans `config/urls.py`.
- **Formulaires personnalisés**: dans `Accounts/forms/`.
- **Modèles**: un fichier par modèle dans `models/` (ex: `Shop/models/Category.py`).
- **Templates**: stockés dans `Shop/templates/` (structure à explorer si besoin).

## Intégrations & Dépendances
- **CKEditor**: présent dans `staticfiles/ckeditor/` (pour l'édition riche dans l'admin ou le front).
- **Aucune convention d'agent AI ou de règles spécifiques trouvée** dans le code source.

## Exemples de patterns
- Pour ajouter une vue dans `Dashboard` :
  - Créer la fonction dans `Dashboard/views/dashboard_view.py`.
  - Ajouter la route dans `Dashboard/urls.py`.
- Pour un nouveau modèle produit :
  - Créer le fichier dans `Shop/models/`.
  - Ajouter l'import dans `Shop/models/__init__.py`.
  - Migrer la base.

## Fichiers clés à consulter
- `config/settings.py`, `config/urls.py`
- `Accounts/forms/`, `Shop/models/`, `Dashboard/views/`
- `media/`, `databases/products.json`

---

Pour toute règle ou workflow spécifique, documentez ici. Pour toute question, consultez les fichiers de configuration ou les conventions d'apps Django standards.
