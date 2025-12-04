def test_locale():
    message = "Je suis locale"
    print(message)

test_locale()
#print(message)
print("--------")
compteur = 0

def incrementer():
    global compteur
    compteur += 1

incrementer()
incrementer()
print(compteur)

print(" bon pratique")

def incrementer(valeur):
    return valeur + 1

compteur = incrementer(compteur)
print(compteur)