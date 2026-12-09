"""Ordenações quadráticas (Exercício 2), ordenação por BST, QuickSort com corte para Insertion Sort,
QuickSelect (Exercício 9) e a partição em lista encadeada.

Regras de contagem, iguais em todo o trabalho:
- comparação: cada comparação entre dois elementos (ou entre um elemento e o pivô) vale 1;
- cópia: cada elemento escrito numa posição vale 1; uma troca vale 3 (temp = a; a = b; b = temp),
  e trocar uma posição com ela mesma não é feito nem contado.
As funções públicas ordenam uma cópia e devolvem (lista_ordenada, metricas).
"""
from estruturas.arvore_busca import BinarySearchTree
from estruturas.lista_encadeada import SinglyLinkedList
from estruturas.metricas import Metricas


def trocar(lista, i, j, metricas):
    if i == j:
        return
    temp = lista[i]
    lista[i] = lista[j]
    lista[j] = temp
    metricas.copias += 3


# ------------------------------------------------------------------ Exercício 2: quadráticas
def bubble_sort(arr, metricas=None):
    """Troca vizinhos fora de ordem; para quando uma passada inteira não troca nada.

    Comparações: n − 1 (ordenado) a n(n − 1)/2 (reverso). O(n) no melhor caso, O(n²) no pior.
    """
    metricas, lista = metricas or Metricas(), list(arr)
    limite = len(lista) - 1
    while limite > 0:
        ultima_troca = 0
        for i in range(limite):
            metricas.comparacoes += 1
            if lista[i] > lista[i + 1]:
                trocar(lista, i, i + 1, metricas)
                ultima_troca = i
        limite = ultima_troca               # depois da última troca, tudo já está no lugar
    return lista, metricas


def selection_sort(arr, metricas=None):
    """Acha o menor do trecho não ordenado e o troca com a primeira posição dele.

    Sempre n(n − 1)/2 comparações, qualquer que seja a entrada; no máximo n − 1 trocas. Θ(n²).
    """
    metricas, lista = metricas or Metricas(), list(arr)
    for inicio in range(len(lista) - 1):
        menor = inicio
        for i in range(inicio + 1, len(lista)):
            metricas.comparacoes += 1
            if lista[i] < lista[menor]:
                menor = i
        trocar(lista, inicio, menor, metricas)
    return lista, metricas


def insertion_sort_trecho(lista, inicio, fim, metricas):
    """Insertion Sort em lista[inicio..fim], no lugar: temp, deslocamentos e a escrita final."""
    for i in range(inicio + 1, fim + 1):
        temp = lista[i]
        metricas.copias += 1
        j = i - 1
        while j >= inicio:
            metricas.comparacoes += 1
            if lista[j] <= temp:
                break
            lista[j + 1] = lista[j]
            metricas.copias += 1
            j -= 1
        lista[j + 1] = temp
        metricas.copias += 1


def insertion_sort(arr, metricas=None):
    """Cada elemento recua até encontrar um menor ou igual. O(n + inversões): O(n) quase ordenado, O(n²) reverso."""
    metricas, lista = metricas or Metricas(), list(arr)
    insertion_sort_trecho(lista, 0, len(lista) - 1, metricas)
    return lista, metricas


def ordenar_por_bst(arr, metricas=None):
    """Insere tudo numa BST e lê a travessia in-order. Comparações vêm das inserções; cópias: cada
    elemento entra num nó e sai na leitura (2n). O(n log n) com a árvore equilibrada, O(n²) degenerada."""
    metricas = metricas or Metricas()
    arvore = BinarySearchTree(metricas=metricas)
    for valor in arr:
        arvore.insert(valor)
    saida = arvore.keys()
    metricas.copias += len(arr) + len(saida)
    return saida, metricas, arvore


# ------------------------------------------------------------------ Exercício 9: QuickSort e QuickSelect
def _mediana_de_tres(lista, inicio, fim, metricas):
    """Ordena entre si o primeiro, o do meio e o último do trecho e leva a mediana para o fim.

    Ordenar as três posições (e não só escolher a mediana) importa: deixa um valor ≤ pivô no início e um ≥ pivô
    no meio, o que evita que o vetor reverso volte a gerar partições desequilibradas nos níveis seguintes.
    """
    meio = (inicio + fim) // 2
    for i, j in ((inicio, meio), (inicio, fim), (meio, fim)):
        metricas.comparacoes += 1
        if lista[j] < lista[i]:
            trocar(lista, i, j, metricas)
    trocar(lista, meio, fim, metricas)


def particionar(lista, inicio, fim, metricas, pivo="ultimo"):
    """Partição com o pivô em lista[fim] (Wengrow, cap. 13). Devolve a posição final do pivô.

    Os ponteiros param também em valores iguais ao pivô, o que divide ao meio um trecho de repetidos.
    """
    if pivo == "mediana3" and fim - inicio >= 2:
        _mediana_de_tres(lista, inicio, fim, metricas)
    valor = lista[fim]
    esquerda, direita = inicio, fim - 1
    while True:
        while esquerda < fim:
            metricas.comparacoes += 1
            if lista[esquerda] >= valor:
                break
            esquerda += 1
        while direita > inicio:
            metricas.comparacoes += 1
            if lista[direita] <= valor:
                break
            direita -= 1
        if esquerda >= direita:
            break
        trocar(lista, esquerda, direita, metricas)
        esquerda += 1
        direita -= 1
    trocar(lista, esquerda, fim, metricas)
    return esquerda


def _quicksort(lista, inicio, fim, short, pivo, metricas, nivel, ao_particionar):
    metricas.entrar(nivel)
    if fim - inicio + 1 <= max(1, short):   # subarray curto: Insertion Sort (com short ≤ 1, só o caso base)
        insertion_sort_trecho(lista, inicio, fim, metricas)
        return
    p = particionar(lista, inicio, fim, metricas, pivo)
    if ao_particionar:
        ao_particionar(lista, inicio, fim, p, nivel)
    _quicksort(lista, inicio, p - 1, short, pivo, metricas, nivel + 1, ao_particionar)
    _quicksort(lista, p + 1, fim, short, pivo, metricas, nivel + 1, ao_particionar)


def quicksort(arr, short=1, pivo="ultimo", metricas=None, ao_particionar=None):
    """QuickSort que troca para Insertion Sort em subarrays com até short elementos.

    Médio O(n log n); pior O(n²) quando o pivô é sempre o menor ou o maior (entrada ordenada com pivô
    no fim). pivo="mediana3" escolhe a mediana do primeiro, do meio e do último.
    """
    metricas, lista = metricas or Metricas(), list(arr)
    _quicksort(lista, 0, len(lista) - 1, short, pivo, metricas, 1, ao_particionar)
    return lista, metricas


def selecionar_no_lugar(lista, goal_index, metricas, pivo="ultimo", ao_particionar=None):
    """QuickSelect iterativo sobre lista, no lugar: só o lado que contém goal_index continua.

    Ao terminar, lista[goal_index] é o valor procurado, os menores ou iguais estão à esquerda e os
    maiores ou iguais à direita. Médio O(n); pior O(n²).
    """
    if isinstance(goal_index, bool) or not isinstance(goal_index, int) or not 0 <= goal_index < len(lista):
        raise IndexError(f"goal_index deve estar entre 0 e {len(lista) - 1}, não {goal_index!r}")
    inicio, fim, nivel = 0, len(lista) - 1, 1
    while True:
        metricas.entrar(nivel)
        if inicio == fim:
            return lista[inicio]
        p = particionar(lista, inicio, fim, metricas, pivo)
        if ao_particionar:
            ao_particionar(lista, inicio, fim, p, nivel)
        if p == goal_index:
            return lista[p]
        inicio, fim = (inicio, p - 1) if goal_index < p else (p + 1, fim)
        nivel += 1


def quickselect(arr, goal_index, pivo="ultimo", metricas=None, ao_particionar=None):
    """O elemento que ocuparia goal_index se arr estivesse ordenado, e as métricas. A entrada não muda."""
    metricas = metricas or Metricas()
    return selecionar_no_lugar(list(arr), goal_index, metricas, pivo, ao_particionar), metricas


# ------------------------------------------------------------------ Exercício 9.3: lista encadeada
def particionar_lista(lista, pivo, metricas=None):
    """Separa os nós em três listas (menores, iguais, maiores), religando os nós na ordem em que
    aparecem: é estável e não copia nenhum valor. Uma passada, de 1 a 2 comparações por nó: O(n).

    A lista de entrada fica vazia: os nós passam para as três listas.
    """
    metricas = metricas or Metricas()
    partes = tuple(SinglyLinkedList(metricas=metricas) for _ in range(3))
    no = lista.head
    lista.head, lista._tail, lista._tamanho = None, None, 0
    while no:
        seguinte = no.next
        metricas.saltos += 1
        metricas.comparacoes += 1
        if no.value < pivo:
            destino = partes[0]
        else:
            metricas.comparacoes += 1
            destino = partes[1] if no.value == pivo else partes[2]
        destino.anexar_no(no)
        no = seguinte
    return partes


def quicksort_lista(lista, metricas=None, nivel=1):
    """QuickSort sobre a SinglyLinkedList: pivô é o último valor (O(1) pelo ponteiro de cauda), partição em
    três e concatenação em O(1). Estável. Médio O(n log n), pior O(n²). Devolve a lista ordenada."""
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if len(lista) <= 1:
        return lista
    menores, iguais, maiores = particionar_lista(lista, lista._tail.value, metricas)
    resultado = quicksort_lista(menores, metricas, nivel + 1)
    resultado.concatenar(iguais)
    resultado.concatenar(quicksort_lista(maiores, metricas, nivel + 1))
    return resultado
