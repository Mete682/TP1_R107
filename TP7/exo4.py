from datetime import date

ANNEE_COURANTE = date.today().year


TARIFS_BASE = {
    "jeune": {0: "Rouge", 1: "Refus", 2: "Refus", 3: "Refus"},
    "intermediaire": {0: "Orange", 1: "Rouge", 2: "Refus", 3: "Refus"},
    "confirme": {0: "Vert", 1: "Orange", 2: "Rouge", 3: "Refus"},
}

AMELIORATIONS = {"Rouge": "Orange", "Orange": "Vert", "Vert": "Bleu"}


def profil_conducteur(age, annee_permis):
    permis_depuis = ANNEE_COURANTE - annee_permis
    if age < 25:
        return "intermediaire" if permis_depuis >= 2 else "jeune"
    return "confirme" if permis_depuis >= 2 else "intermediaire"


def anomalie(age, annee_permis, nb_accidents, anciennete):
    return (
        nb_accidents < 0
        or anciennete < 0
        or age < 16
        or annee_permis > ANNEE_COURANTE
        or ANNEE_COURANTE - anciennete < annee_permis
    )


def assurance(age, annee_permis, nb_accidents, anciennete):
    if anomalie(age, annee_permis, nb_accidents, anciennete):
        return "Anomalie"
    profil = profil_conducteur(age, annee_permis)
    tarif = TARIFS_BASE[profil][min(nb_accidents, 3)]
    if anciennete > 1:
        tarif = AMELIORATIONS.get(tarif, tarif)
    return tarif


def calculer_tarifs(conducteurs):
    return {nom: assurance(*infos) for nom, infos in conducteurs.items()}


conducteurs = {
    "Dupont": (30, 2015, 0, 3),
    "Martin": (22, 2024, 1, 2),
    "Durand": (19, 2025, 0, 1),
    "Leroy": (30, 2015, -1, 3),
}
print(calculer_tarifs(conducteurs))