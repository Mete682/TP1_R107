from statistics import mean, median, stdev

Ventes = {
    'janvier': [120, 140, 160, 180],
    'février': [110, 130, 150, 170],
    'mars': [100, 120, 140, 160],
    'avril': [90, 110, 130, 150],
}

def statistiques_mois(valeurs):
    return (round(mean(valeurs), 2), round(median(valeurs), 2), round(stdev(valeurs), 2))

def calculer_statistiques(ventes):
    return  {mois: statistiques_mois(valeurs) for mois, valeurs in ventes.items()}