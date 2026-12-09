"""Lista duplamente encadeada e Deque (Exercício 11).

Decisões de projeto:
- Dois nós sentinela fixos, cabeça e cauda, que nunca guardam valor. Todo nó real tem prev e next
  preenchidos, então inserir e remover nas pontas é sempre o mesmo código, sem casos especiais
  para a lista vazia ou com um elemento.
- Remover de uma estrutura vazia levanta EstruturaVaziaError (subclasse de IndexError) com o nome
  da operação. Não devolvo None, que poderia ser um valor guardado.
- O nó removido tem prev e next zerados: uma referência antiga a ele não alcança mais a lista.
"""
from estruturas.metricas import Metricas


class EstruturaVaziaError(IndexError):
    """Remoção ou consulta numa lista ou deque sem elementos."""


class NoDuplo:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value=None):
        self.value = value
        self.prev = self.next = None


class DoublyLinkedList:
    def __init__(self, valores=(), metricas=None):
        self._cabeca, self._cauda = NoDuplo(), NoDuplo()      # sentinelas
        self._cabeca.next, self._cauda.prev = self._cauda, self._cabeca
        self._tamanho = 0
        self.metricas = metricas or Metricas()
        for valor in valores:
            self.insert_last(valor)

    def __len__(self):
        return self._tamanho

    def __iter__(self):
        no = self._cabeca.next
        while no is not self._cauda:
            yield no.value
            no = no.next

    def __reversed__(self):
        no = self._cauda.prev
        while no is not self._cabeca:
            yield no.value
            no = no.prev

    def __str__(self):
        return "[" + " ⇄ ".join(str(valor) for valor in self) + "]"

    def is_empty(self):
        return self._tamanho == 0

    def _inserir_entre(self, value, anterior, seguinte):
        """O(1): quatro ponteiros, independentemente do tamanho da lista."""
        novo = NoDuplo(value)
        novo.prev, novo.next = anterior, seguinte
        anterior.next = seguinte.prev = novo
        self.metricas.ligacoes += 4
        self._tamanho += 1

    def _remover(self, no, operacao):
        if self._tamanho == 0:
            raise EstruturaVaziaError(f"{operacao}(): a estrutura está vazia")
        no.prev.next, no.next.prev = no.next, no.prev
        no.prev = no.next = None
        self.metricas.ligacoes += 2
        self._tamanho -= 1
        return no.value

    def insert_first(self, value):
        self._inserir_entre(value, self._cabeca, self._cabeca.next)

    def insert_last(self, value):
        self._inserir_entre(value, self._cauda.prev, self._cauda)

    def delete_first(self):
        return self._remover(self._cabeca.next, "delete_first")

    def delete_last(self):
        return self._remover(self._cauda.prev, "delete_last")

    def first(self):
        if self._tamanho == 0:
            raise EstruturaVaziaError("first(): a estrutura está vazia")
        return self._cabeca.next.value

    def last(self):
        if self._tamanho == 0:
            raise EstruturaVaziaError("last(): a estrutura está vazia")
        return self._cauda.prev.value

    def verificar(self):
        """Invariantes: para todo nó, no.next.prev is no; ida e volta contam o tamanho; sentinelas nas pontas."""
        ida, no = 0, self._cabeca
        while no is not self._cauda and ida <= self._tamanho + 1:
            if no.next is None or no.next.prev is not no:
                return False
            no, ida = no.next, ida + 1
        volta, no = 0, self._cauda
        while no is not self._cabeca and volta <= self._tamanho + 1:
            if no.prev is None or no.prev.next is not no:
                return False
            no, volta = no.prev, volta + 1
        return (ida - 1 == volta - 1 == self._tamanho and self._cabeca.prev is None and self._cauda.next is None)


class Deque:
    """Deque sobre a DoublyLinkedList: cada método é uma chamada O(1) às pontas da lista."""

    def __init__(self, valores=(), metricas=None):
        self._lista = DoublyLinkedList(valores, metricas)

    @property
    def metricas(self):
        return self._lista.metricas

    def __len__(self):
        return len(self._lista)

    def __iter__(self):
        return iter(self._lista)

    def __str__(self):
        return str(self._lista)

    def is_empty(self):
        return self._lista.is_empty()

    def insert_left(self, value):
        self._lista.insert_first(value)

    def insert_right(self, value):
        self._lista.insert_last(value)

    def remove_left(self):
        return self._renomear(self._lista.delete_first, "remove_left")

    def remove_right(self):
        return self._renomear(self._lista.delete_last, "remove_right")

    def peek_left(self):
        return self._renomear(self._lista.first, "peek_left")

    def peek_right(self):
        return self._renomear(self._lista.last, "peek_right")

    @staticmethod
    def _renomear(operacao, nome):
        """A mensagem de erro cita o método do Deque que o usuário chamou, não o da lista por baixo."""
        try:
            return operacao()
        except EstruturaVaziaError:
            raise EstruturaVaziaError(f"{nome}(): o deque está vazio") from None

    def verificar(self):
        return self._lista.verificar()
