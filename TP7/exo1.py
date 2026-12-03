ventes={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21}

def total_ventes(ventes):
    return sum(ventes.values())

print(total_ventes(ventes))

def meilleur_vendeur(ventes):
    max_ventes = max(ventes.values())
    gagnants = [nom for nom, total in ventes.items() if total == max_ventes]

    if len(gagnants) == 1:
        return gagnants[0]
    return gagnants

ventes = {"Dupont": 14, "Hervy": 19, "Geoffroy": 15, "Layec": 21}
print(meilleur_vendeur(ventes))  # Layec

ventes_ex_aequo = {"Dupont": 21, "Hervy": 19, "Geoffroy": 21, "Layec": 10}
print(meilleur_vendeur(ventes_ex_aequo))  # ['Dupont', 'Geoffroy']