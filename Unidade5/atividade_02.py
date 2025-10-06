from abc import ABC, abstractmethod

class MetodoPagamento(ABC):
    def __init__(self, valor: float):
        self.valor = valor

    @abstractmethod
    def pagar(self):
        pass


class CartaoCredito(MetodoPagamento):
    def pagar(self):
        taxa = 0.05
        valor_final = self.valor + (self.valor * taxa)
        print(f"Pagamento por Cartão de Crédito:\nValor Original: R${self.valor:.2f}\nValor Final: R${valor_final:.2f}")


class BoletoBancario(MetodoPagamento):
    def pagar(self):
        desconto = 0.02
        valor_final = self.valor - (self.valor * desconto)
        print(f"Pagamento por Boleto Bancário:\nValor Original: R${self.valor:.2f}\nValor Final: R${valor_final:.2f}")


class Pix(MetodoPagamento):
    def pagar(self):
        valor_final = self.valor
        print(f"Pagamento por Pix:\nValor Original: R${self.valor:.2f}\nValor Final: R${valor_final:.2f}")


# Exemplo de uso
pagamento_cartao = CartaoCredito(100)
pagamento_cartao.pagar()

pagamento_boleto = BoletoBancario(100)
pagamento_boleto.pagar()

pagamento_pix = Pix(100)
pagamento_pix.pagar()