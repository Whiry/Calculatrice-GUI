from tkinter import *
from tkinter import ttk


class Calculatrice:
    def __init__(self):
        self.bouton_operations = [
            "7",
            "8",
            "9",
            "4",
            "5",
            "6",
            "1",
            "2",
            "3",
            "0",
            "+",
            "-",
            "*",
            "/",
            "=",
            "C",
        ]
        self.saisie = ""
        self.premier = ""
        self.operateur = ""
        self.resultat = 0
        self.valider = False

    def operation(self, name):
        match name:
            case "+" | "-" | "*" | "/":
                if calculatrice.saisie == "":
                    return
                elif calculatrice.premier:
                    calculatrice.valider = False
                    self.calcul()
                    calculatrice.operateur = name
                    self.afficher()
                else:
                    calculatrice.valider = False
                    calculatrice.operateur = name
                    calculatrice.premier = calculatrice.saisie
                    calculatrice.saisie = ""
                    self.afficher()
            case "7" | "8" | "9" | "4" | "5" | "6" | "1" | "2" | "3" | "0":
                if calculatrice.valider:
                    self.suppression()
                calculatrice.saisie += name
                self.afficher()

            case "=":
                if calculatrice.saisie == "" or calculatrice.premier == "":
                    return
                else:
                    calculatrice.valider = True
                    self.calcul()
            case "C":
                self.suppression()

    def verificateur(self):
        try:
            match calculatrice.operateur:
                case "+":
                    calculatrice.resultat = float(calculatrice.premier) + int(
                        calculatrice.saisie
                    )
                case "-":
                    calculatrice.resultat = float(calculatrice.premier) - int(
                        calculatrice.saisie
                    )
                case "*":
                    calculatrice.resultat = float(calculatrice.premier) * int(
                        calculatrice.saisie
                    )
                case "/":
                    calculatrice.resultat = float(calculatrice.premier) / int(
                        calculatrice.saisie
                    )
            if float(calculatrice.resultat).is_integer():
                calculatrice.resultat = int(calculatrice.resultat)
        except ValueError as e:
            print(f"Erreur: {e}")
        except ZeroDivisionError:
            text_erreur_division_string.set("Vous ne pouvez pas diviser par 0.")
            calculatrice.resultat = ""

    def calcul(self):
        self.verificateur()
        calculatrice.saisie = ""
        calculatrice.premier = str(calculatrice.resultat)
        self.afficher()

    def afficher(self):
        text_premier_string.set(calculatrice.premier)
        text_operation_string.set(calculatrice.operateur)
        text_saisie_string.set(calculatrice.saisie)
        text_resultat_string.set(calculatrice.resultat)

    def suppression(self):
        calculatrice.premier = ""
        calculatrice.operateur = ""
        calculatrice.saisie = ""
        calculatrice.resultat = 0
        calculatrice.valider = False

        text_erreur_division_string.set("")

        self.afficher()


# Initialisation
root = Tk()
root.title("Calculatrice")
root_principal = ttk.Frame(root, padding=(6, 6, 6, 6))
calculatrice = Calculatrice()


NB_COLONNES = 4

# Écran : un cadre à part, posé en ligne 0 au-dessus des boutons.
# Ses labels ont leur propre grille, à l'intérieur du cadre :
# ils ne peuvent plus entrer en conflit avec les cases des boutons.
ecran = ttk.Frame(root_principal, padding=(4, 4, 4, 8))
ecran.grid(row=0, column=0, columnspan=NB_COLONNES, sticky=(W, E))
ecran.columnconfigure(0, weight=1)  # la colonne de l'écran prend toute la largeur
ecran.columnconfigure(1, weight=0)

# Ligne 0 de l'écran : premier nombre et opérateur, en petit, à droite (comme "56 +")
text_premier_string = StringVar()
text_premier = ttk.Label(ecran, textvariable=text_premier_string, anchor=E)
text_premier.grid(row=0, column=0, sticky=(W, E))


text_operation_string = StringVar()
text_operation = ttk.Label(ecran, textvariable=text_operation_string, anchor=E)
text_operation.grid(row=0, column=1, sticky=E, padx=(4, 0))

# Ligne 1 : la saisie en cours, en grand
text_saisie_string = StringVar()
text_saisie = ttk.Label(
    ecran, textvariable=text_saisie_string, anchor=E, font=("Segoe UI", 20)
)
text_saisie.grid(row=1, column=0, columnspan=2, sticky=(W, E))


# Ligne 2 : le résultat
text_resultat_string = StringVar()
text_resultat = ttk.Label(
    ecran, textvariable=text_resultat_string, anchor=E, font=("Segoe UI", 14)
)
text_resultat.grid(row=2, column=0, columnspan=2, sticky=(W, E))

# Ligne 3 : le message d'erreur
text_erreur_division_string = StringVar()
text_erreur_division = ttk.Label(
    ecran, textvariable=text_erreur_division_string, anchor=E
)
text_erreur_division.grid(row=3, column=0, columnspan=2, sticky=(W, E))

# Boutons : décalés d'une ligne (+ 1), parce que la ligne 0 est prise par l'écran
for index, name in enumerate(calculatrice.bouton_operations):
    ligne = index // NB_COLONNES + 1
    colonne = index % NB_COLONNES

    btn = ttk.Button(root_principal, text=name)
    btn.config(command=lambda idx=name: calculatrice.operation(idx))
    btn.grid(row=ligne, column=colonne, sticky=(N, W, E, S), padx=2, pady=2)

# Les colonnes et les lignes de boutons s'agrandissent avec la fenêtre
nb_lignes_boutons = (
    len(calculatrice.bouton_operations) + NB_COLONNES - 1
) // NB_COLONNES
for colonne in range(NB_COLONNES):
    root_principal.columnconfigure(colonne, weight=1)
for ligne in range(1, nb_lignes_boutons + 1):
    root_principal.rowconfigure(ligne, weight=1)

# Grid Root
root_principal.grid(column=0, row=0, sticky=(N, W, E, S))
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)


root.update_idletasks()
root.minsize(root.winfo_reqwidth(), root.winfo_reqheight())

root.mainloop()
