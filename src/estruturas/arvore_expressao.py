"""Árvore binária de expressão a partir da notação pós-fixa (Exercício 5).

Montagem com a Stack: cada operando vira uma folha e é empilhado; cada operador desempilha a
subárvore da direita e depois a da esquerda e empilha o nó que as une. No fim deve sobrar
exatamente uma árvore. Os tokens são separados por espaço; operandos são números e os operadores
são + - * /.
"""
import operator

from estruturas.metricas import Metricas
from estruturas.pilha_fila import Queue, Stack

OPERADORES = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


class ExpressaoInvalida(ValueError):
    """Entrada pós-fixa que não forma uma única árvore."""


class NoExpressao:
    __slots__ = ("token", "left", "right")

    def __init__(self, token, left=None, right=None):
        self.token, self.left, self.right = token, left, right

    def is_operador(self):
        return self.left is not None


class ArvoreExpressao:
    def __init__(self, raiz, tamanho, altura):
        self.raiz, self.tamanho, self.altura = raiz, tamanho, altura


def _numero(token, posicao):
    try:
        valor = float(token)
    except ValueError:
        raise ExpressaoInvalida(f"token {token!r} na posição {posicao} não é número nem operador") from None
    return int(valor) if valor.is_integer() and "." not in token else valor


def construir(posfixa):
    """Monta a árvore. O(n) tempo e O(n) memória, n = número de tokens."""
    tokens = posfixa.split()
    if not tokens:
        raise ExpressaoInvalida("expressão vazia")
    pilha = Stack(len(tokens))
    alturas = Stack(len(tokens))
    for posicao, token in enumerate(tokens, 1):
        if token in OPERADORES:
            if len(pilha) < 2:
                raise ExpressaoInvalida(f"operador {token!r} na posição {posicao} precisa de 2 operandos, "
                                        f"mas a pilha tem {len(pilha)}")
            direita, esquerda = pilha.pop(), pilha.pop()
            pilha.push(NoExpressao(token, esquerda, direita))
            alturas.push(max(alturas.pop(), alturas.pop()) + 1)
        else:
            pilha.push(NoExpressao(_numero(token, posicao)))
            alturas.push(0)
    if len(pilha) != 1:
        sobras = " ".join(_infixa_curta(no) for no in pilha)
        raise ExpressaoInvalida(f"sobram {len(pilha)} subárvores sem operador que as una: {sobras}")
    return ArvoreExpressao(pilha.pop(), len(tokens), alturas.pop())


def _infixa_curta(no):
    return str(no.token) if not no.is_operador() else f"({no.token} …)"


def _aplicar(operador, a, b):
    if operador == "/" and b == 0:
        raise ZeroDivisionError(f"divisão por zero: {a} / {b}")
    return OPERADORES[operador](a, b)


def avaliar_recursivo(no, metricas=None, nivel=1):
    """Pós-ordem recursiva: esquerda, direita, depois o operador. O(n) tempo, O(altura) de pilha de chamadas."""
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if not no.is_operador():                # caso base: folha
        return no.token
    esquerda = avaliar_recursivo(no.left, metricas, nivel + 1)
    direita = avaliar_recursivo(no.right, metricas, nivel + 1)
    return _aplicar(no.token, esquerda, direita)


def avaliar_iterativo(arvore, metricas=None):
    """Pós-ordem com Stack explícita: cada nó entra uma vez para descer e outra para aplicar o operador.

    O(n) tempo; a pilha guarda no máximo altura + 1 nós pendentes e n valores, sem depender do limite
    de recursão do Python.
    """
    metricas = metricas or Metricas()
    pendentes, valores = Stack(2 * arvore.tamanho), Stack(arvore.tamanho)
    pendentes.push((arvore.raiz, False))
    while not pendentes.is_empty():
        no, filhos_prontos = pendentes.pop()
        metricas.saltos += 1
        if not no.is_operador():
            valores.push(no.token)
        elif filhos_prontos:
            direita, esquerda = valores.pop(), valores.pop()
            valores.push(_aplicar(no.token, esquerda, direita))
        else:
            pendentes.push((no, True))
            pendentes.push((no.right, False))
            pendentes.push((no.left, False))
    metricas.profundidade = pendentes.maior_ocupacao
    return valores.pop()


def infixa(no):
    """Expressão com parênteses, para conferir a árvore (recursiva: só para árvores pequenas)."""
    if not no.is_operador():
        return str(no.token)
    return f"({infixa(no.left)} {no.token} {infixa(no.right)})"


def niveis(arvore):
    """Tokens por nível, em largura, com a Queue."""
    fila, saida = Queue(arvore.tamanho), []
    fila.enqueue((arvore.raiz, 0))
    while not fila.is_empty():
        no, nivel = fila.dequeue()
        if nivel == len(saida):
            saida.append([])
        saida[nivel].append(str(no.token))
        if no.is_operador():
            fila.enqueue((no.left, nivel + 1))
            fila.enqueue((no.right, nivel + 1))
    return saida
