"""Lista simplesmente encadeada (Exercícios 1, 9, 10 e 12).

Decisão de projeto: a lista guarda um ponteiro para a cauda. Com ele, insert_last é O(1); sem ele,
seria preciso percorrer a lista inteira a cada inserção no fim. com_cauda=False desliga o ponteiro
só para medir essa diferença no Exercício 10.
"""
from estruturas.metricas import Metricas


class No:
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def _exigir_indice(index):
    if isinstance(index, bool) or not isinstance(index, int):
        raise TypeError(f"o índice deve ser inteiro, não {type(index).__name__}")


class SinglyLinkedList:
    def __init__(self, valores=(), com_cauda=True, metricas=None):
        self.head = None
        self._tail = None
        self._tamanho = 0
        self._com_cauda = com_cauda
        self.metricas = metricas or Metricas()
        for valor in valores:
            self.insert_last(valor)

    def __len__(self):
        return self._tamanho

    def __iter__(self):
        no = self.head
        while no:
            yield no.value
            no = no.next

    def __str__(self):
        return "[" + " → ".join(str(valor) for valor in self) + "]"

    def __repr__(self):
        return f"SinglyLinkedList({list(self)!r})"

    def is_empty(self):
        return self._tamanho == 0

    # ------------------------------------------------------------ extremidades
    def insert_first(self, value):
        """Novo nó na cabeça. O(1)."""
        self.head = No(value, self.head)
        self.metricas.ligacoes += 2                 # novo.next e head
        if self._tamanho == 0:
            self._tail = self.head
        self._tamanho += 1

    def insert_last(self, value):
        """Novo nó no fim. O(1) com o ponteiro de cauda; O(n) percorrendo, sem ele."""
        novo = No(value)
        if self.head is None:
            self.head = self._tail = novo
        else:
            self._ultimo().next = novo
            self._tail = novo
        self.metricas.ligacoes += 2
        self._tamanho += 1

    def _ultimo(self):
        if self._com_cauda:
            return self._tail
        no = self.head
        while no.next:
            no = no.next
            self.metricas.saltos += 1
        return no

    # ------------------------------------------------------------ por valor
    def search(self, value):
        """Índice da primeira ocorrência de value, ou -1. O(n): só se chega a um nó a partir da cabeça."""
        no, indice = self.head, 0
        while no:
            self.metricas.comparacoes += 1
            if no.value == value:
                return indice
            no, indice = no.next, indice + 1
            self.metricas.saltos += 1
        return -1

    def delete(self, value):
        """Remove a primeira ocorrência de value. Devolve True se removeu, False se não havia. O(n)."""
        anterior, no = None, self.head
        while no:
            self.metricas.comparacoes += 1
            if no.value == value:
                self._desligar(anterior, no)
                return True
            anterior, no = no, no.next
            self.metricas.saltos += 1
        return False

    def _desligar(self, anterior, no):
        if anterior is None:
            self.head = no.next
        else:
            anterior.next = no.next
        if no is self._tail:
            self._tail = anterior
        no.next = None
        self.metricas.ligacoes += 1
        self._tamanho -= 1

    # ------------------------------------------------------------ por posição
    def get(self, index):
        """Valor na posição index. O(index): não há acesso direto como num array."""
        return self._no_em(index, "get").value

    def insert_at(self, index, value):
        """Insere value para que ele fique na posição index (0 ≤ index ≤ len). O(index)."""
        _exigir_indice(index)
        if not 0 <= index <= self._tamanho:
            raise IndexError(f"insert_at({index}): o índice deve estar entre 0 e {self._tamanho} "
                             f"(a lista tem {self._tamanho} elemento(s))")
        if index == 0:
            return self.insert_first(value)
        if index == self._tamanho:
            return self.insert_last(value)
        anterior = self._no_em(index - 1, "insert_at")
        anterior.next = No(value, anterior.next)
        self.metricas.ligacoes += 2
        self._tamanho += 1

    def delete_at(self, index):
        """Remove e devolve o valor da posição index (0 ≤ index < len). O(index)."""
        _exigir_indice(index)
        if self._tamanho == 0:
            raise IndexError(f"delete_at({index}): a lista está vazia")
        if not 0 <= index < self._tamanho:
            raise IndexError(f"delete_at({index}): o índice deve estar entre 0 e {self._tamanho - 1}")
        anterior = None if index == 0 else self._no_em(index - 1, "delete_at")
        no = self.head if anterior is None else anterior.next
        self._desligar(anterior, no)
        return no.value

    def _no_em(self, index, operacao):
        _exigir_indice(index)
        if not 0 <= index < self._tamanho:
            raise IndexError(f"{operacao}({index}): o índice deve estar entre 0 e {self._tamanho - 1}")
        no = self.head
        for _ in range(index):
            no = no.next
            self.metricas.saltos += 1
        return no

    # ------------------------------------------------------------ apoio à partição (Exercício 9)
    def anexar_no(self, no):
        """Religa um nó já existente no fim desta lista, sem criar outro nem copiar o valor. O(1)."""
        no.next = None
        if self.head is None:
            self.head = no
        else:
            self._tail.next = no
        self._tail = no
        self.metricas.ligacoes += 2
        self._tamanho += 1

    def concatenar(self, outra):
        """Liga a cabeça de outra à cauda desta e esvazia outra. O(1) com o ponteiro de cauda."""
        if outra.head is None:
            return
        if self.head is None:
            self.head = outra.head
        else:
            self._tail.next = outra.head
        self._tail = outra._tail
        self._tamanho += outra._tamanho
        self.metricas.ligacoes += 2
        outra.head = outra._tail = None
        outra._tamanho = 0

    def verificar(self):
        """Invariantes: o número de nós alcançáveis é o tamanho, sem ciclo, e a cauda é o último nó."""
        contados, no, ultimo = 0, self.head, None
        while no and contados <= self._tamanho:
            contados, ultimo, no = contados + 1, no, no.next
        cauda_ok = not self._com_cauda or self._tail is ultimo
        return contados == self._tamanho and no is None and cauda_ok
