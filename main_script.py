#importation des modules

from tkinter import*
from home_page import*
import random               #ne pas oublier les cas de +50 pour la fonction verif autres mots
from verification_system import points, point_seul

#définition des variables

liste_lettres = [ chr(k+97) for k in range(26)]
liste_image_2 = [f"pyimage{i}" for i in range(18, 70, 2)]
liste_image_3 = [f"pyimage{i}" for i in range(70, 122, 2)]
liste_image_spécial = [f"pyimage{i}" for i in range(2, 14, 2)]

if systeme == "Francais":
    pieces_depart = ("a","a","a","a","a","a","a","a","a","b","b","c","c","d","d","d","e","e","e","e","e","e","e","e","e","e","e","e","e","e","e","f","f","g","g","h","h","i","i","i","i","i","i","i","i","j","k","l","l","l","l","l","m","m","m","n","n","n","n","n","n","o","o","o","o","o","o","p","p","q","r","r","r","r","r","r","s","s","s","s","s","s","t","t","t","t","t","t","u","u","u","u","u","u","v","v","w","x","y","z")
    pieces_partie = list(pieces_depart)

elif systeme == "Anglais":
    pieces_depart = ("a","a","a","a","a","a","a","a","a","b","b","c","c","d","d","d","e","e","e","e","e","e","e","e","e","e","e","e","f","f","g","g","g","h","h","i","i","i","i","i","i","i","i","i","j","k","l","l","l","l","m","m","n","n","n","n","n","n","o","o","o","o","o","o","o","o","p","p","q","r","r","r","r","r","r","s","s","s","s","t","t","t","t","t","t","u","u","u","u","v","v","w","w","x","y","y","z")
    pieces_partie = list(pieces_depart)

listerouge = [[0, 0], [0, 7], [0, 14], [7, 0], [7, 7], [7, 14], [14, 0], [14, 7], [14, 14]]
listeorange = [[1, 1], [1, 13], [13, 1], [13, 13], [2, 2], [2, 12], [12, 2], [12, 12], [3, 3], [3, 11], [11, 3], [11, 11], [4, 4], [4, 10], [10, 4], [10, 10]]
listebleue = [[1, 5], [1, 9], [5, 1], [5, 5], [5, 9], [5, 13], [9, 1], [9, 5], [9, 9], [9, 13],[13, 5], [13, 9]]
listebleuec = [[3, 0], [11 ,0], [6 ,2], [8, 2], [0, 3], [7, 3], [14, 3], [2, 6], [6, 6], [8, 6], [12, 6], [3, 7], [11, 7], [2, 8], [6, 8], [8, 8], [12, 8], [0, 11], [7, 11], [14, 11], [6, 12], [8, 12], [3, 14], [11, 14]]
point = [ 1 , 3 , 3 , 2 , 1 , 4 , 2 , 4 , 1 , 8 , 10 , 1 , 2 , 1 , 1 , 3 , 10, 1 , 1 , 1 , 1 , 4 , 10 , 10 , 10 , 10]
score = [[0] for k in range(4)]

alphabet = liste_lettres
monovariant = 0
tour = 0
matrice = []
pieces_pioche = []
memoire = []
changement_lettres = []
liste_changement_lettres = []
liste_image = []
pioche = []

#définition des fonctions

def damier():
    for x in range(15): #cadriage principal en vert
        ligne=[]
        for y in range(15):
            ligne.append(Button(fenetre , height=40, width=40 , image = photo_V)) #création des widgets esclaves
        matrice.append(ligne)

    for i in range(15):
        for j in range(15):
            matrice[i][j].grid(row = i,column=j)        #Positionement des boutons + attribution fonction
            matrice[i][j].configure(command=lambda x=matrice[i][j], i=i, j=j:damier_attribution(x, i, j))

    for k in listerouge: #cases MT
        matrice[k[1]][k[0]].configure(image=photo_MT)

    for k in listeorange: #cases MD
        matrice[k[1]][k[0]].configure(image=photo_MD)

    for k in listebleue: #cases LT
        matrice[k[1]][k[0]].configure(image=photo_LT)

    for k in listebleuec: #cases LD
        matrice[k[1]][k[0]].configure(image=photo_LD)

    matrice[7][7].configure(image=photo_Mid) #case milieu

def configurer_chevalet(num_joueur):
    scores = [score_j1, score_j2, score_j3, score_j4]
    noms = [nom_1, nom_2, nom_3, nom_4]
    positions = [0, 3, 6, 9]

    score_joueur = scores[num_joueur - 1]
    nom_joueur = noms[num_joueur - 1]
    position_row = positions[num_joueur - 1]

    score_joueur.set(nom_joueur + "   score: 0")
    Label(textvariable=score_joueur).grid(row=position_row, column=15, columnspan=16)

    pioche_joueur = []

    for k in range(1, 8):
        pioche_joueur.append(Button(fenetre, height=40, width=40, image=point_interro, command=''))

    for index, widget in enumerate(pioche_joueur):
        widget.grid(row=index // 4 + position_row + 1, column=index % 4 + 15)

    for k in range(7):
        x = random.choice(pieces_partie)
        pieces_partie.remove(x)
        photo = lettre_vers_image(x)
        if num_joueur!=1:
            pioche_joueur[k].configure(command=lambda x=pioche_joueur[k]: chevalet_attribution(x), image=photo, state=DISABLED)
        else:
            pioche_joueur[k].configure(command=lambda x=pioche_joueur[k]: chevalet_attribution(x), image=photo)

    pioche.append(pioche_joueur)

    Button(fenetre, height=40, width=40, image=logo_pioche, command=change_lettres).grid(row=position_row + 2, column=18)

def boutons():
    validation = Button(fenetre, text="Valider votre mot", command=verification,width=25)
    validation.grid(row=12, column=15, columnspan=18)

    fin_partie = Button(fenetre, text="fin partie",command=demande_fin,width=12)
    fin_partie.grid(row=13,column=13,columnspan=14)

    quitter = Button(fenetre, text="Quitter", command=fenetre.destroy,width=12)
    quitter.grid(row=14, column=13,columnspan=14)

    passer_tour = Button(fenetre, text="Passer tour", command=lambda x=[]: change_tour(x),width=12) #Création de tous les boutons utiles pour interagire
    passer_tour.grid(row=13, column=17, columnspan=18)

    admin_b = Button(fenetre, text="Mode admin", command=admin,width=12)
    admin_b.grid(row=14, column=17, columnspan=18)

def damier_attribution(x, i, j):
    global memoire #Cette liste stocke les images des lettres quand le joueur veut les positionner

    picture_current = x.cget('image')

    if memoire!=[]:                                         #Si le joueur à une lettre en main
        if memoire[0]!="pyimage14" or "pyimage121":                         #Une lettre différente d'un point d'interogation
            if picture_current in liste_image_spécial:      #Si il veut poser la lettre sur une case libre
                x.configure(image=memoire)                  #Alors la lettre est posée
                memoire=[]
    else:
        memoire.append(picture_current)                     #Si le joueur n'a pas de lettre en main
        if picture_current in liste_image_spécial:          #Si la lettre qu'il veut prendre est un élement du plateau alors il ne peut pas
            memoire=[]
        else:                                               #Si la lettre qu'il veut prendre n'est pas un élement du plateau
            if [i, j] in listerouge:
                x.configure(image="pyimage4")
            elif [i, j] in listeorange:
                x.configure(image="pyimage2")
            elif [i, j] in listebleue:
                x.configure(image="pyimage10")              #Alors on configure le plateau pour qu'il retrouve l'image de la case qui était recouverte par la lettre prise par le joueur
            elif [i, j] in listebleuec:
                x.configure(image="pyimage8")
            elif i==7 and j==7:
                x.configure(image="pyimage6")
            else:
                x.configure(image="pyimage12")

def chevalet_attribution(x):
    global memoire, changement_lettres, liste_changement_lettres

    picture_current = x.cget('image')

    if changement_lettres==True and memoire==[]: #Le joueur peut séléctionner les lettre à échanger mais aussi reposer en meme temps celles placé sur le damier (facilité les interactions / fluidité)
        if picture_current!="pyimage14" and "pyimage121":
            if  picture_current not in liste_image_3: #Pour ne pas poser une lettre qui est selectionner pour la pioche
                liste_changement_lettres.append(x)
                x.configure(image = image1_vers_image2(picture_current)) #Permet de changer le couleur d'une lettre (comme ca le joueur sais qu'il la sélectioné pour la pioche)
            else:
                x.configure(image = image2_vers_image1(picture_current)) #Meme chose mais desélectionne de la pioche
                liste_changement_lettres.remove(x)
    else:
        if memoire==[]:
            if picture_current!="pyimage14" and picture_current!="pyimage121":
                memoire.append(picture_current)     #Prend une lettre du chevalet en main et remplace par un point d'interogation
                x.configure(image=point_interro)
        else:
            if picture_current=="pyimage14" or picture_current=="pyimage121":
                x.configure(image=memoire)          #Permet de poser la lettre en main sur le chevalet que si la place est libre
                memoire=[]

def chevalet():
    if choix=="2 joueurs":
        configurer_chevalet(1)
        configurer_chevalet(2)

    elif choix=="3 joueurs":
        configurer_chevalet(1)
        configurer_chevalet(2)
        configurer_chevalet(3)            #Permet la création du bon nombre de chevalets en fonction de la sélection du nombre de joueurs

    else:
        configurer_chevalet(1)
        configurer_chevalet(2)
        configurer_chevalet(3)
        configurer_chevalet(4)
    
def verification_1_mot():
    global monovariant, pioche1, pioche2, memoire, liste_a_modifie, score
    lettres_images=[]
    x_co=[]
    y_co=[]
    liste_co=[]
    liste_co_image=[]
    teste_ligne=True
    teste_colonne=True      #Définitions des variables
    teste_espace=True
    teste_millieu=False
    mot=[]
    score_en_cour=0
    liste_a_modifie=[]

    if memoire==[]: #On peut valider un mot que si la main est vide
        for i in range(15):
            for j in range(15):
                co=[]
                co_image=[]
                image=matrice[i][j].cget('image')
                if image != "pyimage2" and image != "pyimage4" and image != "pyimage6" and image != "pyimage8" and image != "pyimage10" and image != "pyimage12":      #on détermine les coordonées de touts les images type lettre
                    liste_a_modifie.append(matrice[i][j])
                    lettres_images.append(image)
                    x=i
                    y=j
                    x_co.append(x)
                    y_co.append(y)
                    co.append(x)
                    co.append(y)                #On ajoutes diverses données dans des listes qui seront utiles dans la suite de la fonction
                    liste_co.append(co)
                    co_image.append(x)
                    co_image.append(y)
                    co_image.append(image)
                    liste_co_image.append(co_image)


        for k in range(len(x_co)-1):        #Verivie que les lettres soit soit sur la meme ligne soit sur la meme colonne
            if x_co[k]!=x_co[k+1]:
                teste_ligne=False               #si les lettres sont sur la meme ligne teste_ligne = 0
            if y_co[k]!=y_co[k+1]:
                teste_colonne=False             #si les lettres sont sur la meme colonne teste_colonne = 0



        if (teste_ligne==True or teste_colonne==True) and (teste_ligne!=True or teste_colonne!=True): #on teste si les lettres sont alignées et qu'il y en ai plus qu'une soit un "XOR"
            if teste_colonne==True:
                for k in range(len(x_co)-1):
                    if x_co[k+1]-x_co[k]!=1:        #on verifie si il y a un ou des espaces entre les lettres quand elles sont sur la meme colonne en bref si il n'y a pas despaces les co x formes une suite arithmétique de r=1
                        teste_espace=False
            else:
                for k in range(len(y_co)-1):
                    if y_co[k+1]-y_co[k]!=1:        #on verifie si il y a un ou des espaces entre les lettres quand elles sont sur la meme ligne en bref si il n'y a pas despaces les co y formes une suite arithmétique de r=1
                        teste_espace=False
            if teste_espace==True:                  #Le mot ne peut pas etre valide s'il y a des espaces
                for k in liste_co:
                    if k==[7, 7]:
                        teste_millieu=True

                if teste_millieu==True:             #Pour la verification du premier mot le mot doit passé par le milieu
                    for k in lettres_images:
                        mot.append(image_vers_lettre(k)) #On traduit les images vers des lettres
                    mot = ''.join(mot)
                    score_en_cour=points(mot)   #On joint la liste de lettre et on verifie le mot

                    if score_en_cour!=0:
                        for k in liste_co_image:
                            if (k[0]==3 and k[1]==7) or (k[0]==11 and k[1]==7) or (k[0]==7 and k[1]==3) or (k[0]==7 and k[1]==11): #On verifie si une lettre est posée sur une case spéciale LD
                                score_en_cour = score_en_cour + point[alphabet.index(image_vers_lettre(k[2]))]

                        score_en_cour = score_en_cour*2 #Le premier mot compte double

                        if len(x_co)==7:
                            score_en_cour = score_en_cour + 50 #Si toutes les lettres sont posées score + 50

                        for k in liste_a_modifie:
                            k.configure(state = DISABLED) #On bloque les boutons du mot validé

                        score[tour][0] = score[tour][0] + score_en_cour #On met à jour le score

                        monovariant=1 #Pour passer au type de verification géneral

                        change_tour(liste_a_modifie)

                    else:
                        message_erreur("Ce mot ne peut pas etre joué au scrabble !")
                else:
                    message_erreur("Une lettre du mot doit etre situé au milieu !")
            else:
                message_erreur("Les espaces ne sont pas admis !")                       #Differents messages d'erreurs par rapport aux confogurations non valides
        else:
            message_erreur("Le placement des lettres ne forme pas un mot !")
    else:
        message_erreur("Vous avez une lettre en main !")

def verification_autres_mot():
    global memoire, tour, pioche, liste_a_modifie, score
    x_co=[]
    y_co=[]
    liste_co=[]
    teste_ligne=True
    teste_colonne=True
    teste_case_desacriver=False
    teste_espace=True                       #Définitions des variables
    lettres_mot_principal=[]
    mot_principal=[]
    liste_a_modifie=[]
    teste_score=True

    if memoire==[]: #On peut valider un mot que si la main est vide
        for i in range(15):
            for j in range(15):
                co=[]
                image=matrice[i][j].cget('image')
                statu=matrice[i][j].cget('state')
                if image != "pyimage2" and image != "pyimage4" and image != "pyimage6" and image != "pyimage8" and image != "pyimage10" and image != "pyimage12" and statu=="normal":
                    lettres_mot_principal.append(image)
                    x_co.append(i)
                    y_co.append(j)
                    co.append(i)                    #On ajoute a des listes des valeurs utiles dans la suite de la fonction
                    co.append(j)
                    liste_co.append(co)
                    liste_a_modifie.append(matrice[i][j])

        if liste_a_modifie!=[]: #On ne peut pas verifier si il n'y a pas de lettres posées
            for k in range(len(x_co)-1):
                if x_co[k]!=x_co[k+1]:
                    teste_ligne=False
                if y_co[k]!=y_co[k+1]:              #On teste si les lettre sont soit sur la meme ligne soit sur la meme colonne ou les deux (cas len = 1)
                    teste_colonne=False

            if teste_ligne==True or teste_colonne==True:

                if teste_colonne==True:
                    y=y_co[0]                   #On defini une valeur de repere qui ne bouge pas en fonction du placement ligne ou colonne (utile pour la suite)

                if teste_ligne==True:
                    x=x_co[0]

                for k in liste_co:

                        try:bas_image=matrice[k[0]+1][k[1]].cget('image')
                        except: bas_image="pyimage2"
                        try:haut_image=matrice[k[0]-1][k[1]].cget('image')
                        except: haut_image="pyimage2"
                        try:droite_image=matrice[k[0]][k[1]+1].cget('image')        #On verifie que le mot soit rataché à un autre mot deja présent (try pour eviter erreur bord de plateau)
                        except: droite_image="pyimage2"
                        try:gauche_image=matrice[k[0]][k[1]-1].cget('image')
                        except:gauche_image="pyimage2"


                        try:bas_statu=matrice[k[0]+1][k[1]].cget('state')
                        except:bas_statu="normal"
                        try:haut_statu=matrice[k[0]-1][k[1]].cget('state')
                        except: haut_statu="normal"
                        try:droite_statu=matrice[k[0]][k[1]+1].cget('state')        #On verifie que le statut du mot sur lequel s'apui le nouveau mot soit bien DISABLED
                        except: droite_statu="normal"
                        try:gauche_statu=matrice[k[0]][k[1]-1].cget('state')
                        except: gauche_statu="normal"

                        if bas_image not in liste_image_spécial and bas_image!="normal":
                            teste_case_desacriver=True

                        elif haut_image not in liste_image_spécial and haut_statu!="normal":
                            teste_case_desacriver=True                                              #On fait le test pour tous les cotés de chaque lettres qui on etait posées lors du tour

                        elif droite_image not in liste_image_spécial and droite_statu!="normal":
                            teste_case_desacriver=True

                        elif gauche_image not in liste_image_spécial and gauche_statu!="normal":
                            teste_case_desacriver=True


                if teste_case_desacriver==True: #Si le mot ne s'appui pas sur un mot deja présent et validé la configuration n'est pas valide

                    if teste_colonne==True:
                        for k in range(x_co[0],x_co[-1]):
                            if matrice[k][y].cget('image') in liste_image_spécial:
                                teste_espace=False
                                                                #On cherche à voir si il y a un ou des espaces entre les lettres posées lors du tour ( en parcourant toutes les cases entre la premeire est la derniere lettre )
                    elif teste_ligne==True:
                        for k in range(y_co[0],y_co[-1]):
                            if matrice[x][k].cget('image') in liste_image_spécial:
                                teste_espace=False

                    if teste_espace==True: #S'il y a un espace entre les lettres posées lors du tour la configuration n'est pas valide

                        if len(lettres_mot_principal)==1: #Si le joueur a posé une seule lettre

                            debut_mot_1 = matrice[x][y]
                            debut_mot_2 = matrice[x][y]
                            liste_co_mot_1 = []             #Définitions variables utiles pour cette partie de la fonction
                            liste_co_mot_2 = []
                            soustraction_1 = 0
                            soustraction_2 = 0

                            if matrice[x-1][y].cget('image') not in liste_image_spécial: #Si il y a une lettre à la position [x-1][y]

                                while matrice[x-soustraction_1][y].cget('image') not in liste_image_spécial:
                                    debut_mot_1 = matrice[x-soustraction_1][y]
                                    soustraction_1 = soustraction_1 + 1                 #On remonte jusqu'a qu'il n'y est plus de lettre pour remonter au début du mot
                                soustraction_1 = soustraction_1 - 1

                            else:
                                debut_mot_1 = matrice[x][y] #Sinon le début du mot c'est la premiere lettre posée


                            if matrice[x][y-1].cget('image') not in liste_image_spécial:

                                while matrice[x][y-soustraction_2].cget('image') not in liste_image_spécial:
                                    debut_mot_2 = matrice[x][y-soustraction_2]
                                    soustraction_2 = soustraction_2 + 1                                         #Meme chose que precedement mais pour les colonnes au lieu des lignes
                                soustraction_2 = soustraction_2 - 1

                            else:
                                debut_mot_2 = matrice[x][y]


                            lettres_mot_1 = [] #On peut former que deux nouveaux mots quand on pose une seule lettre
                            lettres_mot_2 = []
                            addition_1 = 1
                            addition_2 = 1

                            try:

                                while debut_mot_1.cget('image') not in liste_image_spécial:
                                    lettres_mot_1.append(debut_mot_1.cget('image'))
                                    debut_mot_1 = matrice[x-soustraction_1+addition_1][y]               #On descend du début du mot jusqu'a la fin pour lister les lettres le constituant
                                    liste_co_mot_1.append([x-soustraction_1+addition_1-1, y]) #On liste les coordonnées des lettres pour le systéme de score avec les cases spéciales
                                    addition_1 = addition_1 + 1

                                while debut_mot_2.cget('image') not in liste_image_spécial:
                                    lettres_mot_2.append(debut_mot_2.cget('image'))
                                    debut_mot_2 = matrice[x][y-soustraction_2+addition_2]               #Meme chose mais pour les colonnes au lieu des lignes
                                    liste_co_mot_2.append([x, y-soustraction_2+addition_2-1])
                                    addition_2 = addition_2 + 1

                            except:
                                None

                            print(liste_co_mot_1, liste_co_mot_2) ###ICI
                            mot_1 = []
                            mot_2 = []

                            if len(lettres_mot_1)>1 and len(lettres_mot_2)>1: #Cas de figure ou on a de nouveaux mots formés

                                for k in lettres_mot_1:
                                    mot_1.append(image_vers_lettre(k)) #On traduit les images vers des lettres
                                mot_1 = ''.join(mot_1)
                                score_1=points(mot_1) #On joint la liste pour formetr un mot et on le verifie

                                for k in lettres_mot_2:
                                    mot_2.append(image_vers_lettre(k)) #idem
                                mot_2 = ''.join(mot_2)
                                score_2=points(mot_2)

                                if score_1!=0 and score_2!=0: #Si les mots sont validés

                                        score[tour][0] = score[tour][0] + score_1 + score_2

                                        liste_a_modifie[0].configure(state = DISABLED) #On met à jour le score, configure en DISABLED la lettre posée et change de tour

                                        change_tour(liste_a_modifie)

                                else:
                                    message_erreur("Ce mot ne peut pas etre joué au scrabble !")

                            elif len(lettres_mot_1)>1: #Meme chose mais qu'on forme qu'un mot sur une ligne

                                for k in lettres_mot_1:
                                    mot_1.append(image_vers_lettre(k))
                                mot_1 = ''.join(mot_1)
                                score_1=points(mot_1)

                                if score_1!=0:  ####

                                    score[tour][0] = score[tour][0] + score_1



                                    for k in liste_a_modifie:
                                        k.configure(state = DISABLED)

                                    change_tour(liste_a_modifie)

                                else:
                                    message_erreur("Ce mot ne peut pas etre joué au scrabble !")

                            elif len(lettres_mot_2)>1: #Meme chose mais qu'on forme qu'un mot sur une colonne

                                for k in lettres_mot_2:
                                    mot_2.append(image_vers_lettre(k))
                                mot_2 = ''.join(mot_2)
                                score_1=points(mot_2)

                                if score_1!=0:

                                    score[tour][0] = score[tour][0] + score_1 ######



                                    for k in liste_a_modifie:
                                        k.configure(state = DISABLED)

                                    change_tour(liste_a_modifie)

                                else:
                                    message_erreur("Ce mot ne peut pas etre joué au scrabble !")

                        elif teste_colonne==True: #Test pour plusieurs lettres en configuration colonne

                            score_1=[]
                            x = x_co[0]
                            liste_co_mot_principale = []    #Vu precedement
                            liste_co_mots_secondaires = []
                            debut_mot = matrice[x][y]
                            soustraction = 0

                            if matrice[x-1][y].cget('image')!="pyimage2" and matrice[x-1][y].cget('image')!="pyimage4" and matrice[x-1][y].cget('image')!="pyimage6" and matrice[x-1][y].cget('image')!="pyimage8" and matrice[x-1][y].cget('image')!="pyimage10" and matrice[x-1][y].cget('image')!="pyimage12":

                                while matrice[x-soustraction][y].cget('image')!="pyimage2" and matrice[x-soustraction][y].cget('image')!="pyimage4" and matrice[x-soustraction][y].cget('image')!="pyimage6" and matrice[x-soustraction][y].cget('image')!="pyimage8" and matrice[x-soustraction][y].cget('image')!="pyimage10" and matrice[x-soustraction][y].cget('image')!="pyimage12":
                                    debut_mot = matrice[x-soustraction][y]
                                    soustraction = soustraction + 1             #Vu precedement
                                soustraction = soustraction - 1

                            else:
                                debut_mot = matrice[x][y]

                            lettres_mot = []
                            addition = 1

                            try:
                                while debut_mot.cget('image')!="pyimage2" and debut_mot.cget('image')!="pyimage4" and debut_mot.cget('image')!="pyimage6" and debut_mot.cget('image')!="pyimage8" and debut_mot.cget('image')!="pyimage10" and debut_mot.cget('image')!="pyimage12":
                                    lettres_mot.append(debut_mot.cget('image'))
                                    debut_mot = matrice[x-soustraction+addition][y]
                                    liste_co_mot_principale.append([x-soustraction+addition-1, y]) #Vu precedement
                                    addition = addition + 1
                            except:
                                None
                            mot = []
                            print(liste_co_mot_principale)###ICI

                            for k in lettres_mot:
                                mot.append(image_vers_lettre(k))
                            mot = ''.join(mot)
                            score_1.append(points(mot)) #Vu precedement

                            liste_mots=[]

                            rang = -1
                            liste_co_provisoire = []

                            for k in liste_co: #On vas chercher tous les nouveau mots possiblement créée (meme principe que pour le mot principale mais pour l'axe opposé donc ligne)
                                rang = rang + 1
                                liste_co_mots_secondaires.insert(rang, liste_co_provisoire)
                                liste_co_provisoire = []

                                x = k[0]
                                y = k[1]
                                soustraction = 0

                                if matrice[x][y-1].cget('image')!="pyimage2" and matrice[x][y-1].cget('image')!="pyimage4" and matrice[x][y-1].cget('image')!="pyimage6" and matrice[x][y-1].cget('image')!="pyimage8" and matrice[x][y-1].cget('image')!="pyimage10" and matrice[x][y-1].cget('image')!="pyimage12":
                                    while matrice[x][y-soustraction].cget('image')!="pyimage2" and matrice[x][y-soustraction].cget('image')!="pyimage4" and matrice[x][y-soustraction].cget('image')!="pyimage6" and matrice[x][y-soustraction].cget('image')!="pyimage8" and matrice[x][y-soustraction].cget('image')!="pyimage10" and matrice[x][y-soustraction].cget('image')!="pyimage12":
                                        debut_mot = matrice[x][y-soustraction]
                                        soustraction = soustraction + 1
                                    soustraction = soustraction - 1

                                else:
                                    debut_mot = matrice[x][y]

                                lettres_mot = []
                                addition = 1

                                while debut_mot.cget('image')!="pyimage2" and debut_mot.cget('image')!="pyimage4" and debut_mot.cget('image')!="pyimage6" and debut_mot.cget('image')!="pyimage8" and debut_mot.cget('image')!="pyimage10" and debut_mot.cget('image')!="pyimage12":
                                    lettres_mot.append(debut_mot.cget('image'))
                                    if y-soustraction+addition!=15:
                                        debut_mot = matrice[x][y-soustraction+addition]
                                        liste_co_provisoire.append([x, y-soustraction+addition-1])
                                        addition = addition + 1
                                    else:
                                        break
                            #Seule différences par rapport au fonctionement pour le mot principal, ici on repete l'operation en fonction du nombre de lettre posées, en effet à chaque foi qu'on pose une lettre cela peut créer un npuveau mot.

                            print(liste_co_mots_secondaires)###ICI

                            if len(lettres_mot)!=1:

                                mot = []

                                for k in lettres_mot:
                                    mot.append(image_vers_lettre(k))
                                mot = ''.join(mot)

                                liste_mots.append(mot)

                            if len(liste_mots)!=0:
                                for k in liste_mots:
                                    score_1.append(points(k))

                            for k in score_1:
                                if k==0:
                                    teste_score=False

                            if teste_score==True:

                                score_tot = 0

                                for k in score_1:
                                    score_tot = score_tot + k

                                score[tour][0] = score[tour][0] + score_tot ######



                                for k in liste_a_modifie:
                                    k.configure(state= DISABLED)

                                change_tour(liste_a_modifie)

                            else:
                                message_erreur("Ce mot ne peut pas etre joué au scrabble !")

                        elif teste_ligne==True: #Meme principe que pour le teste_colonne mais pour les lignes, les index seront donc inversés, pas besoin d'explication suplémentaires

                            score_1=[]
                            liste_co_mot_principale = []
                            liste_co_mots_secondaires = []
                            y = y_co[0]
                            debut_mot = matrice[x][y]
                            soustraction = 0

                            if matrice[x][y-1].cget('image')!="pyimage2" and matrice[x][y-1].cget('image')!="pyimage4" and matrice[x][y-1].cget('image')!="pyimage6" and matrice[x][y-1].cget('image')!="pyimage8" and matrice[x][y-1].cget('image')!="pyimage10" and matrice[x][y-1].cget('image')!="pyimage12":

                                while matrice[x][y-soustraction].cget('image')!="pyimage2" and matrice[x][y-soustraction].cget('image')!="pyimage4" and matrice[x][y-soustraction].cget('image')!="pyimage6" and matrice[x][y-soustraction].cget('image')!="pyimage8" and matrice[x][y-soustraction].cget('image')!="pyimage10" and matrice[x][y-soustraction].cget('image')!="pyimage12":
                                    debut_mot = matrice[x][y-soustraction]
                                    soustraction = soustraction + 1
                                soustraction = soustraction - 1

                            else:
                                debut_mot = matrice[x][y]

                            lettres_mot = []
                            addition = 1

                            try:
                                while debut_mot.cget('image')!="pyimage2" and debut_mot.cget('image')!="pyimage4" and debut_mot.cget('image')!="pyimage6" and debut_mot.cget('image')!="pyimage8" and debut_mot.cget('image')!="pyimage10" and debut_mot.cget('image')!="pyimage12":
                                    lettres_mot.append(debut_mot.cget('image'))
                                    debut_mot = matrice[x][y-soustraction+addition]
                                    liste_co_mot_principale.append([x, y-soustraction+addition-1])
                                    addition = addition + 1
                            except:
                                None

                            mot = []
                            print(liste_co_mot_principale)###ICI

                            for k in lettres_mot:
                                mot.append(image_vers_lettre(k))
                            mot = ''.join(mot)
                            score_1.append(points(mot))

                            liste_mots=[]
                            rang = -1
                            liste_co_provisoire = []

                            for k in liste_co:
                                rang = rang + 1
                                liste_co_mots_secondaires.insert(rang, liste_co_provisoire)
                                liste_co_provisoire = []

                                x = k[0]
                                y = k[1]
                                soustraction = 0

                                if matrice[x-1][y].cget('image')!="pyimage2" and matrice[x-1][y].cget('image')!="pyimage4" and matrice[x-1][y].cget('image')!="pyimage6" and matrice[x-1][y].cget('image')!="pyimage8" and matrice[x-1][y].cget('image')!="pyimage10" and matrice[x-1][y].cget('image')!="pyimage12":

                                    while matrice[x-soustraction][y].cget('image')!="pyimage2" and matrice[x-soustraction][y].cget('image')!="pyimage4" and matrice[x-soustraction][y].cget('image')!="pyimage6" and matrice[x-soustraction][y].cget('image')!="pyimage8" and matrice[x-soustraction][y].cget('image')!="pyimage10" and matrice[x-soustraction][y].cget('image')!="pyimage12":
                                        debut_mot = matrice[x-soustraction][y]
                                        soustraction = soustraction + 1
                                    soustraction = soustraction - 1

                                else:
                                    debut_mot = matrice[x][y]

                                lettres_mot = []
                                addition = 1

                                while debut_mot.cget('image')!="pyimage2" and debut_mot.cget('image')!="pyimage4" and debut_mot.cget('image')!="pyimage6" and debut_mot.cget('image')!="pyimage8" and debut_mot.cget('image')!="pyimage10" and debut_mot.cget('image')!="pyimage12":
                                    lettres_mot.append(debut_mot.cget('image'))
                                    if x-soustraction+addition!=15:
                                        debut_mot = matrice[x-soustraction+addition][y]
                                        liste_co_provisoire.append([x-soustraction+addition, y])
                                        addition = addition + 1
                                    else:
                                        break

                            print(liste_co_mots_secondaires)###ICI

                            if len(lettres_mot)!=1:

                                mot = []

                                for k in lettres_mot:
                                    mot.append(image_vers_lettre(k))
                                mot = ''.join(mot)

                                liste_mots.append(mot)

                            if len(liste_mots)!=0:
                                for k in liste_mots:
                                    score_1.append(points(k))

                            for k in score_1:
                                if k==0:
                                    teste_score=False

                            if teste_score==True:

                                score_tot = 0

                                for k in score_1:
                                    score_tot = score_tot + k

                                score[tour][0] = score[tour][0] + score_tot #####


                                for k in liste_a_modifie:
                                    k.configure(state= DISABLED)

                                change_tour(liste_a_modifie)

                            else:
                                message_erreur("Ce mot ne peut pas etre joué au scrabble !")
                    else:
                        message_erreur("Il ne doit pas y avoir d'espace dans le mot !")
                else:
                    message_erreur("Votre mot doit s'appuyer sur un mot deja présent sur le damier")
            else:
                message_erreur("Le placement des lettres ne forme pas un mot !")
        else:
            message_erreur("Le placement des lettres ne forme pas un mot !")
    else:
        message_erreur("Vous avez une lettre en main !")

def verification():
    if monovariant==0:
        verification_1_mot()
    else:                           #Fonction permettant la passage du systéme de verification pour le premier mot de la partie à celui pour les autres mots
        verification_autres_mot()

def lettre_vers_image(x):
    return liste_image[liste_lettres.index(x)]

def image_vers_lettre(x):
    return liste_lettres[liste_image_2.index(x)]

def image1_vers_image2(x):
    return liste_image_3[liste_image_2.index(x)]        #Fonctions qui permettent la pérmutation d'image à une autre ou lettre à image sur la base de listes indéxées

def image2_vers_lettre(x):
    return liste_lettres[liste_image_3.index(x)]

def image2_vers_image1(x):
    return liste_image_2[liste_image_3.index(x)]

def message_erreur(x):
    erreur=Tk()
    erreur.title("Erreur")
    erreur.resizable(width=False, height=False)
    zone_texte_erreur = Label(erreur,text = x, fg ='red', height = 5,width = 60,bg = 'black') #Fonction message d'erreur type qu'on peut appeler avec "x" pour le message que l'on veut
    zone_texte_erreur.grid(column=1, row=1)
    erreur.after(2500, erreur.destroy)
    erreur.mainloop()

def change_lettres():
    global changement_lettres, liste_changement_lettres

    if changement_lettres==True: #Peremet le bon fonctionement du bouton pioche (si on clic dessus et qu'il est activé cela change le tour sinon cela active la pioche)
        lettre_pose=True

        for k in range(7):
            if pioche[tour][k].cget('image')=='pyimage14':  #Verifie que toutes les lettres soit posées dans le chevalet ou sur le plateau
                lettre_pose=False

        if lettre_pose==True: #Si le joeur n'a pas de lettre en main on peut passer le tour

            if len(liste_changement_lettres)!=0: #Ne change pas de tour si on a pas sélectionné de lettres avec le bouton pioche

                for k in liste_changement_lettres:

                    if len(pieces_partie)>0:

                        pieces_partie.append(image2_vers_lettre(k.cget('image')))
                        x=random.choice(pieces_partie)
                        pieces_partie.remove(x)                     #S'occupe d'échanger les lettre sélectionnés par la pioche (elles seront bleu)
                        photo = lettre_vers_image(x)

                    else:
                        message_erreur("La pioche est vide !")

                    k.configure(image = photo)

                    liste_changement_lettres=[]

                changement_lettres=False

                change_tour(["" for k in range(8)])
            else:
                changement_lettres=False
        else:
            message_erreur("Reposé toute vos lettres")
    else:
        changement_lettres=True

def change_tour(y):
    global tour

    lettre_pose = True
    compteur = 0
    compteur_vide = 0
    test = True 

    actualise()

    for k in range(7):
        if pioche[tour][k].cget('image') in liste_image_3:
            test = False
        if pioche[tour][k].cget('image')=='pyimage14':
            compteur += 1
            lettre_pose = False  

    if test:

        for k in range(7):
                if pioche[tour][k].cget('image') == 'pyimage14':
                    if len(pieces_partie)>0:
                        x = random.choice(pieces_partie)
                        pieces_partie.remove(x)
                        photo = lettre_vers_image(x)                        #Redonne des lettres en fonction des lettre utilisés lors du tour
                    else:
                        photo = "pyimage121"
                    pioche[tour][k].configure(image = photo)

                                #Verifie que toutes les lettres soit posées dans le chevalet ou sur le plateau

        if compteur == len(y):
            lettre_pose = True


        if lettre_pose: #On peut seuleument changer de tour si on a plus de lettre en main

            if choix == "2 joueurs":
                if tour == 0:
                    tour_suivant = 1
                else:
                    tour_suivant = 0
            elif choix == "3 joueurs":
                if tour == 0:
                    tour_suivant = 1
                elif tour == 1:
                    tour_suivant = 2
                else:                       #Verifie le joueur qui joue et le nombre de joeure dans la partie pour déterminer le prochain à jouer
                    tour_suivant = 0
            else:
                if tour == 0:
                    tour_suivant = 1
                elif tour == 1:
                    tour_suivant = 2
                elif tour == 2:
                    tour_suivant = 3
                else:
                    tour_suivant = 0

            for l in range(7):
                if pioche[tour][l].cget("image")=="pyimage121":  ## si le joueur qui doit jouer n'a que des "pyimage121" c'est qu'il n'y a
                    compteur_vide=compteur_vide+1                ## plus de lettres dans son chevalet ni dans la pioche donc fin de partie, contage des points

                if compteur_vide ==7:

                    fin_partie(False)

            for k in range(7):
                pioche[tour][k].configure(state = DISABLED)             #Désactive le chevalet du joueur qui vient de finir son tour
                pioche[tour_suivant][k].configure(state = ACTIVE)       #Active le chevalet du joueur qui va jouer

            tour=tour_suivant
        else: 
            message_erreur("Reposez toute vos lettres")
    else:
        message_erreur("Reposez toute vos lettres")


def fin_partie(declanché):
    score_donné=0
    lettre=""
    points=0
    if declanché==False:
        if choix=="2 joueurs":                                                      ## si il n'y a que 2 joueurs, il faut attribuer les points du chevalet de l'autre joueur
            for k in range(7):                                                      ## a celui qui a posé toutes ses lettres en premier
                if pioche[tour-1][k].cget('image')!='pyimage121':
                    lettre=image_vers_lettre(pioche[tour-1][k].cget("image"))
                    points=points+int(point_seul(lettre))

        if choix=="3 joueurs":                                                      ## meme chose mais pour 3 joueurs
            for nb_j in range(1,3):
                for k in range(7):
                    if pioche[tour-nb_j][k].cget('image')!='pyimage121':
                        lettre=image_vers_lettre(pioche[tour-nb_j][k].cget("image"))
                        points=points+point_seul(lettre)

        if choix=="4 joueurs":                                                      ## meme chose mais pour 4 joueurs
            for nb_j in range(1,4):
                for k in range(7):
                    if pioche[tour-nb_j][k].cget('image')!='pyimage121':
                        lettre=pioche[tour-nb_j][k].cget("image")
                        points=points+point_seul(lettre)

    if choix=="2 joueurs":                                                          ## sauvegarde des points en fonction du nombre de joueurs, les scores sont ensuite retrouvables dans l'acceuil
        score[tour][0]=score[tour][0]+points
        save("m+",[score[0][0],score[1][0],None,None,nom_1,nom_2,None,None])
    elif choix=="3 joueurs":
        score[tour][0]=score[tour][0]+points
        save("m+",[score[0][0],score[1][0],score[2][0],None,nom_1,nom_2,nom_3,None])
    else:
        score[tour][0]=score[tour][0]+points
        save("m+",[score[0][0],score[1][0],score[2][0],score[3][0],nom_1,nom_2,nom_3,nom_4])
    fenetre.destroy()


def demande_fin():                                                  ##fenetre pour que le joueur confirme qu'il arrete la partie
    demande = Tk()
    demande.title("Etes vous sur ?")
    texte_d = Label(demande,text="Etes vous sur ?\nEn procédant de cette manière vous ne receverez pas les points sur les chevalets de vos adversaires !")
    texte_d.grid(column=0,columnspan=2,row=0)
    oui = Button(demande,text="oui",command=lambda x=True:fin_partie(x))    ##ce paramettre permet d'éviter l'ajout des points des autres chevalets a son score
    oui.grid(column=0,row=1)
    non = Button(demande,text="non",command=demande.destroy)
    non.grid(column=1,row=1)
    demande.after(6000,demande.destroy)

    demande.mainloop()

def admin():
    admin_button = []
    for r in range(0,26):
        admin_button.append(Button(fenetre, height=40, width=40 , image = liste_image[r]))
        admin_button[r].grid(row=int(r/3), column= 19+r-int(r/3)*3)                         #Fonction admin (à retirer version final ou mettre systéme de code ?) permettant d'avoir toutes les lettres
    for r in range(0,26):
        admin_button[r].configure(command =lambda x=admin_button[r]:clic_admin(x))

def clic_admin(x):
    global memoire
    memoire=[]                          #Fonction clic admin qui permet de renter une lettre en mémoire pour ensuite la poser avec damier_attribution() eviter avec chevalet_attribution()
    memoire.append(x.cget('image'))

def actualise():
    global score
    try:
        score_j1.set(nom_1+"  score: "+str(score[0][0]))
    except:None
    try:
        score_j2.set(nom_2+"  score: "+str(score[1][0]))
    except:None                                             #Fonction qui permet d'actualiser le score des joueurs
    try:
        score_j3.set(nom_3+"  score: "+str(score[2][0]))
    except:None
    try:
        score_j4.set(nom_4+"  score: "+str(score[3][0]))
    except:None

#création de l'objet principal

fenetre = Tk()
fenetre.title("scrable")
fenetre.resizable(width=False, height=False)

#création des text variables

score_j1=StringVar()
score_j2=StringVar()
score_j3=StringVar()                #Variables pour les scores des joueurs
score_j4=StringVar()

#création/imporation des images

from tkinter import PhotoImage

photo_MD = PhotoImage(file=r"C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\mot_double.png").subsample(20, 20)
photo_MT = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\mot_triple.png").subsample(20, 20)
photo_Mid = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\milieu_damier.png").subsample(20, 20)
photo_LD = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\lettre_double.png").subsample(20, 20)
photo_LT = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\lettre_triple.png").subsample(20, 20)
photo_V = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\case_verte.png").subsample(20, 20)
point_interro = PhotoImage(file = "C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\point_interrogation.png").subsample(1, 2)
logo_pioche = PhotoImage(file='C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\pioche.png').subsample(2, 2)
liste_image= [PhotoImage(file='C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\lettre_'+m+'.png').subsample(1,2) for m in alphabet]
liste_image_couleur= [PhotoImage(file='C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\lettre_couleur_'+m+'.png').subsample(1,2) for m in alphabet]
piece_manquante= PhotoImage(file='C:\\Users\\Alexis\\Documents\\NSI_FINAL\\images\\lettre_vide.png')

#programme principal

damier()
chevalet()
boutons()

#ouvre le gestionnaire d'évènements

fenetre.mainloop()
