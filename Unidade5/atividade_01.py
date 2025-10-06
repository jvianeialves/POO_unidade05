print("Hello Wolrd")
from abc import ABC, abstractmethod

class CartaoWeb(ABC):
    def __init__(self, destinatario: str):
        self.destinatario = destinatario

    @abstractmethod
    def showMessage(self):
        pass


class DiaDosNamorados(CartaoWeb):
    def __init__(self, destinatario: str):
        super().__init__(destinatario)

    def showMessage(self):
        print(f"Feliz Dia dos Namorados, {self.destinatario}! Que o amor sempre ilumine seu caminho!")


class Natal(CartaoWeb):
    def __init__(self, destinatario: str):
        super().__init__(destinatario)

    def showMessage(self):
        print(f"Feliz Natal, {self.destinatario}! Que seu dia seja cheio de alegria e amor!")


class Aniversario(CartaoWeb):
    def __init__(self, destinatario: str):
        super().__init__(destinatario)

    def showMessage(self):
        print(f"Feliz Aniversário, {self.destinatario}! Que este ano traga muitas realizações e alegrias!")

destinatario = input("Digite o nome do destinatário: ")

cartao: CartaoWeb
cartao = DiaDosNamorados(destinatario)
cartao.showMessage()

print()

cartao = Natal(destinatario)
cartao.showMessage()

print()

cartao = Aniversario(destinatario)
cartao.showMessage()
