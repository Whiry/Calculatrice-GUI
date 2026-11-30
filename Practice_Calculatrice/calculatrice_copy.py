from tkinter import *
from tkinter import ttk


class Calculatrice:
    def __init__(self):
        self.operations = {
            "+": self.addition,
            "-": self.soustraction,
            "*": self.multiplication,
            "/": self.division,
        }

    def addition(self, a, b):
        return a + b

    def soustraction(self, a, b):
        return a - b

    def multiplication(self, a, b):
        return a * b

    def division(self, a, b):
        return a / b

    def calcul(self, op, a, b):
        if op not in self.operations:
            raise ValueError(f"{op} n'est pas pris en charge.")
        action = self.operations[op]
        return action(a, b)


if __name__ == "__main__":
    calculatrice = Calculatrice()
    try:
        num_1 = float(input("Entrer un nombre: "))
        operateur = input("Choisissez: +, -, *, /: ")
        num_2 = float(input("Entrer un deuxieme nombre: "))

        resultat = calculatrice.calcul(operateur, num_1, num_2)
        print(resultat)
    except ZeroDivisionError:
        print("Vous ne pouvez pas diviser par 0.")
    except ValueError as erreur:
        print(erreur)
