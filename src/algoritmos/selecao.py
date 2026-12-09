"""Deduplicação e os k menores, da versão ingênua à otimizada, e a variante em BST (Exercício 3)."""
from algoritmos.ordenacao import quicksort, selecionar_no_lugar
from estruturas.hashtable import HashTableChained
from estruturas.metricas import Metricas


def deduplicate_slow(arr):
    """(sem repetidos, comparações). Cada elemento é comparado com todos os já aceitos: até n(n − 1)/2. O(n²)."""
    unicos, comparacoes = [], 0
    for valor in arr:
        repetido = False
        for aceito in unicos:
            comparacoes += 1
            if aceito == valor:
                repetido = True
                break
        if not repetido:
            unicos.append(valor)
    return unicos, comparacoes


def deduplicate_fast(arr):
    """(sem repetidos, comparações). Os já vistos ficam na HashTableChained: cada consulta compara só com
    as chaves do mesmo bucket, em média 1 + α/2 com α ≤ 0,75. O(n) esperado.

    A ordem dos primeiros aparecimentos é preservada porque a saída é montada percorrendo arr uma vez.
    """
    vistos, unicos = HashTableChained(), []
    for valor in arr:
        if vistos.put(valor, True):         # True só na primeira vez que a chave aparece
            unicos.append(valor)
    return unicos, vistos.metricas.comparacoes


def k_smallest(arr, k, versao="B"):
    """A assinatura do enunciado. versao "A" ordena tudo e pega os k primeiros; "B" usa o QuickSelect.
    Devolve (os k menores, métricas)."""
    if versao not in ("A", "B"):
        raise ValueError(f'versao deve ser "A" ou "B", não {versao!r}')
    return k_smallest_sort(arr, k) if versao == "A" else k_smallest_select(arr, k)


def k_smallest_sort(arr, k, short=1):
    """Versão A: QuickSort no vetor inteiro e os k primeiros. O(n log n) qualquer que seja k."""
    _exigir_k(arr, k)
    ordenada, metricas = quicksort(arr, short)
    return ordenada[:k], metricas


def k_smallest_select(arr, k):
    """Versão B: QuickSelect do índice k − 1; depois dele, os k menores ocupam as k primeiras posições,
    sem ordem entre si. O(n) médio, sem pagar o log n de ordenar o resto."""
    _exigir_k(arr, k)
    metricas = Metricas()
    if k == 0:
        return [], metricas
    lista = list(arr)
    selecionar_no_lugar(lista, k - 1, metricas)
    return lista[:k], metricas


def k_smallest_bst(root, k, metricas=None):
    """Os k menores de uma BST pela travessia in-order interrompida no k-ésimo: desce pela esquerda até
    o menor e para assim que tem k chaves. O(h + k) nós visitados; nunca lê o resto da árvore.

    A pilha é uma list do Python: a Stack de capacidade fixa exigiria saber o tamanho da árvore, e
    contar os nós para isso custaria O(n), justamente o que a travessia controlada evita.
    """
    metricas = metricas or Metricas()
    if k <= 0 or root is None:
        return [], metricas
    saida, pilha, no = [], [], root
    while (no or pilha) and len(saida) < k:
        while no:
            pilha.append(no)
            no = no.left
            metricas.saltos += 1
        no = pilha.pop()
        saida.extend([no.key] * min(no.count, k - len(saida)))
        no = no.right
        metricas.saltos += 1
    return saida, metricas


def _exigir_k(arr, k):
    if isinstance(k, bool) or not isinstance(k, int) or not 0 <= k <= len(arr):
        raise ValueError(f"k deve estar entre 0 e {len(arr)}, não {k!r}")
