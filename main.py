#Exercie 1
age = int(input("Quel est votre âge ? "))
membre = input("êtes-vous memebre?(oui/non):") .lower() =="oui"

if age< 18:
    print("Accès refusé")
elif 18 <= age < 21 and not membre:
    print("Accès autorisé , bracelet ROUGE")
elif age >= 21 or (membre and age >=18):
    print("Acceès total , bracelet VERT")       
    
    
 #Exercice2

liste = ["Alice", "BOB", "charlie", "ALICE", "EVE", "ethan"]   
utilisateurs_propres = []
for nom in liste:
    nom_nettoye = nom.strip().lower()
    
    if nom_nettoye =="eve": 
        break
    if nom_nettoye not in utilisateurs_propres:
        utilisateurs_propres.append(nom_nettoye)
        
print(utilisateurs_propres)       


#Exercice3
stock =["Zelda", "Mario" ,"Eden"]

#Ajouter Enock
stock.append("Enock")

#Insérer cyberpunk en index1
stock.insert(1,"cyberprunk")

#supprimer élément index3
del stock[3]
#Trier
stock.sort()
print(stock)

#Exercice4
ogs = [
    "user:admin:fail",
    "user:lucas:success",
    "user:admin:fail",
    "user:admin:fail",
    "user:lucas:fail"
]

stats = {}
blacklist = []

for log in logs:
    _, user, status = log.split(":")
    
    if status == "fail":
        stats[user] = stats.get(user, 0) + 1
        
        if stats[user] == 3:
            blacklist.append(user)

print("Stats :", stats)
print("Blacklist :", blacklist)


#Exercice5
distances = [150, 230, 310, 80]

# Distance totale
distance_totale = sum(distances)

# Consommation
conso_litres = distance_totale * 8 / 100
budget = conso_litres * 1.90

# Pauses tous les 400 km
pauses = distance_totale // 400

print("Distance totale :", distance_totale, "km")
print("Budget carburant :", round(budget, 2), "€")
print("Pauses :", pauses)

#Exercice6
otes_ids = set()
resultats = {"A": 0, "B": 0}

while True:
    identifiant = input("ID électeur (ou 'fin') : ")
    
    if identifiant == "fin":
        break
    
    candidat = input("Vote pour (A/B) : ")
    
    if identifiant in votes_ids:
        print("Déjà voté !")
    else:
        votes_ids.add(identifiant)
        resultats[candidat] += 1
        print("Vote accepté")

print("Résultats :", resultats)

gagnant = max(resultats, key=resultats.get)
print(f"{gagnant} gagne avec {resultats[gagnant]} voix")