
from tkinter import *
from home_page import systeme 


def verification(mot):

    mot1 = mot.upper()+"\n"

    if systeme == "Francais":
        if mot1 in liste:
            return True,mot1,mot
        else:
            return False,mot1,mot
    elif systeme =="Anglais":
        if mot1 in liste_en:
            return True,mot1,mot
        else:
            return False,mot1,mot

def points(mot):
    verif, mot1, mot = verification(mot)
    points=0
    if systeme == "Francais":
        if verif == True:
            for lettre in mot:
                indexe = alphabet_fr.index(lettre)
                points = points+point_fr[indexe]
            return points
        else:
            points=0
            return points
    elif systeme == "Anglais":
        if verif == True:
            for lettre in mot:
                indexe = alphabet_en.index(lettre)
                points = points+point_en[indexe]
            return points
        else:
            points=0
            return points

def point_seul(mot):
    points=0
    if systeme == "Francais":
        for lettre in mot:
            indexe = alphabet_fr.index(lettre)
            points = points+point_fr[indexe]
        return points
    elif systeme == "Anglais":
        for lettre in mot:
            indexe = alphabet_en.index(lettre)
            points = points+point_en[indexe]
        return points


file = open("C:\\Users\\Alexis\\Documents\\NSI_FINAL\\lui.txt","r",encoding = "latin1")
liste = file.readlines()
file.close()

file = open("C:\\Users\\Alexis\\Documents\\NSI_FINAL\\dictionary.txt","r",encoding = "latin1")
liste_en = file.readlines()
file.close()

alphabet_fr = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
point_fr    = [ 1 , 3 , 3 , 2 , 1 , 4 , 2 , 4 , 1 , 8 , 10 , 1 , 2 , 1 , 1 , 3 , 10, 1 , 1 , 1 , 1 , 4 , 10 , 10 , 10 , 10]

alphabet_en = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
point_en    = [ 1 , 3 , 3 , 2 , 1 , 4 , 2 , 4 , 1 , 8 , 5 , 1 , 2 , 1 , 1 , 2 , 10, 1 , 1 , 1 , 1 , 4 , 4 , 8 , 4 , 10]




