"""Busca linear, busca binária com verificação de pré-condição e busca linear em lista encadeada (Exercício 1).

Contagem: cada comparação do alvo com um elemento vale 1. Na busca binária, o teste de igualdade e
o teste de menor são comparações separadas, então um passo custa 1 ou 2.
"""
from math import ceil, log2


class PreCondicaoViolada(ValueError):
    """binary_search recebeu um vetor que não está em ordem crescente."""


def linear_search(arr, target):
    """(posição, comparações). Melhor caso 1, médio (n + 1)/2, pior n (alvo ausente): O(n)."""
    comparacoes = 0
    for i, valor in enumerate(arr):
        comparacoes += 1
        if valor == target:
            return i, comparacoes
    return -1, comparacoes


def linear_search_linked(lista, target):
    """A mesma busca seguindo os ponteiros next de uma SinglyLinkedList: (posição, comparações, saltos)."""
    comparacoes = saltos = 0
    no, i = lista.head, 0
    while no:
        comparacoes += 1
        if no.value == target:
            return i, comparacoes, saltos
        no, i = no.next, i + 1
        saltos += 1
    return -1, comparacoes, saltos


# ------------------------------------------------------------------ pré-condição
def verificar_completa(arr):
    """Confere todos os n − 1 pares vizinhos. O(n), sem falso positivo. Devolve (ordenado, comparações, par)."""
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False, i + 1, (i, i + 1)
    return True, max(0, len(arr) - 1), None


def posicoes_da_amostra(n):
    """⌈log₂ n⌉ + 1 posições igualmente espaçadas, sempre com a primeira e a última."""
    if n < 2:
        return list(range(n))
    k = min(n, ceil(log2(n)) + 1)
    return sorted({round(j * (n - 1) / (k - 1)) for j in range(k)})


def verificar_amostral(arr):
    """Falha rápida em O(log n): as posições da amostra precisam estar em ordem, e cada uma com o vizinho
    da direita. Um vetor desordenado só passa se toda a desordem cair fora da amostra (falso positivo);
    um vetor ordenado nunca é recusado (sem falso negativo). Devolve (ordenado, comparações, par)."""
    posicoes, comparacoes = posicoes_da_amostra(len(arr)), 0
    pares = list(zip(posicoes, posicoes[1:])) + [(p, p + 1) for p in posicoes if p + 1 < len(arr)]
    for i, j in pares:
        comparacoes += 1
        if arr[i] > arr[j]:
            return False, comparacoes, (i, j)
    return True, comparacoes, None


VERIFICACOES = {"amostral": verificar_amostral, "completa": verificar_completa}


def binary_search(sorted_arr, target, verificacao="amostral"):
    """(posição, comparações) no vetor crescente. Pior caso 2⌊log₂ n⌋ + 2 comparações: O(log n).

    Antes da busca, verifica a pré-condição (amostral por padrão, "completa" ou None para pular). Se o
    vetor não está em ordem, levanta PreCondicaoViolada: devolver -1 diria "não existe" quando a
    verdade é "não sei". O contador devolvido é o da busca; o da verificação é medido à parte.
    """
    if verificacao:
        ordenado, _, par = VERIFICACOES[verificacao](sorted_arr)
        if not ordenado:
            i, j = par
            raise PreCondicaoViolada(f"binary_search: vetor fora de ordem (posição {i} = {sorted_arr[i]} > "
                                     f"posição {j} = {sorted_arr[j]}); ordene antes ou use linear_search")
    comparacoes, inicio, fim = 0, 0, len(sorted_arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if sorted_arr[meio] == target:
            return meio, comparacoes
        comparacoes += 1
        if sorted_arr[meio] < target:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes
