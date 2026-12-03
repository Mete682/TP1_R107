def ajouter_elt(lst, elt):
    lst.append(elt)
    return lst

lst1 = [0, 1, 2]
lst2 = ajouter_elt(lst1, 3)

print(f'valeur: {lst1} et id: {id(lst1)} et type: {type(lst1)}')
print(f'valeur: {lst2} et id: {id(lst2)} et type: {type(lst2)}')

