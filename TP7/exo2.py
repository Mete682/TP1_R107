def lire_etudiants(chaine):
    etudiants = {}
    for ligne in chaine.splitlines():
        if not ligne.strip():
            continue
        numero, nom, prenom = [champ.strip() for champ in ligne.split(";")]
        etudiants[numero] = prenom + " " + nom
    return etudiants


chaine_etudiants = """213615200;BESNIER;JEAN
213565488;DUPOND;MARC
214665555;DURAND;JULIE"""

print(lire_etudiants(chaine_etudiants))