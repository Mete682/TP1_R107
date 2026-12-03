L1 = [0]*3
L1[1] = 1
print(f'valeur: {L1} et id: {id(L1)}')
for i in range(len(L1)):
    print(f'type: {type(L1[i])} et id: {id(L1[i])}')

machaine = "machaine"
print(f'valeur: {machaine} et id: {id(machaine)} et type: {type(machaine)}')

for i, c in enumerate(machaine):
    print(f'caractere [{i}]: {c} type: {type(c)} et id: {id(c)}')