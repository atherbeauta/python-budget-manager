import ollama
import sys
import os

# 1. Configuration de l'Assistant
# Le modèle doit être installé via 'ollama run codellama:7b'
MODEL_NAME = 'codellama:7b' 

# Rôle que vous donnez à l'IA pour qu'elle réponde mieux à vos besoins.
SYSTEM_PROMPT = """
Tu es un assistant de programmation expert en Python, HTML et bases de données MySQL. 
Tu travailles hors ligne. Ne génère que le code demandé sans explication superflue. 
Si la requête n'est pas claire, demande plus de détails.
"""

def run_assistant():
    """Lance l'interface textuelle de l'assistant."""
    print("-" * 50)
    print(f"🤖 Assistant Code HORS LIGNE lancé avec {MODEL_NAME}")
    print("💡 Vous êtes un développeur (HTML, Python, MySQL). Tapez 'quitter' pour arrêter.")
    print("-" * 50)

    # Historique pour garder le contexte de la conversation
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
    ]

    while True:
        # Demande la saisie de l'utilisateur
        user_input = input("Vous: ")

        if user_input.lower() == 'quitter':
            print("👋 Assistant éteint. Au revoir !")
            break

        if not user_input.strip():
            continue

        # Ajoute la requête de l'utilisateur à l'historique
        messages.append({"role": "user", "content": user_input})

        try:
            # 2. Appel à l'IA locale (via Ollama)
            response_stream = ollama.chat(
                model=MODEL_NAME, 
                messages=messages, 
                stream=True  # Permet d'afficher la réponse en temps réel
            )

            full_response = ""
            print("Assistant: ", end="", flush=True)

            # Affiche la réponse en streaming
            for chunk in response_stream:
                content = chunk['message']['content']
                print(content, end="", flush=True)
                full_response += content

            print() # Retour à la ligne après la réponse complète

            # Ajoute la réponse complète de l'IA à l'historique
            messages.append({"role": "assistant", "content": full_response})

        except Exception as e:
            # Affiche un message d'erreur si Ollama n'est pas lancé
            print("\n\n❌ ERREUR : Impossible de communiquer avec Ollama.")
            print("Veuillez vérifier que l'application Ollama est bien lancée en arrière-plan.")
            print(f"Erreur technique: {e}")

if __name__ == "__main__":
    run_assistant()