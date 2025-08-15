from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def rechercher_blocs_pertinents(question, blocs, top_k=3):
    corpus = blocs + [question]
    vect = TfidfVectorizer().fit(corpus)
    vecteurs = vect.transform(corpus)
    similarities = cosine_similarity(vecteurs[-1], vecteurs[:-1])
    indices = np.argsort(similarities[0])[::-1][:top_k]
    return [blocs[i] for i in indices]
