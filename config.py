"""
Configuration pour Chemical Synthesis AI
"""

import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

class Config:
    """Configuration de base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///synthesis_methods.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuration Mistral
    MISTRAL_API_KEY = os.environ.get('MISTRAL_API_KEY')
    MISTRAL_API_URL = 'https://api.mistral.ai/v1/chat/completions'
    
    # Configuration des APIs de littérature
    PUBMED_API_URL = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
    ARXIV_API_URL = 'http://export.arxiv.org/api/query'
    
    # Configuration de l'application
    DEBUG = os.environ.get('FLASK_ENV') == 'development'
    HOST = os.environ.get('HOST') or '0.0.0.0'
    PORT = int(os.environ.get('PORT') or 5000)

class DevelopmentConfig(Config):
    """Configuration pour le développement"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///synthesis_methods_dev.db'

class ProductionConfig(Config):
    """Configuration pour la production"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///synthesis_methods.db'

class TestingConfig(Config):
    """Configuration pour les tests"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

# Dictionnaire des configurations
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
