#!/usr/bin/env python3
"""
Tests de sécurité pour Chemical Synthesis AI
"""

import requests
import json
import time
from typing import List, Dict

class SecurityTester:
    """Classe pour tester la sécurité de l'application"""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.vulnerabilities = []
    
    def test_sql_injection(self):
        """Tester les vulnérabilités SQL injection"""
        print("🔒 Test de sécurité: SQL Injection")
        
        # Payloads SQL injection courants
        sql_payloads = [
            "'; DROP TABLE literature_paper; --",
            "' OR '1'='1",
            "' UNION SELECT * FROM literature_paper --",
            "1' OR '1'='1' --",
            "admin'--",
            "' OR 1=1 --"
        ]
        
        vulnerable_endpoints = []
        
        # Tester sur les endpoints de recherche
        for payload in sql_payloads:
            # Test sur /search
            data = {
                "query": payload,
                "source": "both"
            }
            
            try:
                response = requests.post(f"{self.base_url}/search", data=data, timeout=5)
                if self._check_sql_error(response.text):
                    vulnerable_endpoints.append(("search", payload))
            except:
                pass
            
            # Test sur /synthesis
            data = {"equation": payload}
            
            try:
                response = requests.post(f"{self.base_url}/synthesis", data=data, timeout=5)
                if self._check_sql_error(response.text):
                    vulnerable_endpoints.append(("synthesis", payload))
            except:
                pass
        
        if vulnerable_endpoints:
            print(f"   ❌ Vulnérabilités SQL injection détectées: {len(vulnerable_endpoints)}")
            for endpoint, payload in vulnerable_endpoints:
                print(f"      - {endpoint}: {payload}")
            self.vulnerabilities.append(("SQL Injection", vulnerable_endpoints))
        else:
            print("   ✅ Aucune vulnérabilité SQL injection détectée")
    
    def test_xss(self):
        """Tester les vulnérabilités XSS"""
        print("\n🔒 Test de sécurité: Cross-Site Scripting (XSS)")
        
        # Payloads XSS courants
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "javascript:alert('XSS')",
            "<img src=x onerror=alert('XSS')>",
            "<svg onload=alert('XSS')>",
            "';alert('XSS');//",
            "<iframe src=javascript:alert('XSS')>"
        ]
        
        vulnerable_endpoints = []
        
        for payload in xss_payloads:
            # Test sur /search
            data = {
                "query": payload,
                "source": "both"
            }
            
            try:
                response = requests.post(f"{self.base_url}/search", data=data, timeout=5)
                if payload in response.text:
                    vulnerable_endpoints.append(("search", payload))
            except:
                pass
            
            # Test sur /synthesis
            data = {"equation": payload}
            
            try:
                response = requests.post(f"{self.base_url}/synthesis", data=data, timeout=5)
                if payload in response.text:
                    vulnerable_endpoints.append(("synthesis", payload))
            except:
                pass
        
        if vulnerable_endpoints:
            print(f"   ❌ Vulnérabilités XSS détectées: {len(vulnerable_endpoints)}")
            for endpoint, payload in vulnerable_endpoints:
                print(f"      - {endpoint}: {payload}")
            self.vulnerabilities.append(("XSS", vulnerable_endpoints))
        else:
            print("   ✅ Aucune vulnérabilité XSS détectée")
    
    def test_csrf(self):
        """Tester les vulnérabilités CSRF"""
        print("\n🔒 Test de sécurité: Cross-Site Request Forgery (CSRF)")
        
        # Tester si les formulaires ont des tokens CSRF
        try:
            response = requests.get(f"{self.base_url}/synthesis", timeout=5)
            if 'csrf_token' not in response.text and 'csrf' not in response.text:
                print("   ⚠️  Aucun token CSRF détecté sur /synthesis")
                self.vulnerabilities.append(("CSRF", ["/synthesis - Pas de token CSRF"]))
            else:
                print("   ✅ Token CSRF détecté sur /synthesis")
        except:
            print("   ❌ Impossible de tester CSRF sur /synthesis")
    
    def test_directory_traversal(self):
        """Tester les vulnérabilités de directory traversal"""
        print("\n🔒 Test de sécurité: Directory Traversal")
        
        # Payloads directory traversal
        traversal_payloads = [
            "../../../etc/passwd",
            "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts",
            "....//....//....//etc/passwd",
            "%2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd"
        ]
        
        vulnerable_endpoints = []
        
        for payload in traversal_payloads:
            # Tester différents endpoints
            endpoints = ["/", "/synthesis", "/search"]
            
            for endpoint in endpoints:
                try:
                    response = requests.get(f"{self.base_url}{endpoint}?file={payload}", timeout=5)
                    if self._check_file_content(response.text):
                        vulnerable_endpoints.append((endpoint, payload))
                except:
                    pass
        
        if vulnerable_endpoints:
            print(f"   ❌ Vulnérabilités directory traversal détectées: {len(vulnerable_endpoints)}")
            for endpoint, payload in vulnerable_endpoints:
                print(f"      - {endpoint}: {payload}")
            self.vulnerabilities.append(("Directory Traversal", vulnerable_endpoints))
        else:
            print("   ✅ Aucune vulnérabilité directory traversal détectée")
    
    def test_http_methods(self):
        """Tester les méthodes HTTP autorisées"""
        print("\n🔒 Test de sécurité: Méthodes HTTP")
        
        methods = ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"]
        allowed_methods = []
        
        for method in methods:
            try:
                response = requests.request(method, f"{self.base_url}/", timeout=5)
                if response.status_code not in [405, 501]:  # Method not allowed
                    allowed_methods.append(method)
            except:
                pass
        
        print(f"   📋 Méthodes autorisées: {', '.join(allowed_methods)}")
        
        # Vérifier les méthodes dangereuses
        dangerous_methods = ["PUT", "DELETE", "PATCH"]
        found_dangerous = [m for m in allowed_methods if m in dangerous_methods]
        
        if found_dangerous:
            print(f"   ⚠️  Méthodes potentiellement dangereuses autorisées: {', '.join(found_dangerous)}")
            self.vulnerabilities.append(("HTTP Methods", found_dangerous))
        else:
            print("   ✅ Aucune méthode dangereuse autorisée")
    
    def test_headers_security(self):
        """Tester les en-têtes de sécurité"""
        print("\n🔒 Test de sécurité: En-têtes de sécurité")
        
        try:
            response = requests.get(f"{self.base_url}/", timeout=5)
            headers = response.headers
            
            security_headers = {
                "X-Content-Type-Options": "nosniff",
                "X-Frame-Options": "DENY",
                "X-XSS-Protection": "1; mode=block",
                "Strict-Transport-Security": "max-age=31536000",
                "Content-Security-Policy": "default-src 'self'"
            }
            
            missing_headers = []
            
            for header, expected_value in security_headers.items():
                if header not in headers:
                    missing_headers.append(header)
                elif expected_value and expected_value not in headers[header]:
                    print(f"   ⚠️  {header}: valeur incorrecte ({headers[header]})")
            
            if missing_headers:
                print(f"   ⚠️  En-têtes de sécurité manquants: {', '.join(missing_headers)}")
                self.vulnerabilities.append(("Security Headers", missing_headers))
            else:
                print("   ✅ Tous les en-têtes de sécurité sont présents")
                
        except Exception as e:
            print(f"   ❌ Erreur lors du test des en-têtes: {e}")
    
    def test_input_validation(self):
        """Tester la validation des entrées"""
        print("\n🔒 Test de sécurité: Validation des entrées")
        
        # Tests de validation
        validation_tests = [
            ("/search", {"query": "", "source": "both"}, "Champ vide"),
            ("/search", {"query": "a" * 1000, "source": "both"}, "Champ très long"),
            ("/synthesis", {"equation": ""}, "Équation vide"),
            ("/synthesis", {"equation": "a" * 1000}, "Équation très longue"),
            ("/api/synthesis", {"equation": None}, "Données JSON invalides")
        ]
        
        validation_issues = []
        
        for endpoint, data, description in validation_tests:
            try:
                if endpoint == "/api/synthesis":
                    response = requests.post(f"{self.base_url}{endpoint}", 
                                           json=data, timeout=5)
                else:
                    response = requests.post(f"{self.base_url}{endpoint}", 
                                           data=data, timeout=5)
                
                # Vérifier si l'application gère correctement les entrées invalides
                if response.status_code == 200 and "error" not in response.text.lower():
                    validation_issues.append((endpoint, description))
                    
            except:
                pass
        
        if validation_issues:
            print(f"   ⚠️  Problèmes de validation détectés: {len(validation_issues)}")
            for endpoint, description in validation_issues:
                print(f"      - {endpoint}: {description}")
            self.vulnerabilities.append(("Input Validation", validation_issues))
        else:
            print("   ✅ Validation des entrées correcte")
    
    def _check_sql_error(self, response_text: str) -> bool:
        """Vérifier si la réponse contient des erreurs SQL"""
        sql_errors = [
            "sql syntax",
            "mysql error",
            "postgresql error",
            "sqlite error",
            "database error",
            "table doesn't exist",
            "column doesn't exist"
        ]
        
        response_lower = response_text.lower()
        return any(error in response_lower for error in sql_errors)
    
    def _check_file_content(self, response_text: str) -> bool:
        """Vérifier si la réponse contient du contenu de fichier système"""
        file_indicators = [
            "root:x:0:0:",
            "localhost",
            "127.0.0.1",
            "windows",
            "system32"
        ]
        
        response_lower = response_text.lower()
        return any(indicator in response_lower for indicator in file_indicators)
    
    def run_all_tests(self):
        """Exécuter tous les tests de sécurité"""
        print("🛡️  Chemical Synthesis AI - Tests de Sécurité")
        print("=" * 60)
        
        self.test_sql_injection()
        self.test_xss()
        self.test_csrf()
        self.test_directory_traversal()
        self.test_http_methods()
        self.test_headers_security()
        self.test_input_validation()
        
        print("\n📊 Résumé des Tests de Sécurité")
        print("=" * 60)
        
        if self.vulnerabilities:
            print(f"❌ {len(self.vulnerabilities)} type(s) de vulnérabilité(s) détecté(s):")
            for vuln_type, details in self.vulnerabilities:
                print(f"   - {vuln_type}: {len(details)} problème(s)")
        else:
            print("✅ Aucune vulnérabilité de sécurité détectée")
        
        print("\n💡 Recommandations de sécurité:")
        print("   1. Implémenter la validation des entrées côté serveur")
        print("   2. Utiliser des requêtes préparées pour éviter SQL injection")
        print("   3. Échapper les sorties HTML pour éviter XSS")
        print("   4. Implémenter des tokens CSRF")
        print("   5. Configurer les en-têtes de sécurité")
        print("   6. Limiter les méthodes HTTP autorisées")
        print("   7. Implémenter un système de logging des tentatives d'attaque")

def main():
    """Fonction principale"""
    tester = SecurityTester()
    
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
