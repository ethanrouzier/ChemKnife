# 📖 Guide Utilisateur - Chemical Synthesis AI

Bienvenue dans Chemical Synthesis AI, votre assistant intelligent pour la recherche de méthodes de synthèse chimique !

## 🎯 Qu'est-ce que Chemical Synthesis AI ?

Chemical Synthesis AI est une application web qui utilise l'intelligence artificielle pour vous aider à trouver des méthodes de synthèse chimique en analysant automatiquement la littérature scientifique. L'application combine :

- **Recherche intelligente** dans PubMed et arXiv
- **Analyse IA** des documents PDF avec Mistral
- **Recommandations personnalisées** basées sur vos équations chimiques
- **Base de données** de méthodes de synthèse extraites

## 🚀 Premiers Pas

### 1. Accéder à l'Application

Ouvrez votre navigateur et allez sur : `http://localhost:5000`

### 2. Interface Principale

L'interface se compose de :
- **Barre de navigation** : Accès aux différentes sections
- **Zone de recherche** : Recherche dans la littérature
- **Section de synthèse** : Recherche par équation chimique
- **Résultats** : Affichage des méthodes trouvées

## 🔍 Recherche dans la Littérature

### Comment rechercher ?

1. **Accédez à la page d'accueil**
2. **Entrez votre requête** dans le champ de recherche
   - Exemples : "benzyl alcohol synthesis", "Grignard reaction", "Suzuki coupling"
3. **Sélectionnez les sources** :
   - **Toutes les sources** : PubMed + arXiv
   - **PubMed** : Articles médicaux et chimiques
   - **arXiv** : Prépublications scientifiques
4. **Cliquez sur "Rechercher"**

### Comprendre les Résultats

Chaque résultat affiche :
- **Titre** de l'article
- **Auteurs** et **année** de publication
- **Journal** de publication
- **Résumé** (extrait)
- **DOI** (lien vers l'article original)
- **Bouton "Analyser avec IA"** (si PDF disponible)

### Analyser un Article avec l'IA

1. **Cliquez sur "Analyser avec IA"** pour un article
2. **L'IA Mistral** analysera le PDF automatiquement
3. **Les méthodes de synthèse** seront extraites et affichées
4. **Les protocoles** seront sauvegardés dans la base de données

## ⚗️ Recherche de Synthèse par Équation

### Comment utiliser ?

1. **Allez dans "Recherche de Synthèse"**
2. **Entrez une équation chimique** :
   - Format : `R-Br + Mg → R-MgBr`
   - Utilisez `→` ou `->` pour la flèche
   - Séparez les réactifs avec `+`
3. **Cliquez sur "Rechercher des Méthodes"**

### Exemples d'Équations

```
# Réaction de Grignard
R-Br + Mg → R-MgBr

# Addition d'aldéhyde
R-MgBr + R'-CHO → R-CH(OH)-R'

# Couplage de Suzuki
Ar-X + Ar'-B(OH)₂ → Ar-Ar'

# Réduction d'aldéhyde
R-CHO + NaBH₄ → R-CH₂OH
```

### Comprendre les Résultats de Synthèse

Chaque méthode trouvée affiche :
- **Équation de réaction** complète
- **Composé cible** synthétisé
- **Réactifs** nécessaires
- **Conditions de réaction** (température, solvant, temps)
- **Rendement** obtenu
- **Protocole expérimental** détaillé
- **Source** (article original)

## 🎨 Fonctionnalités de l'Interface

### Navigation

- **Accueil** : Page principale avec recherche
- **Recherche de Synthèse** : Recherche par équation
- **Powered by Mistral AI** : Indication de la technologie utilisée

### Actions Rapides

- **Copier l'équation** : Cliquez sur une équation pour la copier
- **Voir le PDF** : Accès direct aux articles originaux
- **Exemples** : Cliquez sur les exemples pour les utiliser

### Notifications

- **Messages de succès** : Opérations réussies
- **Messages d'erreur** : Problèmes rencontrés
- **Indicateurs de chargement** : Progression des opérations

## 🔧 Configuration et Personnalisation

### Variables d'Environnement

L'application utilise ces variables :
- `MISTRAL_API_KEY` : Clé API pour l'analyse des PDFs
- `FLASK_ENV` : Environnement (development/production)
- `SECRET_KEY` : Clé secrète pour la sécurité

### Base de Données

L'application utilise SQLite par défaut :
- **Fichier** : `instance/synthesis_methods.db`
- **Tables** : `literature_paper`, `synthesis_protocol`
- **Sauvegarde** : Automatique des analyses

## 📊 Comprendre les Données

### Types de Données Stockées

1. **Articles Scientifiques** :
   - Métadonnées (titre, auteurs, journal)
   - Résumé et DOI
   - URL du PDF

2. **Protocoles de Synthèse** :
   - Équations chimiques
   - Conditions de réaction
   - Rendements et protocoles
   - Référence à l'article source

### Qualité des Données

- **Sources fiables** : PubMed et arXiv
- **Validation IA** : Mistral vérifie la cohérence
- **Mise à jour** : Données récentes de la littérature

## 🚨 Résolution de Problèmes

### Problèmes Courants

#### L'application ne démarre pas
- Vérifiez que Python 3.8+ est installé
- Vérifiez que les dépendances sont installées
- Vérifiez que le port 5000 est libre

#### Aucun résultat de recherche
- Vérifiez votre connexion Internet
- Essayez des termes de recherche plus généraux
- Vérifiez que les APIs sont accessibles

#### L'analyse IA ne fonctionne pas
- Vérifiez que votre clé API Mistral est configurée
- Vérifiez que le PDF est accessible
- Vérifiez les logs pour les erreurs

#### Erreurs de base de données
- Vérifiez les permissions du fichier de base de données
- Redémarrez l'application
- Vérifiez l'espace disque disponible

### Logs et Débogage

Les logs sont affichés dans la console :
- **INFO** : Informations générales
- **WARNING** : Avertissements
- **ERROR** : Erreurs à corriger

## 💡 Conseils d'Utilisation

### Pour de Meilleurs Résultats

1. **Utilisez des termes précis** :
   - "benzyl alcohol synthesis" plutôt que "alcohol"
   - "Grignard reaction" plutôt que "reaction"

2. **Essayez différentes formulations** :
   - "synthesis", "preparation", "formation"
   - Noms IUPAC et noms communs

3. **Utilisez les équations chimiques** :
   - Plus précises que les descriptions textuelles
   - Format standard avec flèches

4. **Explorez les sources** :
   - PubMed pour les méthodes établies
   - arXiv pour les développements récents

### Optimisation des Recherches

1. **Commencez large** puis affinez
2. **Utilisez les suggestions** de l'interface
3. **Sauvegardez** les méthodes intéressantes
4. **Partagez** les résultats avec votre équipe

## 🔒 Sécurité et Confidentialité

### Données Personnelles

- Aucune donnée personnelle n'est collectée
- Les recherches ne sont pas enregistrées
- Les PDFs ne sont pas stockés localement

### Sécurité

- Connexions HTTPS recommandées
- Validation des entrées utilisateur
- Protection contre les injections

## 📞 Support et Aide

### Documentation

- **README.md** : Installation et configuration
- **DEVELOPER.md** : Guide pour les développeurs
- **Ce guide** : Utilisation de l'application

### Contact

Pour toute question ou problème :
1. Vérifiez ce guide utilisateur
2. Consultez la documentation technique
3. Ouvrez une issue sur GitHub

## 🎉 Fonctionnalités Avancées

### API REST

L'application expose une API REST :
- **Endpoint** : `/api/synthesis`
- **Méthode** : POST
- **Format** : JSON

Exemple d'utilisation :
```bash
curl -X POST http://localhost:5000/api/synthesis \
  -H "Content-Type: application/json" \
  -d '{"equation": "R-Br + Mg → R-MgBr"}'
```

### Intégration

L'application peut être intégrée dans :
- **Workflows de recherche** automatisés
- **Systèmes de laboratoire** existants
- **Bases de données** chimiques

## 🔮 Évolutions Futures

### Fonctionnalités Prévues

- **Visualisation moléculaire** 3D
- **Prédiction de conditions** optimales
- **Export** des protocoles en formats standards
- **Intégration** avec des logiciels de chimie
- **API** étendue pour les développeurs

### Améliorations Continues

- **Mise à jour** des modèles IA
- **Nouvelles sources** de littérature
- **Amélioration** de l'interface utilisateur
- **Optimisation** des performances

---

**Merci d'utiliser Chemical Synthesis AI ! 🧪✨**

*Développé avec ❤️ pour la communauté chimique*
