class Calculatrice:
    def __init__(self, addition, soustraction, multiplication, division):
        self.addition = addition
        self.soustraction = soustraction
        self.multiplication = multiplication
        self.division = division

    def add(self, a, b):
        return a + b

    def sou(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        return a / b


OPERATION = {
    "addition": "+",
    "soustraction": "-",
    "multiplication": "*",
    "division": "/",
}


def fonction_calcul():

    cal = Calculatrice(
        OPERATION["addition"],
        OPERATION["soustraction"],
        OPERATION["multiplication"],
        OPERATION["division"],
    )
    try:
        num_1 = int(input("Entrer un nombre: "))
        choice_operation = input("Choisissez: +, -, *, /: ")
        num_2 = int(input("Entrer un deuxieme nombre: "))

        match choice_operation:
            case cal.addition:
                calcul = cal.add(num_1, num_2)
                print(calcul)
            case cal.soustraction:
                calcul = cal.sou(num_1, num_2)
                print(calcul)
            case cal.multiplication:
                calcul = cal.mul(num_1, num_2)
                print(calcul)
            case cal.division:
                calcul = cal.div(num_1, num_2)
                print(calcul)
    except ZeroDivisionError:
        print("Vous ne pouvez pas diviser par 0.")


fonction_calcul()
