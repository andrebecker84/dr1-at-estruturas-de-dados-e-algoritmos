"""Pilha e fila de capacidade fixa sobre um array (Exercícios 5, 6 e 12).

Invariantes:
- Stack: 0 ≤ len ≤ capacidade; os itens ocupam _dados[0..topo] e o resto das posições vale None.
- Queue: 0 ≤ len ≤ capacidade; os itens ocupam len posições a partir de _inicio, com volta ao
  começo do array depois da última posição (wraparound); _fim = (_inicio + len) % capacidade.
Uma operação recusada levanta a exceção específica e não altera o estado.
"""


class OverflowDeCapacidade(Exception):
    """Inserção numa estrutura cheia."""


class UnderflowDeCapacidade(Exception):
    """Remoção ou consulta numa estrutura vazia."""


class StackOverflowError(OverflowDeCapacidade):
    pass


class StackUnderflowError(UnderflowDeCapacidade):
    pass


class QueueOverflowError(OverflowDeCapacidade):
    pass


class QueueUnderflowError(UnderflowDeCapacidade):
    pass


def _exigir_capacidade(capacidade):
    if isinstance(capacidade, bool) or not isinstance(capacidade, int) or capacidade < 1:
        raise ValueError(f"a capacidade deve ser um inteiro positivo, não {capacidade!r}")


class Stack:
    def __init__(self, capacidade):
        _exigir_capacidade(capacidade)
        self._dados = [None] * capacidade
        self._topo = -1                     # índice do último item; -1 com a pilha vazia
        self.maior_ocupacao = 0             # pico de itens empilhados: a memória que a pilha usou de fato

    @property
    def capacidade(self):
        return len(self._dados)

    def __len__(self):
        return self._topo + 1

    def __iter__(self):
        """Do fundo para o topo."""
        return iter(self._dados[:self._topo + 1])

    def is_empty(self):
        return self._topo == -1

    def is_full(self):
        return self._topo == self.capacidade - 1

    def push(self, valor):
        """O(1). Pilha cheia: StackOverflowError."""
        if self.is_full():
            raise StackOverflowError(f"push({valor!r}): pilha cheia ({self.capacidade}/{self.capacidade})")
        self._topo += 1
        self._dados[self._topo] = valor
        self.maior_ocupacao = max(self.maior_ocupacao, self._topo + 1)

    def pop(self):
        """O(1). Pilha vazia: StackUnderflowError."""
        if self.is_empty():
            raise StackUnderflowError("pop(): pilha vazia")
        valor = self._dados[self._topo]
        self._dados[self._topo] = None
        self._topo -= 1
        return valor

    def peek(self):
        if self.is_empty():
            raise StackUnderflowError("peek(): pilha vazia")
        return self._dados[self._topo]

    def verificar(self):
        return -1 <= self._topo < self.capacidade and all(v is None for v in self._dados[self._topo + 1:])


class Queue:
    def __init__(self, capacidade):
        _exigir_capacidade(capacidade)
        self._dados = [None] * capacidade
        self._inicio = 0                    # posição do próximo a sair
        self._tamanho = 0                   # separa a fila cheia da vazia, que têm o mesmo _inicio == _fim
        self.voltas = 0                     # vezes em que um ponteiro passou da última posição para a 0

    @property
    def capacidade(self):
        return len(self._dados)

    @property
    def _fim(self):
        return (self._inicio + self._tamanho) % self.capacidade

    def __len__(self):
        return self._tamanho

    def __iter__(self):
        """Do primeiro (o próximo a sair) para o último."""
        for k in range(self._tamanho):
            yield self._dados[(self._inicio + k) % self.capacidade]

    def is_empty(self):
        return self._tamanho == 0

    def is_full(self):
        return self._tamanho == self.capacidade

    def enqueue(self, valor):
        """O(1). Fila cheia: QueueOverflowError."""
        if self.is_full():
            raise QueueOverflowError(f"enqueue({valor!r}): fila cheia ({self.capacidade}/{self.capacidade})")
        fim = self._fim
        self._dados[fim] = valor
        if fim == self.capacidade - 1 and self.capacidade > 1:
            self.voltas += 1
        self._tamanho += 1

    def dequeue(self):
        """O(1). Fila vazia: QueueUnderflowError."""
        if self.is_empty():
            raise QueueUnderflowError("dequeue(): fila vazia")
        valor = self._dados[self._inicio]
        self._dados[self._inicio] = None
        self._inicio = (self._inicio + 1) % self.capacidade
        if self._inicio == 0 and self.capacidade > 1:
            self.voltas += 1
        self._tamanho -= 1
        return valor

    def peek(self):
        if self.is_empty():
            raise QueueUnderflowError("peek(): fila vazia")
        return self._dados[self._inicio]

    def posicoes(self):
        """(início, fim) no array interno, para mostrar o wraparound."""
        return self._inicio, self._fim

    def verificar(self):
        ocupadas = {(self._inicio + k) % self.capacidade for k in range(self._tamanho)}
        livres_vazias = all(self._dados[i] is None for i in range(self.capacidade) if i not in ocupadas)
        return 0 <= self._tamanho <= self.capacidade and 0 <= self._inicio < self.capacidade and livres_vazias
