import fitz

def charger_pdf_en_blocs(pdf_path, lignes_par_bloc=10):
    doc = fitz.open(pdf_path)
    texte = ""
    for page in doc:
        texte += page.get_text()
    lignes = texte.split("\n")
    blocs = ["\n".join(lignes[i:i+lignes_par_bloc]) for i in range(0, len(lignes), lignes_par_bloc)]
    return blocs
