etudiants = ["Alice", "Bob", "Charlie"]
print(etudiants)  
etudiants.append("Diana")
print(etudiants) 
etudiants.insert(1, "Eve")  
print(etudiants)  
etudiants.remove("Bob")
print(etudiants)  
dernier = etudiants.pop()
print(dernier)    
print(etudiants)

print(etudiants[0])  
print(etudiants[2])  
print(etudiants[-1]) 
print(etudiants[-2])

notes = [12, 15, 9, 18, 14, 16]
print(notes[1:4])   
print(notes[:3])    
print(notes[3:])    
print(notes[::2])   
print(notes[::-1])

classe = [
    ["Alice", 20, 15.5],
    ["Eve", 19, 14.0],
    ["Charlie", 21, 16.5]
]
classe.append(["Diana", 22, 13.0])
print(classe)
for index, (nom, age, note) in enumerate(classe, start=1):
    print(f"Étudiant {index} : {nom} ({age} ans) - note {note}")

age_charlie = classe[2][1]
print(age_charlie)  
classe[2][2] = 17.0  
print(classe[2])

import copy
classe.sort(key=lambda ligne: ligne[2], reverse=True)
print("Classe triée par note décroissante :", classe)
somme_notes = 0
for ligne in classe:
    somme_notes += ligne[2]
moyenne = somme_notes / len(classe)
print(f"Moyenne de la classe : {moyenne:.2f}")
print("-" * 30)
nom_recherche = input("Entrez le nom de l'étudiant à rechercher : ").strip().lower()
trouve = None
for nom, age, note in classe:
    if nom.lower() == nom_recherche:
        trouve = (nom, age, note)
        break
if trouve:
    print(f"Trouvé : {trouve[0]}, {trouve[1]} ans, note {trouve[2]}")
else:
    print("Étudiant non trouvé.")
resultat_next = next((ligne for ligne in classe if ligne[0].lower() == nom_recherche), None)
print("Résultat avec next() :", resultat_next)
print("-" * 30)
classe_copie = classe[:]  
classe_copie[0][1] = 99   
print("Original après modif de la copie superficielle :", classe[0])  
classe_profonde = copy.deepcopy(classe)
classe_profonde[0][1] = 25
print("Original après deepcopy :", classe[0])     
print("Copie profonde :", classe_profonde[0])      
print("-" * 30)
classe_dicts = [
    {"nom": nom, "age": age, "note": note}
    for nom, age, note in classe
]
print("Liste de dictionnaires :", classe_dicts)
print("Premier étudiant (nom) :", classe_dicts[0]["nom"])

import pprint
nouveaux_etudiants = [
    ["Karim", 20, 14.5],
    ["Salma", 21, 16.0]
]
classe.extend(nouveaux_etudiants)
bonnes_notes = [note for _, _, note in classe if note >= 15]
print("Notes >= 15 :", bonnes_notes)
print("\nAffichage structuré avec pprint :")
pprint.pprint(classe)

