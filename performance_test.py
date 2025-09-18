#!/usr/bin/env python3
"""
Tests de performance pour Chemical Synthesis AI
"""

import requests
import time
import statistics
import concurrent.futures
from typing import List, Dict

class PerformanceTester:
    """Classe pour tester les performances de l'application"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.results = {}
    
    def test_endpoint_performance(self, endpoint: str, method: str = "GET", 
                                data: Dict = None, iterations: int = 10) -> Dict:
        """Tester les performances d'un endpoint"""
        print(f"🔍 Test de performance: {method} {endpoint}")
        
        times = []
        successes = 0
        
        for i in range(iterations):
            start_time = time.time()
            
            try:
                if method == "GET":
                    response = requests.get(f"{self.base_url}{endpoint}", timeout=10)
                elif method == "POST":
                    response = requests.post(f"{self.base_url}{endpoint}", 
                                           data=data, timeout=10)
                
                end_time = time.time()
                
                if response.status_code == 200:
                    times.append(end_time - start_time)
                    successes += 1
                else:
                    print(f"   ❌ Erreur {response.status_code} à l'itération {i+1}")
                    
            except Exception as e:
                print(f"   ❌ Exception à l'itération {i+1}: {e}")
        
        if times:
            result = {
                'endpoint': endpoint,
                'method': method,
                'iterations': iterations,
                'successes': successes,
                'success_rate': (successes / iterations) * 100,
                'avg_time': statistics.mean(times),
                'min_time': min(times),
                'max_time': max(times),
                'median_time': statistics.median(times)
            }
            
            print(f"   ✅ Taux de succès: {result['success_rate']:.1f}%")
            print(f"   ⏱️  Temps moyen: {result['avg_time']:.3f}s")
            print(f"   ⚡ Temps min: {result['min_time']:.3f}s")
            print(f"   🐌 Temps max: {result['max_time']:.3f}s")
            
            return result
        else:
            print(f"   ❌ Aucun succès pour {endpoint}")
            return None
    
    def test_concurrent_requests(self, endpoint: str, method: str = "GET", 
                               data: Dict = None, concurrent_users: int = 10) -> Dict:
        """Tester les requêtes concurrentes"""
        print(f"👥 Test de concurrence: {concurrent_users} utilisateurs simultanés")
        
        def make_request():
            start_time = time.time()
            try:
                if method == "GET":
                    response = requests.get(f"{self.base_url}{endpoint}", timeout=10)
                elif method == "POST":
                    response = requests.post(f"{self.base_url}{endpoint}", 
                                           data=data, timeout=10)
                
                end_time = time.time()
                return {
                    'success': response.status_code == 200,
                    'time': end_time - start_time,
                    'status_code': response.status_code
                }
            except Exception as e:
                return {
                    'success': False,
                    'time': 0,
                    'error': str(e)
                }
        
        # Exécuter les requêtes concurrentes
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrent_users) as executor:
            futures = [executor.submit(make_request) for _ in range(concurrent_users)]
            results = [future.result() for future in concurrent.futures.as_completed(futures)]
        
        # Analyser les résultats
        successful_requests = [r for r in results if r['success']]
        success_rate = (len(successful_requests) / len(results)) * 100
        
        if successful_requests:
            times = [r['time'] for r in successful_requests]
            result = {
                'endpoint': endpoint,
                'concurrent_users': concurrent_users,
                'total_requests': len(results),
                'successful_requests': len(successful_requests),
                'success_rate': success_rate,
                'avg_time': statistics.mean(times),
                'min_time': min(times),
                'max_time': max(times),
                'median_time': statistics.median(times)
            }
            
            print(f"   ✅ Taux de succès: {result['success_rate']:.1f}%")
            print(f"   ⏱️  Temps moyen: {result['avg_time']:.3f}s")
            print(f"   ⚡ Temps min: {result['min_time']:.3f}s")
            print(f"   🐌 Temps max: {result['max_time']:.3f}s")
            
            return result
        else:
            print(f"   ❌ Aucun succès pour {endpoint}")
            return None
    
    def test_database_performance(self):
        """Tester les performances de la base de données"""
        print("🗄️  Test de performance de la base de données")
        
        from app import app, db, LiteraturePaper, SynthesisProtocol
        
        with app.app_context():
            # Test de lecture
            start_time = time.time()
            papers = LiteraturePaper.query.all()
            read_time = time.time() - start_time
            
            # Test de recherche
            start_time = time.time()
            recent_papers = LiteraturePaper.query.order_by(
                LiteraturePaper.created_at.desc()
            ).limit(10).all()
            search_time = time.time() - start_time
            
            # Test de jointure
            start_time = time.time()
            protocols_with_papers = db.session.query(SynthesisProtocol, LiteraturePaper).join(
                LiteraturePaper, SynthesisProtocol.paper_id == LiteraturePaper.id
            ).limit(10).all()
            join_time = time.time() - start_time
            
            result = {
                'total_papers': len(papers),
                'read_time': read_time,
                'search_time': search_time,
                'join_time': join_time
            }
            
            print(f"   📊 Papiers dans la DB: {result['total_papers']}")
            print(f"   ⏱️  Temps de lecture: {result['read_time']:.3f}s")
            print(f"   🔍 Temps de recherche: {result['search_time']:.3f}s")
            print(f"   🔗 Temps de jointure: {result['join_time']:.3f}s")
            
            return result
    
    def run_all_tests(self):
        """Exécuter tous les tests de performance"""
        print("🚀 Chemical Synthesis AI - Tests de Performance")
        print("=" * 60)
        
        # Tests des endpoints
        endpoints = [
            ("/", "GET"),
            ("/synthesis", "GET"),
            ("/search", "POST", {"query": "test", "source": "both"}),
            ("/api/synthesis", "POST", {"equation": "R-Br + Mg → R-MgBr"})
        ]
        
        for endpoint_info in endpoints:
            if len(endpoint_info) == 2:
                endpoint, method = endpoint_info
                data = None
            else:
                endpoint, method, data = endpoint_info
            
            result = self.test_endpoint_performance(endpoint, method, data)
            if result:
                self.results[endpoint] = result
            
            print()
        
        # Tests de concurrence
        print("👥 Tests de concurrence")
        print("-" * 30)
        
        concurrent_tests = [
            ("/", "GET", None, 5),
            ("/synthesis", "GET", None, 5),
            ("/api/synthesis", "POST", {"equation": "R-Br + Mg → R-MgBr"}, 3)
        ]
        
        for test_info in concurrent_tests:
            endpoint, method, data, users = test_info
            result = self.test_concurrent_requests(endpoint, method, data, users)
            if result:
                self.results[f"{endpoint}_concurrent"] = result
            
            print()
        
        # Test de la base de données
        db_result = self.test_database_performance()
        self.results['database'] = db_result
        
        print()
        
        # Résumé
        self.print_summary()
    
    def print_summary(self):
        """Afficher le résumé des tests"""
        print("📊 Résumé des Tests de Performance")
        print("=" * 60)
        
        if not self.results:
            print("❌ Aucun résultat de test disponible")
            return
        
        # Endpoints individuels
        endpoint_results = {k: v for k, v in self.results.items() 
                          if not k.endswith('_concurrent') and k != 'database'}
        
        if endpoint_results:
            print("\n🔍 Performance des Endpoints:")
            for endpoint, result in endpoint_results.items():
                print(f"   {endpoint}: {result['avg_time']:.3f}s "
                      f"({result['success_rate']:.1f}% succès)")
        
        # Tests de concurrence
        concurrent_results = {k: v for k, v in self.results.items() 
                            if k.endswith('_concurrent')}
        
        if concurrent_results:
            print("\n👥 Performance en Concurrence:")
            for endpoint, result in concurrent_results.items():
                print(f"   {endpoint}: {result['avg_time']:.3f}s "
                      f"({result['success_rate']:.1f}% succès)")
        
        # Base de données
        if 'database' in self.results:
            db_result = self.results['database']
            print(f"\n🗄️  Performance de la Base de Données:")
            print(f"   Lecture: {db_result['read_time']:.3f}s")
            print(f"   Recherche: {db_result['search_time']:.3f}s")
            print(f"   Jointure: {db_result['join_time']:.3f}s")
        
        # Recommandations
        print("\n💡 Recommandations:")
        
        # Vérifier les temps de réponse
        slow_endpoints = [k for k, v in self.results.items() 
                         if 'avg_time' in v and v['avg_time'] > 2.0]
        
        if slow_endpoints:
            print(f"   ⚠️  Endpoints lents (>2s): {', '.join(slow_endpoints)}")
        
        # Vérifier les taux de succès
        low_success = [k for k, v in self.results.items() 
                      if 'success_rate' in v and v['success_rate'] < 95]
        
        if low_success:
            print(f"   ⚠️  Endpoints avec faible taux de succès: {', '.join(low_success)}")
        
        if not slow_endpoints and not low_success:
            print("   ✅ Toutes les performances sont dans les normes acceptables")

def main():
    """Fonction principale"""
    tester = PerformanceTester()
    
    # Vérifier que l'application est accessible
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
    
    # Exécuter les tests
    tester.run_all_tests()

if __name__ == '__main__':
    main()
