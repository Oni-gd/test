#!/usr/bin/env python3
"""
Exemple Simple - Comment Claude Code Fonctionne
===============================================

Ce fichier démontre comment Claude Code peut:
1. Comprendre vos demandes en langage naturel
2. Créer du code structuré et commenté
3. Gérer les fichiers et le contrôle de version (git)
"""


class AssistantDemo:
    """Classe de démonstration pour illustrer les capacités de Claude."""

    def __init__(self, nom):
        self.nom = nom
        self.taches_completees = []

    def dire_bonjour(self):
        """Affiche un message de bienvenue."""
        return f"Bonjour! Je suis {self.nom}, votre assistant de code."

    def analyser_code(self, code):
        """Simule l'analyse de code."""
        lignes = code.split('\n')
        return {
            'nombre_lignes': len(lignes),
            'est_vide': len(code.strip()) == 0,
            'contient_fonctions': 'def ' in code
        }

    def resoudre_probleme(self, probleme):
        """
        Démontre comment je résous les problèmes:
        1. Je comprends la demande
        2. Je planifie la solution
        3. J'implémente le code
        4. Je teste et vérifie
        """
        print(f"\n📋 Problème reçu: {probleme}")
        print("🔍 Analyse en cours...")
        print("💡 Solution trouvée!")

        self.taches_completees.append(probleme)
        return f"Problème résolu: {probleme}"

    def afficher_capacites(self):
        """Liste mes principales capacités."""
        capacites = [
            "✓ Lire et analyser du code existant",
            "✓ Créer de nouveaux fichiers",
            "✓ Modifier du code avec précision",
            "✓ Exécuter des commandes bash",
            "✓ Gérer Git (commit, push, branches)",
            "✓ Chercher dans le code (grep, glob)",
            "✓ Déboguer et corriger des erreurs",
            "✓ Écrire des tests",
            "✓ Documenter le code"
        ]

        print("\n🤖 Mes Capacités:")
        for capacite in capacites:
            print(f"  {capacite}")

        return capacites


def demonstration():
    """Fonction principale de démonstration."""
    # Créer une instance de l'assistant
    assistant = AssistantDemo("Claude Code")

    # Afficher le message de bienvenue
    print("=" * 50)
    print(assistant.dire_bonjour())
    print("=" * 50)

    # Montrer mes capacités
    assistant.afficher_capacites()

    # Exemple d'analyse de code
    print("\n📊 Exemple d'analyse de code:")
    code_exemple = """
def calculer_somme(a, b):
    return a + b
    """
    analyse = assistant.analyser_code(code_exemple)
    print(f"  Lignes de code: {analyse['nombre_lignes']}")
    print(f"  Contient des fonctions: {analyse['contient_fonctions']}")

    # Exemple de résolution de problème
    print("\n🛠️  Exemple de résolution:")
    assistant.resoudre_probleme("Créer un code simple explicatif")

    # Résumé
    print("\n" + "=" * 50)
    print(f"✅ Tâches complétées: {len(assistant.taches_completees)}")
    print("=" * 50)

    return assistant


if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════╗
    ║   DÉMONSTRATION CLAUDE CODE                ║
    ║   Comment je fonctionne                    ║
    ╚════════════════════════════════════════════╝
    """)

    assistant = demonstration()

    print("""

    💡 RÉSUMÉ - Comment j'ai créé ce fichier:

    1. J'ai compris votre demande en français
    2. J'ai créé un fichier Python structuré
    3. J'ai ajouté des commentaires explicatifs
    4. J'ai implémenté des exemples fonctionnels
    5. Je vais maintenant commit et push le code

    Vous pouvez exécuter ce fichier avec: python example_claude.py
    """)
