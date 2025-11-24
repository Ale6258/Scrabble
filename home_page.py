from tkinter import*
import webbrowser
from save import*

fenetre =Tk()
fenetre.title("Scrabble")


def lien(url):
    webbrowser.open_new(url)

def jeu():
    global nom_1, nom_2, nom_3, nom_4, choix, clicked, clicked_1, systeme, fenetre
    nom_1 = n1.get()
    nom_2 = n2.get()
    nom_3 = n3.get()
    nom_4 = n4.get()

    choix = clicked.get()
    systeme = clicked_1.get()
    fenetre.destroy()

options_1 = ["Francais", "Anglais"]
options=["2 joueurs", "3 joueurs", "4 joueurs"]

clicked_1 = StringVar(fenetre)
clicked_1.set(options_1[0])

clicked = StringVar(fenetre)
clicked.set(options[0])


def registre():
    ligne=[]
    hliste=[]
    matrice=[]
    fenetre2=Tk()
    fenetre2.title("Historique")
    fenetre2.geometry("1225x500")
    ligne.append(Label(fenetre2,text="partie",bg="brown",height=2,width=10,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Nom du Joueur 1",bg="brown",height=2,width=23,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Score du Joueur 1",bg="brown",height=2,width=17,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Nom du Joueur 2",bg="brown",height=2,width=23,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Score du Joueur 2",bg="brown",height=2,width=17,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Nom du Joueur 3",bg="brown",height=2,width=23,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Score du Joueur 3",bg="brown",height=2,width=17,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Nom du Joueur 4",bg="brown",height=2,width=23,anchor="w",bd=1,relief="solid"))
    ligne.append(Label(fenetre2,text="Score du Joueur 4",bg="brown",height=2,width=17,anchor="w",bd=1,relief="solid"))
    matrice.append(ligne)
    for k in range (20):
        try:
            hliste.append(lecture(k))
        except:
            None
    for k in range(len(hliste)):
        ligne=[]
        ligne.append(Label(fenetre2,text=str(hliste[k][0]),bg="DarkOrange4",height=2,width=10,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][5]),bg="dark green",height=2,width=23,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][1]),bg="dark green",height=2,width=17,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][6]),bg="forest green",height=2,width=23,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][2]),bg="forest green",height=2,width=17,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][7]),bg="olive drab",height=2,width=23,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][3]),bg="olive drab",height=2,width=17,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][8]),bg="limegreen",height=2,width=23,anchor="w",bd=1,relief="solid"))
        ligne.append(Label(fenetre2,text=str(hliste[k][4]),bg="limegreen",height=2,width=17,anchor="w",bd=1,relief="solid"))
        matrice.append(ligne)
    for k in range(len(matrice)):
        for n in range(9):
            matrice[k][n].grid(row=k+1,column=n)
    fenetre2.mainloop



options=["2 joueurs", "3 joueurs", "4 joueurs"]

clicked = StringVar(fenetre)
clicked.set(options[0])

regle=Label(fenetre,text="REGLES :\nChaque joueur a sept lettres et pose tour à tour une ou plusieurs lettres pour former de nouveaux mots sur la grille, horizontalement ou verticalement. Ils peuvent également passer leur tour.\nLe premier mot doit faire au moins deux lettres et recouvrir la case centrale. Les mots suivants doivent s'appuyer sur des mots déjà placés, à la manière des mots croisés.\nLe score d'un coup est calculé en additionnant la valeur de toutes les lettres des nouveaux mots formés.\nSi une lettre est posé sur une case Lettre double ou Lettre triple, sa valeur est logiquement doublé ou triplé, c'est la même chose pour les cases concernant les mots entiers.\nPlacer 7 lettres sur le plateau donne 50 points bonus, on appelle ça faire un Scrabble.\n\nRETROUVEZ TOUTES LES REGLES EN CLIQUANT DESSUS !\n Bon jeu !",height=10,width=150,bg="olive drab",fg="light grey",justify=CENTER)
regle.bind("<Button-1>",lambda e: lien("E:\\NSI_FINAL\\Rules_page\\Règles du scrabble - site.html"))
quitter=Button(fenetre,bg="forest green",fg="black",text="Quitter",command=fenetre.destroy)
historique=Button(fenetre,bg="forest green",fg="black",text="Historique",command=registre)
image1=Button(fenetre,height=200,width=450,bg="forest green")
image2=Button(fenetre,height=200,width=450,bg="forest green")

regle.grid(row=1,columnspan=3)
quitter.grid(row=7,column=2)
historique.grid(row=7,column=0)

n1 = StringVar(fenetre)
n2 = StringVar(fenetre)
n3 = StringVar(fenetre)
n4 = StringVar(fenetre)

nom_1 = Entry(fenetre,bg="forest green",fg="black", textvariable=n1).grid(row=2, column=1)
nom_2 = Entry(fenetre,bg="forest green",fg="black", textvariable=n2).grid(row=3, column=1)
nom_3 = Entry(fenetre,bg="forest green",fg="black", textvariable=n3).grid(row=4, column=1)
nom_4 = Entry(fenetre,bg="forest green",fg="black", textvariable=n4).grid(row=5, column=1)


choix = OptionMenu(fenetre, clicked, *options).grid(row=5, column=2)
systeme = OptionMenu(fenetre, clicked_1, *options_1).grid(row=5, column=0)

jouer = Button(fenetre,bg="forest green",fg="black", text="Jouer", command=jeu).grid(row=6, column=1)




fenetre.mainloop()

