"""Árvore de busca binária (Exercícios 2, 3, 6 e 12).

Invariante: para todo nó, as chaves da subárvore esquerda são menores e as da direita são maiores.
Decisões de projeto:
- Inserção, busca e remoção iterativas: numa árvore degenerada (inserção em ordem) a altura é n, e
  a versão recursiva estouraria o limite de recursão do Python com poucos milhares de chaves.
- Chave repetida não cria nó: o nó conta as ocorrências (count) e guarda o último valor. Assim a
  mesma árvore serve de multiconjunto (ordenar com repetidos) e de mapa chave → metadados.
- chave= recebe uma função que define a ordem (Strategy): no Exercício 6, "B17" é comparado como
  ("B", 17), senão "B10" viria antes de "B9".
- Uma comparação de chaves por nó visitado (comparação de três vias: menor, igual ou maior).
- A travessia in-order usa a Stack de capacidade fixa e o percurso em largura usa a Queue, as duas
  implementadas neste trabalho.
"""
from estruturas.metricas import Metricas
from estruturas.pilha_fila import Queue, Stack


def _identidade(chave):
    return chave


class NoArvore:
    __slots__ = ("key", "value", "count", "left", "right")

    def __init__(self, key, value=None):
        self.key, self.value, self.count = key, value, 1
        self.left = self.right = None


class BinarySearchTree:
    def __init__(self, valores=(), chave=None, metricas=None):
        self.root = None
        self._ordem = chave or _identidade
        self._nos = 0                       # chaves distintas
        self._total = 0                     # ocorrências, contando repetidas
        self.metricas = metricas or Metricas()
        for valor in valores:
            self.insert(valor)

    def __len__(self):
        return self._total

    @property
    def distintas(self):
        return self._nos

    def __contains__(self, key):
        return self.search(key) is not None

    def _comparar(self, a, b):
        """-1, 0 ou 1. Conta 1 comparação de chaves."""
        self.metricas.comparacoes += 1
        x, y = self._ordem(a), self._ordem(b)
        return (x > y) - (x < y)

    # ------------------------------------------------------------ inserção, busca e remoção
    def insert(self, key, value=None):
        """Desce comparando até um lugar vazio. O(h): O(log n) equilibrada, O(n) degenerada."""
        self._total += 1
        if self.root is None:
            self.root = NoArvore(key, value)
            self._nos += 1
            return self.root
        no = self.root
        while True:
            lado = self._comparar(key, no.key)
            if lado == 0:
                no.count += 1
                if value is not None:
                    no.value = value
                return no
            filho = no.left if lado < 0 else no.right
            if filho is None:
                novo = NoArvore(key, value)
                if lado < 0:
                    no.left = novo
                else:
                    no.right = novo
                self.metricas.ligacoes += 1
                self._nos += 1
                return novo
            no = filho

    def search(self, key):
        """O nó da chave, ou None. O(h)."""
        no = self.root
        while no:
            lado = self._comparar(key, no.key)
            if lado == 0:
                return no
            no = no.left if lado < 0 else no.right
        return None

    def delete(self, key):
        """Remove uma ocorrência da chave. Devolve False se ela não existe. O(h).

        Nó com repetidas: só decrementa o count. Sem filhos ou com um: o filho ocupa o lugar dele.
        Com dois: recebe a chave do sucessor (o menor da direita), que é removido no lugar dele.
        """
        pai, no = None, self.root
        while no:
            lado = self._comparar(key, no.key)
            if lado == 0:
                break
            pai, no = no, (no.left if lado < 0 else no.right)
        if no is None:
            return False
        self._total -= 1
        if no.count > 1:
            no.count -= 1
            return True
        if no.left and no.right:
            pai_sucessor, sucessor = no, no.right
            while sucessor.left:
                pai_sucessor, sucessor = sucessor, sucessor.left
            no.key, no.value, no.count = sucessor.key, sucessor.value, sucessor.count
            pai, no = pai_sucessor, sucessor
        filho = no.left or no.right
        if pai is None:
            self.root = filho
        elif pai.left is no:
            pai.left = filho
        else:
            pai.right = filho
        self.metricas.ligacoes += 1
        self._nos -= 1
        return True

    # ------------------------------------------------------------ travessias
    def in_order(self):
        """Nós em ordem crescente de chave, com uma pilha explícita (sem recursão). O(n)."""
        nos, pilha, no = [], Stack(max(1, self._nos)), self.root
        while no or not pilha.is_empty():
            while no:
                pilha.push(no)
                no = no.left
                self.metricas.saltos += 1
            no = pilha.pop()
            nos.append(no)
            no = no.right
            self.metricas.saltos += 1
        return nos

    def keys(self):
        """Chaves em ordem, repetindo cada uma count vezes: a saída de uma ordenação."""
        return [no.key for no in self.in_order() for _ in range(no.count)]

    def por_nivel(self):
        """Percurso em largura com a Queue: lista de níveis, cada um com os nós da esquerda para a direita."""
        if self.root is None:
            return []
        fila, niveis = Queue(max(1, self._nos)), []
        fila.enqueue((self.root, 0))
        while not fila.is_empty():
            no, nivel = fila.dequeue()
            if nivel == len(niveis):
                niveis.append([])
            niveis[nivel].append(no)
            for filho in (no.left, no.right):
                if filho:
                    fila.enqueue((filho, nivel + 1))
        return niveis

    def height(self):
        """Altura em arestas (árvore com só a raiz: 0; vazia: -1)."""
        return len(self.por_nivel()) - 1

    def verificar(self):
        """Invariantes: in-order estritamente crescente e contagens iguais às do objeto."""
        nos = self.in_order()
        chaves = [self._ordem(no.key) for no in nos]
        crescente = all(a < b for a, b in zip(chaves, chaves[1:]))
        return crescente and len(nos) == self._nos and sum(no.count for no in nos) == self._total
