def calcul_ttc(prix_ht, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc

print(calcul_ttc(100))           
print(calcul_ttc(100, 0.055))    
print(calcul_ttc(prix_ht=50, taux=0.1))
def afficher_message(message, prefix="[INFO]"):
    print(f"{prefix} {message}")
afficher_message("Opération réussie")
afficher_message("Erreur", prefix="[ERREUR]")