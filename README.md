# 🧪 Chemical Synthesis AI

Un système intelligent de recherche de méthodes de synthèse chimique basé sur l'analyse automatique de la littérature scientifique avec l'API Mistral.

## ✨ Fonctionnalités

- **🔍 Recherche dans la littérature** : Explorez PubMed et arXiv pour trouver des articles pertinents
- **🤖 Analyse IA** : L'API Mistral analyse automatiquement les PDFs pour extraire les protocoles de synthèse
- **⚗️ Recherche par équation** : Trouvez des méthodes de synthèse en entrant une équation chimique
- **📊 Recommandations intelligentes** : Obtenez des suggestions basées sur votre équation cible
- **💾 Base de données** : Stockage des méthodes extraites pour des recherches futures
- **🎨 Interface moderne** : Design responsive et intuitif

## 🚀 Installation

### Prérequis

- Python 3.8+
- Clé API Mistral

### Installation

1. **Cloner le projet**
```bash
git clone <repository-url>
cd chemical_synthesis_app
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configuration**
```bash
# Créer un fichier .env
echo "MISTRAL_API_KEY=your_mistral_api_key_here" > .env
```

5. **Initialiser la base de données**
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

6. **Lancer l'application**
```bash
python app.py
```

L'application sera accessible sur `http://localhost:5000`

## 🔧 Configuration

### Variables d'environnement

Créez un fichier `.env` à la racine du projet :

```env
MISTRAL_API_KEY=your_mistral_api_key_here
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
```

### Base de données

L'application utilise SQLite par défaut. Pour utiliser PostgreSQL ou MySQL :

```python
# Dans app.py
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/dbname'
```

## 📖 Utilisation

### 1. Recherche dans la littérature

1. Accédez à la page d'accueil
2. Entrez votre requête de recherche (ex: "benzyl alcohol synthesis")
3. Sélectionnez les sources (PubMed, arXiv, ou les deux)
4. Cliquez sur "Rechercher"

### 2. Analyse avec l'IA

1. Après une recherche, cliquez sur "Analyser avec IA" pour un article
2. L'IA Mistral analysera le PDF et extraira les méthodes de synthèse
3. Les protocoles seront sauvegardés dans la base de données

### 3. Recherche par équation

1. Allez dans "Recherche de Synthèse"
2. Entrez une équation chimique (ex: "R-Br + Mg → R-MgBr")
3. Le système trouvera des méthodes similaires dans la base de données

## 🏗️ Architecture

### Structure du projet

```
chemical_synthesis_app/
├── app.py                 # Application Flask principale
├── requirements.txt       # Dépendances Python
├── README.md             # Documentation
├── templates/            # Templates HTML
│   ├── base.html
│   ├── index.html
│   ├── search_results.html
│   ├── analysis_results.html
│   ├── synthesis_search.html
│   └── synthesis_results.html
├── static/               # Fichiers statiques
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── instance/             # Base de données SQLite
    └── synthesis_methods.db
```

### Services

- **LiteratureSearchService** : Recherche dans PubMed et arXiv
- **MistralAnalysisService** : Analyse des PDFs avec l'API Mistral
- **ChemicalEquationParser** : Parsing et matching des équations chimiques

### Modèles de données

- **LiteraturePaper** : Articles scientifiques
- **SynthesisProtocol** : Protocoles de synthèse extraits

## 🔌 APIs Intégrées

### PubMed API
- Recherche d'articles scientifiques
- Extraction des métadonnées
- Accès aux abstracts

### arXiv API
- Recherche dans les prépublications
- Accès aux PDFs
- Métadonnées des articles

### Mistral API
- Analyse de documents PDF
- Extraction de protocoles de synthèse
- Compréhension des équations chimiques

## 🎨 Interface Utilisateur

### Technologies frontend

- **Bootstrap 5** : Framework CSS
- **Font Awesome** : Icônes
- **JavaScript vanilla** : Interactivité
- **CSS personnalisé** : Design moderne

### Fonctionnalités UI

- Design responsive
- Animations fluides
- Validation en temps réel
- Notifications toast
- Copie en un clic
- Suggestions de recherche

## 🚀 Déploiement

### Heroku

1. Créer un `Procfile` :
```
web: gunicorn app:app
```

2. Déployer :
```bash
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### Docker

1. Créer un `Dockerfile` :
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
```

2. Construire et lancer :
```bash
docker build -t chemical-synthesis-ai .
docker run -p 5000:5000 chemical-synthesis-ai
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🙏 Remerciements

- **Mistral AI** pour l'API d'analyse de documents
- **PubMed** et **arXiv** pour l'accès à la littérature scientifique
- **Bootstrap** pour le framework CSS
- **Flask** pour le framework web

## 📞 Support

Pour toute question ou problème, ouvrez une issue sur GitHub ou contactez-nous.

---

**Développé avec ❤️ pour la communauté chimique**
