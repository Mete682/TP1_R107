def compter_occurences(noms):
    occurences = {}

    for n in noms:
        for l in n.lower():
            if l.isalpha():
                if l in compter_occurences.keys():
                    occurences[l] += 1
                else:
                    occurences[l] = 1
    return dict(sorted(occurences.items(), key=lambda x: x[1], reverse=True))