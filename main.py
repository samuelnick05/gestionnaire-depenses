import json 
import os

#liste pour stocker depenses

nom_save= "sauvegarde.json"
if os.path.exists(nom_save):
    with open("sauvegarde.json","r",encoding="utf-8") as save:
        try:
            depenses =json.load(save)
        except json.JSONDecodeError:
            print("Impossible de lire le fichier")
            depenses=[]
else:
    depenses=[]

#----FONCTIONS----
def sauvegarder():
    with open("sauvegarde.json","w",encoding="utf-8") as save:
                json.dump(depenses,save,indent=4,ensure_ascii=False)


def demander_float():
    while True:
        try:
             mont = float(input("Entrez le montant de la dépense :"))
             return mont
        except ValueError:
                print("Entrez un REEL")

     
def ajouter_depense():
    nom = input("Entrez le libéllé de la dépense (ex :'Achat de riz') : ")
    montant=demander_float()
    nouvelle_depense ={"nom":nom,"montant":montant}
    depenses.append(nouvelle_depense)

    sauvegarder()

    

def afficher_depenses():
    for postion,achat in enumerate(depenses,start=1):
        print(f"{postion }-{achat['nom']}:{achat['montant']} FCFA ")

def supprimer_depense():
    while True:
        try:
            index = int(input("Entrez l'index de l'element que vous souhaitez supprimer de la liste :")) - 1
            if 0 <= index<len(depenses):
                 del depenses[index]
                 break
            else:
                print("Element inexistant")

           
        except ValueError:
            print("Entrez un ENTIER")

    sauvegarder()

    
def vider_depenses():
    depenses.clear()
    sauvegarder()

def modifier_depenses():
    while True:
        try:
            index = int(input("Entrez l'index de l'element que vous souhaitez modifier de la liste :")) - 1
            if 0 <= index<len(depenses):
                    nom = input("Entrez le  nouveau libéllé de la dépense (ex :'Achat de riz') : ")
                    montant = demander_float()
                    depenses[index]={"nom":nom,"montant":montant}
                    break
            else:
             print("Element inexistant")
            
        except ValueError:
            print("Entrez un ENTIER")

    sauvegarder()
    

    


def total_depenses():
    
    total = sum(achat["montant"] for achat in depenses)
    print(f"Le montant total des dépenses est {total} FCFA")


#-----------MENU PRINCIPAL-------------------
print("-------BIENVENUE DANS L'APPLICATION DE GESTIONNAIRE DES DEPENSES")

print("-----Entrez 1 pour ajouter une depense-----")
print("-----Entrez 2 pour modifier une depense-----")
print("-----Entrez 3 pour supprimer une depense-----")
print("-----Entrez 4 pour afficher les depenses-----")
print("-----Entrez 5 pour afficher le total des depenses-----")
print("-----Entrez 6 pour supprimer toutes les depenses-----")
print("-----Entrez 99 pour fermer le gestionnaire-----")


while True:
    
    try:

        choix = int(input("-----Entrez le numero de l'operation souhaitez-----\n"))

        if(choix==1):
         ajouter_depense()
        elif(choix==2):
            modifier_depenses()
        elif(choix==3):
            supprimer_depense()
        elif(choix==4):
            afficher_depenses()
        elif(choix==5):
            total_depenses()
        elif(choix==6):
            vider_depenses()
        elif(choix==99):
            sauvegarder()
            print("FIN")
            break
        else:
            print("Choix indisponible")
    except ValueError:
        print("Entrez un ENTIER")


                
