# 👨‍💻 Guide du Développeur - Chemical Synthesis AI

Ce guide explique comment contribuer au développement de l'application Chemical Synthesis AI.

## 🏗️ Architecture du Projet

### Structure des Fichiers

```
chemical_synthesis_app/
├── app.py                 # Application Flask principale
├── config.py             # Configuration de l'application
├── run.py                # Script de démarrage
├── demo_data.py          # Données de démonstration
├── test_app.py           # Tests de l'application
├── deploy.sh             # Script de déploiement
├── requirements.txt      # Dépendances Python
├── Dockerfile            # Configuration Docker
├── docker-compose.yml    # Orchestration Docker
├── Procfile              # Configuration Heroku
├── README.md             # Documentation utilisateur
├── DEVELOPER.md          # Ce fichier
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

### Architecture Logicielle

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   External APIs │
│   (HTML/CSS/JS) │◄──►│   (Flask)       │◄──►│   (Mistral,     │
│                 │    │                 │    │    PubMed,      │
│   - Bootstrap   │    │   - Routes      │    │    arXiv)       │
│   - JavaScript  │    │   - Services    │    │                 │
│   - Templates   │    │   - Models      │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   Database      │
                       │   (SQLite)      │
                       │                 │
                       │   - Papers      │
                       │   - Protocols   │
                       └─────────────────┘
```

## 🔧 Services et Composants

### 1. LiteratureSearchService

**Responsabilité** : Recherche dans les bases de données scientifiques

**Méthodes principales** :
- `search_pubmed(query, max_results)` : Recherche dans PubMed
- `search_arxiv(query, max_results)` : Recherche dans arXiv
- `_parse_pubmed_article(article)` : Parse un article PubMed
- `_parse_arxiv_entry(entry)` : Parse une entrée arXiv

**Utilisation** :
```python
from app import LiteratureSearchService

# Recherche dans PubMed
papers = LiteratureSearchService.search_pubmed("benzyl alcohol synthesis", 10)

# Recherche dans arXiv
papers = LiteratureSearchService.search_arxiv("organic synthesis", 5)
```

### 2. MistralAnalysisService

**Responsabilité** : Analyse des PDFs avec l'API Mistral

**Méthodes principales** :
- `analyze_pdf_for_synthesis(pdf_url)` : Analyse un PDF pour extraire des méthodes de synthèse

**Utilisation** :
```python
from app import MistralAnalysisService

# Analyser un PDF
analysis = MistralAnalysisService.analyze_pdf_for_synthesis("https://example.com/paper.pdf")
methods = analysis.get('synthesis_methods', [])
```

### 3. ChemicalEquationParser

**Responsabilité** : Parsing et matching des équations chimiques

**Méthodes principales** :
- `parse_equation(equation)` : Parse une équation chimique
- `find_similar_compounds(target_equation, synthesis_methods)` : Trouve des méthodes similaires

**Utilisation** :
```python
from app import ChemicalEquationParser

# Parser une équation
equation = ChemicalEquationParser.parse_equation("R-Br + Mg → R-MgBr")

# Trouver des méthodes similaires
similar = ChemicalEquationParser.find_similar_compounds(equation, methods)
```

## 🗄️ Modèles de Données

### LiteraturePaper

Représente un article scientifique.

```python
class LiteraturePaper(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(500), nullable=False)
    authors = db.Column(db.Text)  # JSON string
    journal = db.Column(db.String(200))
    year = db.Column(db.Integer)
    doi = db.Column(db.String(100), unique=True)
    abstract = db.Column(db.Text)
    pdf_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

### SynthesisProtocol

Représente un protocole de synthèse extrait.

```python
class SynthesisProtocol(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    paper_id = db.Column(db.Integer, db.ForeignKey('literature_paper.id'))
    target_compound = db.Column(db.String(200))
    reaction_equation = db.Column(db.Text)
    reagents = db.Column(db.Text)  # JSON string
    conditions = db.Column(db.Text)  # JSON string
    yield_percentage = db.Column(db.Float)
    protocol_text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

## 🛠️ Développement

### Configuration de l'Environnement

1. **Cloner le projet**
```bash
git clone <repository-url>
cd chemical_synthesis_app
```

2. **Créer un environnement virtuel**
```bash
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer l'environnement**
```bash
cp env.example .env
# Éditer .env avec vos clés API
```

5. **Initialiser la base de données**
```bash
python demo_data.py
```

6. **Démarrer l'application**
```bash
python run.py
```

### Tests

**Lancer tous les tests** :
```bash
python test_app.py
```

**Tests individuels** :
```python
# Test de la base de données
from app import app, db, LiteraturePaper
with app.app_context():
    papers = LiteraturePaper.query.all()
    print(f"Nombre de papiers: {len(papers)}")
```

### Ajout de Nouvelles Fonctionnalités

#### 1. Nouvelle Source de Littérature

```python
class NewLiteratureService:
    @staticmethod
    def search_new_source(query, max_results=10):
        # Implémentation de la recherche
        pass
    
    @staticmethod
    def _parse_new_source_entry(entry):
        # Parsing des résultats
        pass
```

#### 2. Nouveau Parser d'Équation

```python
class AdvancedChemicalParser:
    @staticmethod
    def parse_complex_equation(equation):
        # Parsing avancé avec RDKit
        pass
    
    @staticmethod
    def calculate_similarity(equation1, equation2):
        # Calcul de similarité moléculaire
        pass
```

#### 3. Nouvelle Route API

```python
@app.route('/api/new-endpoint', methods=['POST'])
def new_endpoint():
    data = request.get_json()
    # Traitement des données
    return jsonify({'result': 'success'})
```

### Débogage

#### Logs de l'Application

```python
import logging

# Configurer les logs
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Utiliser dans le code
logger.debug("Message de débogage")
logger.info("Information")
logger.warning("Avertissement")
logger.error("Erreur")
```

#### Débogage de la Base de Données

```python
from app import app, db, LiteraturePaper

with app.app_context():
    # Lister tous les papiers
    papers = LiteraturePaper.query.all()
    for paper in papers:
        print(f"ID: {paper.id}, Titre: {paper.title}")
    
    # Recherche spécifique
    paper = LiteraturePaper.query.filter_by(doi="10.1021/jo123456789").first()
    if paper:
        print(f"Trouvé: {paper.title}")
```

## 🚀 Déploiement

### Déploiement Local

```bash
./deploy.sh
```

### Déploiement avec Docker

```bash
# Construire l'image
docker build -t chemical-synthesis-ai .

# Lancer le conteneur
docker run -p 5000:5000 -e MISTRAL_API_KEY=your_key chemical-synthesis-ai
```

### Déploiement avec Docker Compose

```bash
# Lancer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter les services
docker-compose down
```

### Déploiement sur Heroku

1. **Créer une application Heroku**
```bash
heroku create chemical-synthesis-ai
```

2. **Configurer les variables d'environnement**
```bash
heroku config:set MISTRAL_API_KEY=your_key
heroku config:set SECRET_KEY=your_secret_key
```

3. **Déployer**
```bash
git push heroku main
```

## 🔍 Monitoring et Maintenance

### Métriques Importantes

- **Nombre de papiers analysés** : `LiteraturePaper.query.count()`
- **Nombre de protocoles extraits** : `SynthesisProtocol.query.count()`
- **Taux de succès de l'API Mistral** : Logs des erreurs
- **Temps de réponse des APIs** : Monitoring des requêtes

### Maintenance de la Base de Données

```python
# Nettoyer les doublons
from app import app, db, LiteraturePaper

with app.app_context():
    # Supprimer les papiers sans DOI
    LiteraturePaper.query.filter_by(doi=None).delete()
    db.session.commit()
    
    # Supprimer les protocoles orphelins
    protocols = SynthesisProtocol.query.filter(
        ~SynthesisProtocol.paper_id.in_(
            db.session.query(LiteraturePaper.id)
        )
    ).delete()
    db.session.commit()
```

## 🤝 Contribution

### Workflow de Contribution

1. **Fork le projet**
2. **Créer une branche feature** : `git checkout -b feature/amazing-feature`
3. **Faire des commits** : `git commit -m 'Add amazing feature'`
4. **Push la branche** : `git push origin feature/amazing-feature`
5. **Ouvrir une Pull Request**

### Standards de Code

- **Python** : PEP 8
- **JavaScript** : ESLint
- **HTML/CSS** : Validation W3C
- **Commits** : Messages descriptifs en français

### Tests Requis

- [ ] Tests unitaires pour les services
- [ ] Tests d'intégration pour les APIs
- [ ] Tests de l'interface utilisateur
- [ ] Tests de performance

## 📚 Ressources

### Documentation Externe

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Mistral AI API](https://docs.mistral.ai/)
- [PubMed API](https://www.ncbi.nlm.nih.gov/books/NBK25501/)
- [arXiv API](https://arxiv.org/help/api)

### Outils de Développement

- **IDE** : VS Code, PyCharm
- **Base de données** : DB Browser for SQLite
- **API Testing** : Postman, curl
- **Version Control** : Git, GitHub

---

**Happy Coding! 🧪✨**
