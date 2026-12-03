def ajouter_elt(lst=[0,1,2], elt=3):
 lst.append(elt)
 return lst

lst1 = [0, 1, 2]
lst2 = ajouter_carac(lst1, "e")

print(f'valeur: {lst1} et id: {id(lst1)} et type: {type(lst1)}')
print(f'valeur: {lst2} et id: {id(lst2)} et type: {type(lst2)}')

print(ajouter_carac())