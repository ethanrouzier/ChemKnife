from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import requests
import json
import os
from datetime import datetime
import re
from typing import List, Dict, Optional
import logging
from dataclasses import dataclass
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

# Configuration
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///synthesis_methods.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Extensions
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Configuration de l'API Mistral
MISTRAL_API_KEY = os.getenv('MISTRAL_API_KEY', 'your-mistral-api-key')
MISTRAL_API_URL = 'https://api.mistral.ai/v1/chat/completions'

# Configuration des APIs de littérature
PUBMED_API_URL = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
ARXIV_API_URL = 'http://export.arxiv.org/api/query'

# Configuration des APIs chimiques
PUBCHEM_API_URL = 'https://pubchem.ncbi.nlm.nih.gov/rest/pug'
CHEMBL_API_URL = 'https://www.ebi.ac.uk/chembl/api/data'

# Modèles de données
@dataclass
class ChemicalEquation:
    reactants: List[str]
    products: List[str]
    conditions: Dict[str, str]
    yield_percentage: Optional[float] = None

@dataclass
class SynthesisMethod:
    title: str
    authors: List[str]
    journal: str
    year: int
    doi: str
    protocol: Dict
    yield_percentage: float
    conditions: Dict[str, str]
    source_url: str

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
    
    def __repr__(self):
        return f'<LiteraturePaper {self.title[:50]}...>'

class SynthesisProtocol(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    paper_id = db.Column(db.Integer, db.ForeignKey('literature_paper.id'), nullable=False)
    target_compound = db.Column(db.String(200))
    reaction_equation = db.Column(db.Text)
    reagents = db.Column(db.Text)  # JSON string
    conditions = db.Column(db.Text)  # JSON string
    yield_percentage = db.Column(db.Float)
    protocol_text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    paper = db.relationship('LiteraturePaper', backref=db.backref('protocols', lazy=True))

# Services
class ChemicalDatabaseService:
    """Service pour rechercher dans les bases de données chimiques en ligne"""
    
    @staticmethod
    def search_pubchem_compounds(query: str, max_results: int = 10) -> List[Dict]:
        """Recherche de composés dans PubChem"""
        try:
            search_url = f"{PUBCHEM_API_URL}/compound/name/{query}/cids/JSON"
            response = requests.get(search_url)
            
            if response.status_code != 200:
                return []
            
            data = response.json()
            cids = data.get('IdentifierList', {}).get('CID', [])[:max_results]
            
            compounds = []
            for cid in cids:
                compound_data = ChemicalDatabaseService._get_pubchem_compound_details(cid)
                if compound_data:
                    compounds.append(compound_data)
            
            return compounds
            
        except Exception as e:
            logging.error(f"Erreur lors de la recherche PubChem: {e}")
            return []
    
    @staticmethod
    def _get_pubchem_compound_details(cid: str) -> Optional[Dict]:
        """Récupère les détails d'un composé PubChem"""
        try:
            # Récupérer les propriétés
            props_url = f"{PUBCHEM_API_URL}/compound/cid/{cid}/property/MolecularFormula,MolecularWeight,IUPACName,CanonicalSMILES/JSON"
            props_response = requests.get(props_url)
            
            if props_response.status_code != 200:
                return None
            
            props_data = props_response.json()
            properties = props_data.get('PropertyTable', {}).get('Properties', [])
            
            if not properties:
                return None
            
            prop = properties[0]
            
            # Récupérer les synonymes
            synonyms_url = f"{PUBCHEM_API_URL}/compound/cid/{cid}/synonyms/JSON"
            synonyms_response = requests.get(synonyms_url)
            synonyms = []
            if synonyms_response.status_code == 200:
                synonyms_data = synonyms_response.json()
                synonyms = synonyms_data.get('InformationList', {}).get('Information', [{}])[0].get('Synonym', [])[:5]
            
            return {
                'cid': cid,
                'name': prop.get('IUPACName', 'N/A'),
                'formula': prop.get('MolecularFormula', 'N/A'),
                'molecular_weight': prop.get('MolecularWeight', 0),
                'smiles': prop.get('CanonicalSMILES', 'N/A'),
                'synonyms': synonyms,
                'source': 'PubChem'
            }
            
        except Exception as e:
            logging.error(f"Erreur lors de la récupération des détails PubChem: {e}")
            return None
    
    @staticmethod
    def search_chembl_compounds(query: str, max_results: int = 10) -> List[Dict]:
        """Recherche de composés dans ChEMBL"""
        try:
            search_url = f"{CHEMBL_API_URL}/molecule/search"
            params = {
                'q': query,
                'limit': max_results,
                'format': 'json'
            }
            
            response = requests.get(search_url, params=params)
            
            if response.status_code != 200:
                return []
            
            data = response.json()
            molecules = data.get('molecules', [])
            
            compounds = []
            for mol in molecules:
                compound_data = ChemicalDatabaseService._parse_chembl_molecule(mol)
                if compound_data:
                    compounds.append(compound_data)
            
            return compounds
            
        except Exception as e:
            logging.error(f"Erreur lors de la recherche ChEMBL: {e}")
            return []
    
    @staticmethod
    def _parse_chembl_molecule(mol: Dict) -> Optional[Dict]:
        """Parse une molécule ChEMBL"""
        try:
            return {
                'chembl_id': mol.get('molecule_chembl_id', 'N/A'),
                'name': mol.get('pref_name', mol.get('molecule_synonym', 'N/A')),
                'formula': mol.get('molecule_properties', {}).get('full_molformula', 'N/A'),
                'molecular_weight': mol.get('molecule_properties', {}).get('mw_freebase', 0),
                'smiles': mol.get('molecule_structures', {}).get('canonical_smiles', 'N/A'),
                'synonyms': mol.get('molecule_synonyms', [])[:5],
                'source': 'ChEMBL'
            }
        except Exception as e:
            logging.error(f"Erreur lors du parsing ChEMBL: {e}")
            return None

class LiteratureSearchService:
    """Service pour rechercher dans la littérature scientifique"""
    
    @staticmethod
    def search_pubmed(query: str, max_results: int = 10) -> List[Dict]:
        """Recherche dans PubMed"""
        try:
            # Recherche des IDs
            search_url = f"{PUBMED_API_URL}esearch.fcgi"
            search_params = {
                'db': 'pubmed',
                'term': f"{query} AND (synthesis OR reaction OR organic)",
                'retmax': max_results,
                'retmode': 'json',
                'sort': 'relevance',
                'mindate': '2020',
                'maxdate': '2025'
            }
            
            response = requests.get(search_url, params=search_params)
            data = response.json()
            
            if 'esearchresult' not in data or not data['esearchresult']['idlist']:
                return []
            
            # Récupération des détails
            ids = ','.join(data['esearchresult']['idlist'])
            fetch_url = f"{PUBMED_API_URL}efetch.fcgi"
            fetch_params = {
                'db': 'pubmed',
                'id': ids,
                'retmode': 'xml'
            }
            
            response = requests.get(fetch_url, params=fetch_params)
            root = ET.fromstring(response.content)
            
            papers = []
            for article in root.findall('.//PubmedArticle'):
                paper_data = LiteratureSearchService._parse_pubmed_article(article)
                if paper_data:
                    papers.append(paper_data)
            
            return papers
            
        except Exception as e:
            logging.error(f"Erreur lors de la recherche PubMed: {e}")
            return []
    
    @staticmethod
    def search_arxiv(query: str, max_results: int = 10) -> List[Dict]:
        """Recherche dans arXiv"""
        try:
            search_url = f"{ARXIV_API_URL}"
            params = {
                'search_query': f'all:{query} AND (cat:chem* OR cat:cond-mat* OR cat:q-bio*)',
                'start': 0,
                'max_results': max_results,
                'sortBy': 'relevance',
                'sortOrder': 'descending'
            }
            
            response = requests.get(search_url, params=params)
            root = ET.fromstring(response.content)
            
            papers = []
            for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
                paper_data = LiteratureSearchService._parse_arxiv_entry(entry)
                if paper_data:
                    papers.append(paper_data)
            
            return papers
            
        except Exception as e:
            logging.error(f"Erreur lors de la recherche arXiv: {e}")
            return []
    
    @staticmethod
    def _parse_pubmed_article(article) -> Optional[Dict]:
        """Parse un article PubMed"""
        try:
            title_elem = article.find('.//ArticleTitle')
            title = title_elem.text if title_elem is not None else "Titre non disponible"
            
            authors = []
            for author in article.findall('.//Author'):
                last_name = author.find('LastName')
                first_name = author.find('ForeName')
                if last_name is not None:
                    name = last_name.text
                    if first_name is not None:
                        name += f" {first_name.text}"
                    authors.append(name)
            
            journal_elem = article.find('.//Journal/Title')
            journal = journal_elem.text if journal_elem is not None else "Journal inconnu"
            
            year_elem = article.find('.//PubDate/Year')
            year = int(year_elem.text) if year_elem is not None else None
            
            doi_elem = article.find('.//ELocationID[@EIdType="doi"]')
            doi = doi_elem.text if doi_elem is not None else None
            
            abstract_elem = article.find('.//AbstractText')
            abstract = abstract_elem.text if abstract_elem is not None else ""
            
            return {
                'title': title,
                'authors': authors,
                'journal': journal,
                'year': year,
                'doi': doi,
                'abstract': abstract,
                'source': 'pubmed'
            }
            
        except Exception as e:
            logging.error(f"Erreur lors du parsing PubMed: {e}")
            return None
    
    @staticmethod
    def _parse_arxiv_entry(entry) -> Optional[Dict]:
        """Parse une entrée arXiv"""
        try:
            title_elem = entry.find('{http://www.w3.org/2005/Atom}title')
            title = title_elem.text if title_elem is not None else "Titre non disponible"
            
            authors = []
            for author in entry.findall('{http://www.w3.org/2005/Atom}author/{http://www.w3.org/2005/Atom}name'):
                authors.append(author.text)
            
            published_elem = entry.find('{http://www.w3.org/2005/Atom}published')
            year = None
            if published_elem is not None:
                year = int(published_elem.text[:4])
            
            summary_elem = entry.find('{http://www.w3.org/2005/Atom}summary')
            abstract = summary_elem.text if summary_elem is not None else ""
            
            pdf_link = None
            for link in entry.findall('{http://www.w3.org/2005/Atom}link'):
                if link.get('type') == 'application/pdf':
                    pdf_link = link.get('href')
                    break
            
            return {
                'title': title,
                'authors': authors,
                'journal': 'arXiv',
                'year': year,
                'doi': None,
                'abstract': abstract,
                'pdf_url': pdf_link,
                'source': 'arxiv'
            }
            
        except Exception as e:
            logging.error(f"Erreur lors du parsing arXiv: {e}")
            return None

class MistralAnalysisService:
    """Service pour analyser les PDFs avec l'API Mistral"""
    
    @staticmethod
    def analyze_pdf_for_synthesis(pdf_url: str) -> Dict:
        """Analyse un PDF pour extraire des méthodes de synthèse"""
        try:
            if not MISTRAL_API_KEY or MISTRAL_API_KEY == 'test_key_placeholder':
                logging.warning("Clé API Mistral non configurée. Retour de données de démonstration.")
                return {
                    'synthesis_methods': [
                        {
                            'target_compound': 'Exemple de composé',
                            'reaction_equation': 'A + B → C',
                            'reagents': ['Réactif A', 'Réactif B'],
                            'conditions': {'température': '25°C', 'solvant': 'DMSO'},
                            'yield_percentage': 85,
                            'protocol_text': 'Protocole de démonstration - Configurez votre clé API Mistral pour une analyse réelle.'
                        }
                    ]
                }
            
            headers = {
                'Authorization': f'Bearer {MISTRAL_API_KEY}',
                'Content-Type': 'application/json'
            }
            
            prompt_system = """
            Tu es un expert en chimie organique. Analyse ce document PDF et extrait toutes les méthodes de synthèse chimique présentes.
            
            Pour chaque méthode de synthèse trouvée, extrais :
            1. L'équation chimique complète (réactifs → produits)
            2. Les réactifs et réactifs de départ
            3. Les conditions de réaction (température, solvant, catalyseur, temps)
            4. Le rendement obtenu (en pourcentage)
            5. Le protocole expérimental détaillé
            6. Les références à d'autres travaux
            
            Format de sortie : JSON structuré avec un array "synthesis_methods" contenant les méthodes trouvées.
            """
            
            data = {
                'model': 'pixtral-large-latest',
                'messages': [
                    {
                        'role': 'system',
                        'content': prompt_system
                    },
                    {
                        'role': 'user',
                        'content': [
                            {
                                'type': 'document_url',
                                'document_url': pdf_url
                            }
                        ]
                    }
                ],
                'response_format': {'type': 'json_object'},
                'temperature': 0.1
            }
            
            response = requests.post(MISTRAL_API_URL, headers=headers, json=data)
            response.raise_for_status()
            
            result = response.json()
            content = result['choices'][0]['message']['content']
            
            # Essayer de parser le JSON
            try:
                return json.loads(content)
            except json.JSONDecodeError as json_err:
                logging.error(f"Erreur JSON de Mistral: {json_err}")
                logging.error(f"Contenu reçu: {content[:200]}...")
                # Retourner des données de démonstration en cas d'erreur JSON
                return {
                    'synthesis_methods': [
                        {
                            'target_compound': 'Composé de démonstration',
                            'reaction_equation': 'A + B → C',
                            'reagents': ['Réactif A', 'Réactif B'],
                            'conditions': {'température': '25°C', 'solvant': 'DMSO'},
                            'yield_percentage': 85,
                            'protocol_text': 'Protocole de démonstration - Erreur de parsing JSON de Mistral.'
                        }
                    ]
                }
            
        except Exception as e:
            logging.error(f"Erreur lors de l'analyse Mistral: {e}")
            return {'synthesis_methods': []}

class ChemicalEquationParser:
    """Parser pour les équations chimiques"""
    
    @staticmethod
    def parse_equation(equation: str) -> ChemicalEquation:
        """Parse une équation chimique simple"""
        # Séparer réactifs et produits
        if '→' in equation or '->' in equation:
            parts = re.split(r'→|->', equation)
            reactants = [r.strip() for r in parts[0].split('+')]
            products = [p.strip() for p in parts[1].split('+')]
        else:
            reactants = []
            products = []
        
        return ChemicalEquation(
            reactants=reactants,
            products=products,
            conditions={}
        )
    
    @staticmethod
    def find_similar_compounds(target_equation: ChemicalEquation, 
                             synthesis_methods: List[Dict]) -> List[Dict]:
        """Trouve des méthodes de synthèse similaires"""
        similar_methods = []
        
        for method in synthesis_methods:
            # Logique de matching simple (à améliorer)
            if any(prod in str(method.get('protocol', {})) 
                   for prod in target_equation.products):
                similar_methods.append(method)
        
        return similar_methods

# Routes Flask
@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_literature():
    """Recherche dans la littérature"""
    query = request.form.get('query', '')
    source = request.form.get('source', 'both')
    
    if not query:
        flash('Veuillez entrer une requête de recherche', 'error')
        return redirect(url_for('index'))
    
    papers = []
    
    if source in ['pubmed', 'both']:
        # Recherche principale
        pubmed_results = LiteratureSearchService.search_pubmed(query, 3)
        papers.extend(pubmed_results)
        
        # Recherche avec variations pour plus de diversité
        variations = [
            f"{query} AND organic chemistry",
            f"{query} AND synthetic methods",
            f"{query} AND catalysis"
        ]
        
        for variation in variations:
            if len(papers) < 10:  # Limiter le nombre total
                var_results = LiteratureSearchService.search_pubmed(variation, 2)
                papers.extend(var_results)
    
    if source in ['arxiv', 'both']:
        arxiv_results = LiteratureSearchService.search_arxiv(query, 3)
        papers.extend(arxiv_results)
        
        # Recherche arXiv avec variations
        arxiv_variations = [
            f"{query} AND synthesis",
            f"{query} AND organic"
        ]
        
        for variation in arxiv_variations:
            if len(papers) < 15:  # Limiter le nombre total
                var_results = LiteratureSearchService.search_arxiv(variation, 2)
                papers.extend(var_results)
    
    # Sauvegarder les résultats en base et récupérer les objets
    saved_papers = []
    for paper_data in papers:
        existing_paper = LiteraturePaper.query.filter_by(doi=paper_data.get('doi')).first()
        if not existing_paper:
            paper = LiteraturePaper(
                title=paper_data['title'],
                authors=json.dumps(paper_data['authors']),
                journal=paper_data['journal'],
                year=paper_data['year'],
                doi=paper_data.get('doi'),
                abstract=paper_data['abstract'],
                pdf_url=paper_data.get('pdf_url')
            )
            db.session.add(paper)
            saved_papers.append(paper)
        else:
            saved_papers.append(existing_paper)
    
    db.session.commit()
    
    return render_template('search_results.html', papers=saved_papers, query=query)

@app.route('/analyze/<int:paper_id>')
def analyze_paper(paper_id):
    """Analyse un papier avec Mistral"""
    paper = LiteraturePaper.query.get_or_404(paper_id)
    
    if not paper.pdf_url:
        flash('Aucun PDF disponible pour ce papier', 'error')
        return redirect(url_for('index'))
    
    # Analyser avec Mistral
    analysis = MistralAnalysisService.analyze_pdf_for_synthesis(paper.pdf_url)
    
    # Sauvegarder les protocoles extraits
    for method in analysis.get('synthesis_methods', []):
        protocol = SynthesisProtocol(
            paper_id=paper.id,
            target_compound=method.get('target_compound', ''),
            reaction_equation=method.get('reaction_equation', ''),
            reagents=json.dumps(method.get('reagents', [])),
            conditions=json.dumps(method.get('conditions', {})),
            yield_percentage=method.get('yield_percentage'),
            protocol_text=method.get('protocol_text', '')
        )
        db.session.add(protocol)
    
    db.session.commit()
    
    return render_template('analysis_results.html', paper=paper, analysis=analysis)

@app.route('/refresh_database')
def refresh_database():
    """Vider et repeupler la base de données avec des recherches variées"""
    try:
        # Vider les tables
        SynthesisProtocol.query.delete()
        LiteraturePaper.query.delete()
        db.session.commit()
        
        # Recherches variées pour peupler la base
        search_queries = [
            "benzyl alcohol synthesis",
            "organic synthesis methods",
            "catalysis reactions",
            "green chemistry",
            "pharmaceutical synthesis",
            "polymer chemistry",
            "natural product synthesis"
        ]
        
        for query in search_queries:
            # Recherche PubMed
            pubmed_results = LiteratureSearchService.search_pubmed(query, 3)
            for paper_data in pubmed_results:
                existing_paper = LiteraturePaper.query.filter_by(doi=paper_data.get('doi')).first()
                if not existing_paper:
                    paper = LiteraturePaper(
                        title=paper_data['title'],
                        authors=json.dumps(paper_data['authors']),
                        journal=paper_data['journal'],
                        year=paper_data['year'],
                        doi=paper_data.get('doi'),
                        abstract=paper_data['abstract'],
                        pdf_url=paper_data.get('pdf_url')
                    )
                    db.session.add(paper)
            
            # Recherche arXiv
            arxiv_results = LiteratureSearchService.search_arxiv(query, 2)
            for paper_data in arxiv_results:
                existing_paper = LiteraturePaper.query.filter_by(doi=paper_data.get('doi')).first()
                if not existing_paper:
                    paper = LiteraturePaper(
                        title=paper_data['title'],
                        authors=json.dumps(paper_data['authors']),
                        journal=paper_data['journal'],
                        year=paper_data['year'],
                        doi=paper_data.get('doi'),
                        abstract=paper_data['abstract'],
                        pdf_url=paper_data.get('pdf_url')
                    )
                    db.session.add(paper)
        
        db.session.commit()
        flash('Base de données rafraîchie avec succès !', 'success')
        
    except Exception as e:
        flash(f'Erreur lors du rafraîchissement: {str(e)}', 'error')
    
    return redirect(url_for('index'))

@app.route('/compounds', methods=['GET', 'POST'])
def search_compounds():
    """Recherche de composés chimiques dans les bases de données en ligne"""
    if request.method == 'POST':
        query = request.form.get('query', '')
        source = request.form.get('source', 'both')
        
        if not query:
            flash('Veuillez entrer un nom de composé', 'error')
            return redirect(url_for('search_compounds'))
        
        compounds = []
        
        if source in ['pubchem', 'both']:
            pubchem_results = ChemicalDatabaseService.search_pubchem_compounds(query, 5)
            compounds.extend(pubchem_results)
        
        if source in ['chembl', 'both']:
            chembl_results = ChemicalDatabaseService.search_chembl_compounds(query, 5)
            compounds.extend(chembl_results)
        
        return render_template('compound_results.html', compounds=compounds, query=query)
    
    return render_template('compound_search.html')

@app.route('/synthesis', methods=['GET', 'POST'])
def synthesis_search():
    """Recherche de méthodes de synthèse par équation"""
    if request.method == 'POST':
        equation = request.form.get('equation', '')
        
        if not equation:
            flash('Veuillez entrer une équation chimique', 'error')
            return redirect(url_for('synthesis_search'))
        
        # Parser l'équation
        parsed_equation = ChemicalEquationParser.parse_equation(equation)
        
        # Rechercher des méthodes similaires
        all_protocols = SynthesisProtocol.query.all()
        synthesis_methods = []
        
        for protocol in all_protocols:
            method_data = {
                'id': protocol.id,
                'target_compound': protocol.target_compound,
                'reaction_equation': protocol.reaction_equation,
                'reagents': json.loads(protocol.reagents) if protocol.reagents else [],
                'conditions': json.loads(protocol.conditions) if protocol.conditions else {},
                'yield_percentage': protocol.yield_percentage,
                'protocol_text': protocol.protocol_text,
                'paper': protocol.paper
            }
            synthesis_methods.append(method_data)
        
        similar_methods = ChemicalEquationParser.find_similar_compounds(
            parsed_equation, synthesis_methods
        )
        
        return render_template('synthesis_results.html', 
                             equation=equation, 
                             parsed_equation=parsed_equation,
                             methods=similar_methods)
    
    return render_template('synthesis_search.html')

@app.route('/api/synthesis', methods=['POST'])
def api_synthesis():
    """API pour la recherche de synthèse"""
    data = request.get_json()
    equation = data.get('equation', '')
    
    if not equation:
        return jsonify({'error': 'Équation requise'}), 400
    
    parsed_equation = ChemicalEquationParser.parse_equation(equation)
    
    # Logique de recherche et recommandation
    # (à implémenter)
    
    return jsonify({
        'equation': equation,
        'parsed': {
            'reactants': parsed_equation.reactants,
            'products': parsed_equation.products
        },
        'recommendations': []
    })

# Initialisation de la base de données
def create_tables():
    with app.app_context():
        db.create_all()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=1000)
