def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total

print(somme(1, 2))
print(somme(1, 2, 3, 4))
print ("-----")
def produit(*args):
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat
print(produit(2, 3))
print(produit(2, 3, 4, 5))  