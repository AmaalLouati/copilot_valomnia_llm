from utils_pdf import charger_pdf_en_blocs# Importe la fonction pour charger et découper le guide utilisateur PDF en blocs de texte
from moteur_recherche import rechercher_blocs_pertinents# Importe la fonction qui recherche les blocs les plus pertinents selon la question posée
from chatbot import poser_question_llm# Importe la fonction qui utilise le LLM pour générer une réponse à partir des blocs et de la question

pdf_path = "USER_GUIDE_BO_FR.pdf"# Définit le chemin vers le fichier PDF du guide utilisateur de Valomnia
blocs = charger_pdf_en_blocs(pdf_path)# Charge les blocs de texte depuis le PDF (le découpe automatiquement par tranches de 10 lignes)

print("\n🤖 Copilot Valomnia (LLM local) est prêt. Tape 'exit' pour quitter.\n")# Affiche un message d’accueil dans la console pour informer l’utilisateur que le chatbot est prêt

while True:# Lance une boucle infinie pour permettre à l’utilisateur de poser plusieurs questions
    question = input("🧑 Toi : ")  # Demande à l’utilisateur de taper une question dans la console
    if question.lower() == "exit":  # Si l’utilisateur tape "exit", le programme s’arrête
        print("👋 À bientôt !")
        break
    top_blocs = rechercher_blocs_pertinents(question, blocs)# Appelle la fonction de recherche pour trouver les blocs de texte du guide les plus pertinents
    reponse = poser_question_llm(top_blocs, question) # Envoie ces blocs + la question au LLM pour générer une réponse
    print("\n🤖 Copilot :\n" + reponse + "\n") # Affiche la réponse du chatbot dans la console
