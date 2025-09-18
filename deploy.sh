#!/bin/bash

# Script de déploiement pour Chemical Synthesis AI

set -e  # Arrêter en cas d'erreur

echo "🚀 Chemical Synthesis AI - Script de déploiement"
echo "=================================================="

# Couleurs pour les messages
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Fonction pour afficher des messages colorés
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Vérifier si Python est installé
check_python() {
    print_status "Vérification de Python..."
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version)
        print_success "Python trouvé: $PYTHON_VERSION"
    else
        print_error "Python 3 n'est pas installé"
        exit 1
    fi
}

# Vérifier si pip est installé
check_pip() {
    print_status "Vérification de pip..."
    if command -v pip3 &> /dev/null; then
        print_success "pip trouvé"
    else
        print_error "pip n'est pas installé"
        exit 1
    fi
}

# Créer l'environnement virtuel
create_venv() {
    print_status "Création de l'environnement virtuel..."
    if [ ! -d "venv" ]; then
        python3 -m venv venv
        print_success "Environnement virtuel créé"
    else
        print_warning "Environnement virtuel existe déjà"
    fi
}

# Activer l'environnement virtuel
activate_venv() {
    print_status "Activation de l'environnement virtuel..."
    source venv/bin/activate
    print_success "Environnement virtuel activé"
}

# Installer les dépendances
install_dependencies() {
    print_status "Installation des dépendances..."
    pip install --upgrade pip
    pip install -r requirements.txt
    print_success "Dépendances installées"
}

# Vérifier la configuration
check_config() {
    print_status "Vérification de la configuration..."
    
    if [ ! -f ".env" ]; then
        print_warning "Fichier .env non trouvé, création d'un exemple..."
        cp env.example .env
        print_warning "Veuillez configurer votre clé API Mistral dans le fichier .env"
    fi
    
    # Vérifier la clé API Mistral
    if grep -q "your_mistral_api_key_here" .env; then
        print_warning "Clé API Mistral non configurée dans .env"
        print_warning "L'analyse des PDFs ne fonctionnera pas sans cette clé"
    else
        print_success "Configuration détectée"
    fi
}

# Initialiser la base de données
init_database() {
    print_status "Initialisation de la base de données..."
    
    # Créer les tables
    python -c "
from app import app, db
with app.app_context():
    db.create_all()
    print('Tables créées')
"
    
    # Ajouter les données de démonstration
    python demo_data.py
    
    print_success "Base de données initialisée"
}

# Tester l'application
test_application() {
    print_status "Test de l'application..."
    
    # Démarrer l'application en arrière-plan
    python run.py &
    APP_PID=$!
    
    # Attendre que l'application démarre
    sleep 5
    
    # Tester les endpoints
    if curl -s http://localhost:5000/ > /dev/null; then
        print_success "Application accessible"
    else
        print_error "Application non accessible"
        kill $APP_PID 2>/dev/null || true
        exit 1
    fi
    
    # Arrêter l'application
    kill $APP_PID 2>/dev/null || true
    sleep 2
}

# Afficher les instructions de démarrage
show_instructions() {
    echo ""
    echo "🎉 Déploiement terminé avec succès !"
    echo "======================================"
    echo ""
    echo "Pour démarrer l'application :"
    echo "  source venv/bin/activate"
    echo "  python run.py"
    echo ""
    echo "L'application sera accessible sur :"
    echo "  http://localhost:5000"
    echo ""
    echo "Pour arrêter l'application :"
    echo "  Ctrl+C"
    echo ""
    echo "Configuration requise :"
    echo "  - Clé API Mistral dans le fichier .env"
    echo "  - Connexion Internet pour les APIs de littérature"
    echo ""
}

# Fonction principale
main() {
    check_python
    check_pip
    create_venv
    activate_venv
    install_dependencies
    check_config
    init_database
    test_application
    show_instructions
}

# Exécuter le script principal
main "$@"
