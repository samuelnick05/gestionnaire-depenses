Gestionnaire de Dépenses Personnel 





Ce projet est une application console en Python permettant de suivre et de gérer ses dépenses quotidiennes. Les données sont sauvegardées localement dans un fichier JSON pour être conservées d'une session à l'autre.



✨ Fonctionnalités

L'application offre un système complet de gestion (CRUD) :



Ajout de dépenses : Saisie d'un libellé et d'un montant (en FCFA).



Modification : Mise à jour d'une dépense existante via son index.



Suppression sélective : Retrait d'un élément précis de la liste.



Visualisation : Affichage numéroté de toutes les dépenses enregistrées.



Calcul du total : Somme automatique de toutes les dépenses.



Réinitialisation : Possibilité de vider toute la liste en un clic.



Persistance des données : Sauvegarde automatique dans un fichier sauvegarde.json.



🛠️ Concepts Techniques Utilisés

Ce script met en pratique plusieurs concepts importants de la programmation Python :



Gestion des fichiers : Utilisation du module json pour le stockage et de os pour vérifier l'existence du fichier.



Robustesse (Try/Except) : Gestion des erreurs de saisie (ValueError) pour éviter que le programme ne plante si l'utilisateur tape du texte au lieu d'un nombre.



Boucles infinies contrôlées : Utilisation de while True avec return ou break pour forcer des saisies valides.



Énumération : Utilisation de enumerate(start=1) pour un affichage plus naturel pour l'utilisateur.



🚀 Installation et Utilisation

Prérequis : Avoir Python installé sur votre machine.



Lancement :



Bash

python main.py

Navigation : Utilisez les chiffres du menu pour naviguer (ex: 1 pour ajouter, 99 pour quitter).



📁 Structure du Projet

main.py : Le script principal contenant toute la logique.



sauvegarde.json : (Généré automatiquement) Fichier de stockage des données.



📝 Exemple d'utilisation

Plaintext

\-------BIENVENUE DANS L'APPLICATION DE GESTIONNAIRE DES DEPENSES

\-----Entrez 1 pour ajouter une depense-----

...

\-----Entrez le numero de l'operation souhaitez-----

1

Entrez le libéllé de la dépense (ex :'Achat de riz') : Sac de riz

Entrez le montant de la dépense : 25000

💡 Pistes d'amélioration futures

Ajouter des catégories (Nourriture, Transport, Loisirs).



Ajouter une date automatique pour chaque dépense.



Générer un petit rapport exportable en format CSV.



Auteur : Able Nick Samuel



Version : 1.0

