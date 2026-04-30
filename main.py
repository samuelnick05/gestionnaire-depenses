import json 
import os
from datetime import datetime 
import pandas as pd
import matplotlib.pyplot as plt


#liste pour stocker depenses

nom_save= "sauvegarde.json"
if os.path.exists(nom_save):
    with open(nom_save,"r",encoding="utf-8") as save:
        try:
            depenses =json.load(save)
        except json.JSONDecodeError:
            print("Impossible de lire le fichier")
            depenses=[]
else:
    depenses=[]

#----FONCTIONS----

        # FONCTION UTILITAIRE

def charger_dataframe():
    dataframe=pd.DataFrame(depenses)
    if not dataframe.empty:
        dataframe["date"]=pd.to_datetime(dataframe["date"],format="%d/%m/%Y")
    return dataframe

def sauvegarder():
    with open("sauvegarde.json","w",encoding="utf-8") as save:
                json.dump(depenses,save,indent=4,ensure_ascii=False)


def demander_float():
    while True:
        try:
             mont = float(input("Entrez le montant de la dépense : "))
             return mont
        except ValueError:
                print("Entrez un REEL")

def demander_date():
    while True:
        udate=input("Entrez la date de la depense (format JJ/MM/AAAA): ")
        try:
            date=datetime.strptime(udate,"%d/%m/%Y")
            return date
        except ValueError:
            print("Format incorrect!! veuillez utilisez ce format JJ/MM/AAAA(12/12/2012)")

       
        # FONCTION METIER 

def ajouter_depense():
    nom = input("Entrez le libéllé de la dépense (ex :'Achat de riz') : ")
    montant=demander_float()
    categorie = input("Entrez la categorie(nourriture,transport, loisirs,etc...)")
    date =demander_date()
    nouvelle_depense ={"nom":nom,"montant":montant,"categorie":categorie,"date":date.strftime("%d/%m/%Y")}
    depenses.append(nouvelle_depense)

    sauvegarder()

    

def afficher_depenses():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        for postion,achat in enumerate(depenses,start=1):
         print(f"{postion }-{achat['nom']}:{achat['montant']} FCFA :{achat['categorie']} : {achat['date']}")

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
    print("Liste des depenses vidée")
    sauvegarder()

def modifier_depenses():
    while True:
        try:
            index = int(input("Entrez l'index de l'element que vous souhaitez modifier de la liste : ")) - 1
            if 0 <= index<len(depenses):
                    nom = input("Entrez le  nouveau libéllé de la dépense (ex :'Achat de riz') : ")
                    montant = demander_float()
                    categorie = input("Entrez la nouvelle categorie(nourriture,transport, loisirs,etc...): ")
                    date =demander_date()
                    depenses[index]={"nom":nom,"montant":montant,"categorie":categorie,"date":date.strftime("%d/%m/%Y")}
                    break
            else:
             print("Element inexistant")
            
        except ValueError:
            print("Entrez un ENTIER")

    sauvegarder()
    

def total_depenses():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        total = sum(achat["montant"] for achat in depenses)
        print(f"Le montant total des dépenses est {total} FCFA")


def total_par_categorie ():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        df=charger_dataframe()
        resultat= df.groupby('categorie',as_index=False)['montant'].sum()
        resultat.index=resultat.index + 1
        print(resultat.to_string(index=False))

def depense_moyenne():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        df=charger_dataframe()
        resultat = df['montant'].mean()
        print(f"La depense moyenne est de {resultat:.2f}")

def depense_par_jour():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        df=charger_dataframe()
        resultat=df.groupby('date')['montant'].sum()
        resultat.index=resultat.index.strftime("%d/%m/%Y")
        print(resultat)

def graph_montant_par_categorie():
    if not depenses:
        print("La liste des depenses est vide ")
    else:
        df=charger_dataframe()
        data=df.groupby('categorie')['montant'].sum()
        data.sort_values().plot.bar()
        plt.title('Depenses par categorie')
        plt.ylabel('Montant')
        plt.xlabel('Categorie')
        plt.xticks(rotation =45)
        plt.tight_layout()
        plt.show()

    


#-----------MENU PRINCIPAL-------------------
print("-------BIENVENUE DANS L'APPLICATION DE GESTIONNAIRE DES DEPENSES")

print("-----Entrez 1 pour ajouter une depense-----")
print("-----Entrez 2 pour modifier une depense-----")
print("-----Entrez 3 pour supprimer une depense-----")
print("-----Entrez 4 pour afficher les depenses-----")
print("-----Entrez 5 pour afficher le total des depenses-----")
print("-----Entrez 6 pour supprimer toutes les depenses-----")
print("-----Entrez 7 pour afficher le total par categorie -----")
print("-----Entrez 8 pour afficher la depense moyenne-----")
print("-----Entrez 9 pour afficher les depenses par jour-----")
print("-----Entrez 10 pour afficher le graphe des montants par categorie -----")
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
        elif(choix==7):
            total_par_categorie()
        elif(choix==8):
            depense_moyenne()
        elif(choix==9):
            depense_par_jour()
        elif(choix==10):
            graph_montant_par_categorie()
        elif(choix==99):
            sauvegarder()
            print("FIN")
            break
        else:
            print("Choix indisponible")
    except ValueError:
        print("Entrez un ENTIER")


                
