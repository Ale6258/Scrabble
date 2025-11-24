import json
import random

            ## la méthode utilisée pour sauvegarder est de créer un nouveau fichier .json pour chaque partie, situé dans le dossier saves
            ## c'est plus facile a répertorier et a utiliser
liste=[]
chemin = r"E:\NSI_FINAL\sauvegarde\saves"

base = {"partie":None,
        "score 1":None,
        "score 2":None,
        "score 3":None,
        "score 4":None,
        "nom 1":None,
        "nom 2":None,
        "nom 3":None,
        "nom 4":None
        }

colonnes=["partie","score 1","score 2","score 3","score 4","nom 1","nom 2","nom 3","nom 4"]

def create_info(mode,liste_infos):                      ##      création des info nécéssaires a la sauvegarde
    mode = str(mode)
    info=[]
    verif = False
    noms=["leo","benoit","alexis","jolan","timothé","tom"]
    if mode == "a":
        verif = True
    elif mode == "m":
        verif = True
    elif mode == "m+":
        verif = True

    if verif == False:
        raise TypeError(f"veuillez entrer come paramètre save('a') ou save('m')")

    if mode == "a":                         ##      entrée automatique selectionnée au hazard
        for n in range(4):
            choix = random.randint(1,300)
            info.append(choix)
        for j in range(4):                  ##      dans une liste de noms
            choix = random.choice(noms)     ##      et un score entre 1 et 299
            noms.remove(choix)
            info.append(choix)

    elif mode == "m":
        for n in range(1,5):                ##      entrée manuelle choisie par l'utilisateur
            try: info.append(int(input("score "+str(n)+": ")))
            except: info.append(None)
        for j in range(1,5):
            try: info.append(str(input("nom "+str(j)+": ")))
            except: info.append(None)
    elif mode == "m+":
        for n in range(8):
            info.append(liste_infos[n])
    return info

def numsav():                               ##      récupération du numéro de la partie
    with open("nb.json",mode="r") as nbf:   ##      dans le fichier "nb.json"
        nb=json.load(nbf)
    with open("nb.json",mode="w") as nbf:
        if nb["nbsav"]>9:
            reset_num()
            return 1
        else:                               ##      on augmente de 1 pour la partie actuelle
            suivant = nb["nbsav"]+1
            json.dump({"nbsav":suivant},nbf)
            return suivant                  ##      on a besoin du numéro de la partie

def save(mode,liste_infos):                 ##      création du fichier de sauvegarde
    info = create_info(mode,liste_infos)
    base["partie"] = numsav()
    for k in range(1,9):
        base[colonnes[k]]=info[k-1]         ##      ajout des infos à la base
    with open(chemin+str(base["partie"])+".json",mode="w") as file:
        json.dump(base,file)                ##      le fichier est créé a l'adresse donnée dans chemin au nom de "saves {numéro de partie}"

def lecture(num):
    liste=[]
    with open(chemin+str(num)+".json",mode="r") as file:
        file = json.load(file)              ##      ouverture et lecture du fichier au numéro souhaité
    for k in range(9):
        liste.append(file[colonnes[k]])

    return liste

def reset_num():
    with open("nb.json",mode="w") as nbf:   ##      reset du nombre de sauvegardes (ce qui a pour effet
        json.dump({"nbsav":1},nbf)          ##      de supprimer les sauvegardes, car quand le programme
                                            ##      sauvegardera il écrira par dessus les précédentes)

