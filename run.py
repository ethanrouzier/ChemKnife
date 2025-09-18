#!/usr/bin/env python3
"""
Script de démarrage pour Chemical Synthesis AI
"""

import os
import sys
from app import app, db

def create_tables():
    """Créer les tables de la base de données"""
    with app.app_context():
        db.create_all()
        print("✅ Tables de base de données créées avec succès")

def check_environment():
    """Vérifier la configuration de l'environnement"""
    print("🔍 Vérification de l'environnement...")
    
    # Vérifier la clé API Mistral
    mistral_key = os.getenv('MISTRAL_API_KEY')
    if not mistral_key or mistral_key == 'your-mistral-api-key':
        print("⚠️  ATTENTION: Clé API Mistral non configurée")
        print("   Définissez MISTRAL_API_KEY dans votre fichier .env")
        print("   L'analyse des PDFs ne fonctionnera pas sans cette clé")
    else:
        print("✅ Clé API Mistral configurée")
    
    # Vérifier les dépendances
    try:
        import flask
        import requests
        import bs4
        print("✅ Toutes les dépendances sont installées")
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("   Exécutez: pip install -r requirements.txt")
        return False
    
    return True

def main():
    """Fonction principale"""
    print("🧪 Chemical Synthesis AI - Démarrage")
    print("=" * 50)
    
    # Vérifier l'environnement
    if not check_environment():
        sys.exit(1)
    
    # Créer les tables
    create_tables()
    
    # Démarrer l'application
    print("\n🚀 Démarrage de l'application...")
    print("   URL: http://localhost:5000")
    print("   Appuyez sur Ctrl+C pour arrêter")
    print("=" * 50)
    
    try:
        app.run(
            debug=True,
            host='0.0.0.0',
            port=5000,
            use_reloader=True
        )
    except KeyboardInterrupt:
        print("\n👋 Arrêt de l'application")
    except Exception as e:
        print(f"\n❌ Erreur lors du démarrage: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
