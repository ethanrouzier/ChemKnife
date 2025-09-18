#!/usr/bin/env python3
"""
Script de test pour Chemical Synthesis AI
"""

import requests
import json
import time
import sys
from app import app, db, LiteraturePaper, SynthesisProtocol

def test_database():
    """Tester la base de données"""
    print("🗄️  Test de la base de données...")
    
    with app.app_context():
        # Compter les papiers
        paper_count = LiteraturePaper.query.count()
        print(f"   📚 {paper_count} papiers dans la base de données")
        
        # Compter les protocoles
        protocol_count = SynthesisProtocol.query.count()
        print(f"   ⚗️  {protocol_count} protocoles de synthèse dans la base de données")
        
        if paper_count > 0 and protocol_count > 0:
            print("   ✅ Base de données fonctionnelle")
            return True
        else:
            print("   ❌ Base de données vide ou corrompue")
            return False

def test_api_endpoints():
    """Tester les endpoints de l'API"""
    print("\n🌐 Test des endpoints API...")
    
    base_url = "http://localhost:5000"
    
    # Test de la page d'accueil
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("   ✅ Page d'accueil accessible")
        else:
            print(f"   ❌ Page d'accueil: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Page d'accueil inaccessible: {e}")
        return False
    
    # Test de la page de recherche de synthèse
    try:
        response = requests.get(f"{base_url}/synthesis", timeout=5)
        if response.status_code == 200:
            print("   ✅ Page de recherche de synthèse accessible")
        else:
            print(f"   ❌ Page de recherche de synthèse: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Page de recherche de synthèse inaccessible: {e}")
        return False
    
    # Test de l'API de synthèse
    try:
        data = {"equation": "R-Br + Mg → R-MgBr"}
        response = requests.post(f"{base_url}/api/synthesis", 
                               json=data, 
                               headers={"Content-Type": "application/json"},
                               timeout=5)
        if response.status_code == 200:
            result = response.json()
            if "equation" in result and "parsed" in result:
                print("   ✅ API de synthèse fonctionnelle")
            else:
                print("   ❌ API de synthèse: réponse invalide")
                return False
        else:
            print(f"   ❌ API de synthèse: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ API de synthèse inaccessible: {e}")
        return False
    
    return True

def test_search_functionality():
    """Tester la fonctionnalité de recherche"""
    print("\n🔍 Test de la fonctionnalité de recherche...")
    
    base_url = "http://localhost:5000"
    
    # Test de recherche dans la littérature
    try:
        data = {
            "query": "benzyl alcohol synthesis",
            "source": "both"
        }
        response = requests.post(f"{base_url}/search", 
                               data=data, 
                               timeout=10)
        if response.status_code == 200:
            print("   ✅ Recherche dans la littérature fonctionnelle")
        else:
            print(f"   ❌ Recherche dans la littérature: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Recherche dans la littérature inaccessible: {e}")
        return False
    
    return True

def test_synthesis_search():
    """Tester la recherche de synthèse"""
    print("\n⚗️  Test de la recherche de synthèse...")
    
    base_url = "http://localhost:5000"
    
    # Test de recherche par équation
    try:
        data = {
            "equation": "R-Br + Mg → R-MgBr"
        }
        response = requests.post(f"{base_url}/synthesis", 
                               data=data, 
                               timeout=10)
        if response.status_code == 200:
            print("   ✅ Recherche par équation fonctionnelle")
        else:
            print(f"   ❌ Recherche par équation: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"   ❌ Recherche par équation inaccessible: {e}")
        return False
    
    return True

def main():
    """Fonction principale de test"""
    print("🧪 Chemical Synthesis AI - Tests")
    print("=" * 50)
    
    # Attendre que l'application démarre
    print("⏳ Attente du démarrage de l'application...")
    time.sleep(3)
    
    # Tests
    tests = [
        ("Base de données", test_database),
        ("Endpoints API", test_api_endpoints),
        ("Recherche littérature", test_search_functionality),
        ("Recherche synthèse", test_synthesis_search)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"   ❌ Erreur lors du test {test_name}: {e}")
            results.append((test_name, False))
    
    # Résumé
    print("\n📊 Résumé des tests:")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Résultat: {passed}/{total} tests réussis")
    
    if passed == total:
        print("🎉 Tous les tests sont passés ! L'application fonctionne correctement.")
        return 0
    else:
        print("⚠️  Certains tests ont échoué. Vérifiez la configuration.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
