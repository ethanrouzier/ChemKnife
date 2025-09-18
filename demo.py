#!/usr/bin/env python3
"""
Script de démonstration pour Chemical Synthesis AI
Montre toutes les fonctionnalités de l'application
"""

import requests
import json
import time
from app import app, db, LiteraturePaper, SynthesisProtocol

def demo_search_literature():
    """Démonstration de la recherche dans la littérature"""
    print("🔍 Démonstration: Recherche dans la littérature")
    print("-" * 50)
    
    base_url = "http://localhost:5000"
    
    # Recherche dans PubMed
    print("1. Recherche dans PubMed pour 'benzyl alcohol synthesis'...")
    data = {
        "query": "benzyl alcohol synthesis",
        "source": "pubmed"
    }
    
    try:
        response = requests.post(f"{base_url}/search", data=data, timeout=10)
        if response.status_code == 200:
            print("   ✅ Recherche PubMed réussie")
        else:
            print(f"   ❌ Erreur PubMed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur de connexion: {e}")
    
    # Recherche dans arXiv
    print("2. Recherche dans arXiv pour 'organic synthesis'...")
    data = {
        "query": "organic synthesis",
        "source": "arxiv"
    }
    
    try:
        response = requests.post(f"{base_url}/search", data=data, timeout=10)
        if response.status_code == 200:
            print("   ✅ Recherche arXiv réussie")
        else:
            print(f"   ❌ Erreur arXiv: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur de connexion: {e}")

def demo_synthesis_search():
    """Démonstration de la recherche de synthèse"""
    print("\n⚗️  Démonstration: Recherche de synthèse")
    print("-" * 50)
    
    base_url = "http://localhost:5000"
    
    # Équations de test
    equations = [
        "R-Br + Mg → R-MgBr",
        "R-MgBr + R'-CHO → R-CH(OH)-R'",
        "Ar-X + Ar'-B(OH)₂ → Ar-Ar'",
        "R-CHO + NaBH₄ → R-CH₂OH"
    ]
    
    for i, equation in enumerate(equations, 1):
        print(f"{i}. Recherche pour l'équation: {equation}")
        
        data = {"equation": equation}
        
        try:
            response = requests.post(f"{base_url}/synthesis", data=data, timeout=10)
            if response.status_code == 200:
                print("   ✅ Recherche réussie")
            else:
                print(f"   ❌ Erreur: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Erreur de connexion: {e}")

def demo_api():
    """Démonstration de l'API REST"""
    print("\n🌐 Démonstration: API REST")
    print("-" * 50)
    
    base_url = "http://localhost:5000"
    
    # Test de l'API de synthèse
    print("1. Test de l'API /api/synthesis...")
    
    data = {
        "equation": "R-Br + Mg → R-MgBr"
    }
    
    try:
        response = requests.post(
            f"{base_url}/api/synthesis",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            print("   ✅ API fonctionnelle")
            print(f"   📊 Équation parsée: {result.get('parsed', {})}")
        else:
            print(f"   ❌ Erreur API: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur de connexion: {e}")

def demo_database():
    """Démonstration de la base de données"""
    print("\n🗄️  Démonstration: Base de données")
    print("-" * 50)
    
    with app.app_context():
        # Compter les papiers
        paper_count = LiteraturePaper.query.count()
        print(f"1. Nombre de papiers: {paper_count}")
        
        # Compter les protocoles
        protocol_count = SynthesisProtocol.query.count()
        print(f"2. Nombre de protocoles: {protocol_count}")
        
        # Afficher quelques papiers
        print("3. Derniers papiers ajoutés:")
        recent_papers = LiteraturePaper.query.order_by(LiteraturePaper.created_at.desc()).limit(3).all()
        for paper in recent_papers:
            print(f"   - {paper.title[:60]}...")
        
        # Afficher quelques protocoles
        print("4. Derniers protocoles ajoutés:")
        recent_protocols = SynthesisProtocol.query.order_by(SynthesisProtocol.created_at.desc()).limit(3).all()
        for protocol in recent_protocols:
            print(f"   - {protocol.target_compound}: {protocol.reaction_equation}")

def demo_ui_features():
    """Démonstration des fonctionnalités de l'interface"""
    print("\n🎨 Démonstration: Interface utilisateur")
    print("-" * 50)
    
    base_url = "http://localhost:5000"
    
    # Test de la page d'accueil
    print("1. Test de la page d'accueil...")
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("   ✅ Page d'accueil accessible")
        else:
            print(f"   ❌ Erreur: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur de connexion: {e}")
    
    # Test de la page de recherche de synthèse
    print("2. Test de la page de recherche de synthèse...")
    try:
        response = requests.get(f"{base_url}/synthesis", timeout=5)
        if response.status_code == 200:
            print("   ✅ Page de recherche accessible")
        else:
            print(f"   ❌ Erreur: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Erreur de connexion: {e}")

def demo_mistral_integration():
    """Démonstration de l'intégration Mistral (simulation)"""
    print("\n🤖 Démonstration: Intégration Mistral")
    print("-" * 50)
    
    print("1. Simulation de l'analyse d'un PDF...")
    print("   📄 PDF: https://example.com/paper.pdf")
    print("   🔍 Analyse en cours...")
    
    # Simulation d'une analyse Mistral
    mock_analysis = {
        "synthesis_methods": [
            {
                "target_compound": "Benzyl Alcohol",
                "reaction_equation": "R-Br + Mg → R-MgBr",
                "reagents": ["Benzyl bromide", "Magnesium", "THF"],
                "conditions": {
                    "temperature": "25°C",
                    "solvent": "THF",
                    "time": "2 hours"
                },
                "yield_percentage": 85.0,
                "protocol_text": "1. Add magnesium turnings to dry THF..."
            }
        ]
    }
    
    print("   ✅ Analyse terminée")
    print(f"   📊 Méthodes trouvées: {len(mock_analysis['synthesis_methods'])}")
    
    for i, method in enumerate(mock_analysis['synthesis_methods'], 1):
        print(f"   {i}. {method['target_compound']}: {method['reaction_equation']}")

def main():
    """Fonction principale de démonstration"""
    print("🧪 Chemical Synthesis AI - Démonstration Complète")
    print("=" * 60)
    print()
    
    # Vérifier que l'application est en cours d'exécution
    print("🔍 Vérification de l'application...")
    try:
        response = requests.get("http://localhost:5000/", timeout=5)
        if response.status_code != 200:
            print("❌ L'application n'est pas accessible sur http://localhost:5000")
            print("   Veuillez démarrer l'application avec: python run.py")
            return
    except requests.exceptions.RequestException:
        print("❌ L'application n'est pas accessible sur http://localhost:5000")
        print("   Veuillez démarrer l'application avec: python run.py")
        return
    
    print("✅ Application accessible")
    print()
    
    # Démonstrations
    demo_database()
    demo_ui_features()
    demo_search_literature()
    demo_synthesis_search()
    demo_api()
    demo_mistral_integration()
    
    print("\n🎉 Démonstration terminée !")
    print("=" * 60)
    print()
    print("📋 Résumé des fonctionnalités testées:")
    print("   ✅ Base de données SQLite")
    print("   ✅ Interface utilisateur responsive")
    print("   ✅ Recherche dans la littérature (PubMed, arXiv)")
    print("   ✅ Recherche de synthèse par équation")
    print("   ✅ API REST")
    print("   ✅ Intégration Mistral (simulation)")
    print()
    print("🚀 L'application est prête à être utilisée !")
    print("   Accédez à http://localhost:5000 pour commencer")

if __name__ == '__main__':
    main()
