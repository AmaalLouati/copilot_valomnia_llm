import ollama

def poser_question_llm(blocs, question):
    contexte = "\n\n".join(blocs)
    prompt = f"""
Tu es un assistant expert du logiciel Valomnia.
Voici un extrait du guide utilisateur :
\"\"\"{contexte}\"\"\"
Réponds clairement à la question suivante :
{question}
"""
    response = ollama.chat(model='mistral', messages=[
        {"role": "user", "content": prompt}
    ])
    return response['message']['content']
