def compter_lettres(noms):
    occurrences = {}
    for nom in noms:
        for lettre in nom.lower():
            if lettre.isalpha():
                occurrences[lettre] = occurrences.get(lettre, 0) + 1
    return occurrences


print(compter_lettres(["Alice", "Bob", "Charlie"]))