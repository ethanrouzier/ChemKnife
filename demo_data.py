#!/usr/bin/env python3
"""
Script pour ajouter des données de démonstration à l'application
"""

from app import app, db, LiteraturePaper, SynthesisProtocol
import json
from datetime import datetime

def add_demo_data():
    """Ajouter des données de démonstration"""
    with app.app_context():
        # Créer les tables si elles n'existent pas
        db.create_all()
        
        # Vérifier si des données existent déjà
        if LiteraturePaper.query.first():
            print("✅ Des données existent déjà dans la base de données")
            return
        
        print("📚 Ajout des données de démonstration...")
        
        # Papiers de démonstration
        demo_papers = [
            {
                'title': 'Efficient Synthesis of Benzyl Alcohols via Grignard Reaction',
                'authors': ['Smith, J.', 'Johnson, A.', 'Brown, M.'],
                'journal': 'Journal of Organic Chemistry',
                'year': 2023,
                'doi': '10.1021/jo123456789',
                'abstract': 'A novel method for the synthesis of benzyl alcohols using Grignard reagents is presented. The reaction proceeds with high yield and excellent selectivity.',
                'pdf_url': 'https://example.com/paper1.pdf',
                'source': 'pubmed'
            },
            {
                'title': 'Suzuki Coupling in Aqueous Media: Green Chemistry Approach',
                'authors': ['Garcia, L.', 'Martinez, P.', 'Rodriguez, S.'],
                'journal': 'Green Chemistry',
                'year': 2023,
                'doi': '10.1039/gc123456789',
                'abstract': 'An environmentally friendly approach to Suzuki coupling reactions using water as solvent is described.',
                'pdf_url': 'https://example.com/paper2.pdf',
                'source': 'pubmed'
            },
            {
                'title': 'Palladium-Catalyzed Cross-Coupling Reactions: Recent Advances',
                'authors': ['Chen, W.', 'Li, X.', 'Wang, Y.'],
                'journal': 'Chemical Reviews',
                'year': 2022,
                'doi': '10.1021/cr123456789',
                'abstract': 'Comprehensive review of palladium-catalyzed cross-coupling reactions with focus on recent developments.',
                'pdf_url': 'https://example.com/paper3.pdf',
                'source': 'pubmed'
            }
        ]
        
        # Ajouter les papiers
        paper_objects = []
        for paper_data in demo_papers:
            paper = LiteraturePaper(
                title=paper_data['title'],
                authors=json.dumps(paper_data['authors']),
                journal=paper_data['journal'],
                year=paper_data['year'],
                doi=paper_data['doi'],
                abstract=paper_data['abstract'],
                pdf_url=paper_data['pdf_url']
            )
            db.session.add(paper)
            paper_objects.append(paper)
        
        db.session.commit()
        print(f"✅ {len(demo_papers)} papiers ajoutés")
        
        # Protocoles de synthèse de démonstration
        demo_protocols = [
            {
                'paper_id': paper_objects[0].id,
                'target_compound': 'Benzyl Alcohol',
                'reaction_equation': 'R-Br + Mg → R-MgBr',
                'reagents': ['Benzyl bromide', 'Magnesium', 'THF'],
                'conditions': {
                    'temperature': '25°C',
                    'solvent': 'THF',
                    'time': '2 hours',
                    'catalyst': 'None'
                },
                'yield_percentage': 85.0,
                'protocol_text': '1. Add magnesium turnings to dry THF under nitrogen atmosphere. 2. Add benzyl bromide dropwise. 3. Stir at room temperature for 2 hours. 4. Quench with water and extract with ether.'
            },
            {
                'paper_id': paper_objects[0].id,
                'target_compound': 'Benzyl Alcohol',
                'reaction_equation': 'R-MgBr + R\'-CHO → R-CH(OH)-R\'',
                'reagents': ['Benzylmagnesium bromide', 'Formaldehyde', 'THF'],
                'conditions': {
                    'temperature': '0°C',
                    'solvent': 'THF',
                    'time': '1 hour',
                    'catalyst': 'None'
                },
                'yield_percentage': 92.0,
                'protocol_text': '1. Cool THF to 0°C. 2. Add formaldehyde solution dropwise to benzylmagnesium bromide. 3. Stir for 1 hour at 0°C. 4. Warm to room temperature and quench with water.'
            },
            {
                'paper_id': paper_objects[1].id,
                'target_compound': 'Biphenyl',
                'reaction_equation': 'Ar-X + Ar\'-B(OH)₂ → Ar-Ar\'',
                'reagents': ['Aryl halide', 'Arylboronic acid', 'Pd(PPh₃)₄', 'K₂CO₃'],
                'conditions': {
                    'temperature': '80°C',
                    'solvent': 'Water',
                    'time': '4 hours',
                    'catalyst': 'Pd(PPh₃)₄'
                },
                'yield_percentage': 78.0,
                'protocol_text': '1. Mix aryl halide and arylboronic acid in water. 2. Add Pd(PPh₃)₄ and K₂CO₃. 3. Heat to 80°C for 4 hours. 4. Cool and extract with dichloromethane.'
            },
            {
                'paper_id': paper_objects[2].id,
                'target_compound': 'Styrene',
                'reaction_equation': 'R-CH=CH₂ + RCO₃H → R-CH-CH₂',
                'reagents': ['Styrene', 'mCPBA', 'DCM'],
                'conditions': {
                    'temperature': '0°C',
                    'solvent': 'Dichloromethane',
                    'time': '3 hours',
                    'catalyst': 'None'
                },
                'yield_percentage': 88.0,
                'protocol_text': '1. Dissolve styrene in DCM. 2. Add mCPBA at 0°C. 3. Stir for 3 hours. 4. Wash with NaHCO₃ and dry over MgSO₄.'
            }
        ]
        
        # Ajouter les protocoles
        for protocol_data in demo_protocols:
            protocol = SynthesisProtocol(
                paper_id=protocol_data['paper_id'],
                target_compound=protocol_data['target_compound'],
                reaction_equation=protocol_data['reaction_equation'],
                reagents=json.dumps(protocol_data['reagents']),
                conditions=json.dumps(protocol_data['conditions']),
                yield_percentage=protocol_data['yield_percentage'],
                protocol_text=protocol_data['protocol_text']
            )
            db.session.add(protocol)
        
        db.session.commit()
        print(f"✅ {len(demo_protocols)} protocoles de synthèse ajoutés")
        
        print("\n🎉 Données de démonstration ajoutées avec succès !")
        print("   Vous pouvez maintenant tester l'application avec des données réelles.")

if __name__ == '__main__':
    add_demo_data()
