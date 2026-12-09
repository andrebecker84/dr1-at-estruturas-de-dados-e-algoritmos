"""Exercício 9: quicksort(arr, short) instrumentado, quickselect(arr, goal_index) e a partição em lista encadeada."""
import sys
import time
from math import log2

from algoritmos.ordenacao import particionar_lista, quickselect, quicksort, quicksort_lista
from apresentacao.terminal import decimal, executar_partes, milhar, ok, sim, tabela, titulo
from dados import Cenario, com_repetidos, vetor
from estruturas.lista_encadeada import SinglyLinkedList
from estruturas.metricas import Metricas
from verificacao import ordenacao_correta

sys.setrecursionlimit(10_000)               # o pior caso do pivô no fim empilha n chamadas, e é isso que queremos medir
PADROES = (Cenario.ORDENADO, Cenario.REVERSO, Cenario.QUASE_ORDENADO, Cenario.ALEATORIO)
SHORTS = (1, 8, 16, 32)


def tarefa_1():
    n = 2_000
    titulo(f"Exercício 9 · Tarefa 1: quicksort(arr, short) com Insertion Sort em subarrays ≤ short, n = {n}")
    linhas, corretas, melhores = [], True, {}
    for padrao in PADROES:
        arr = vetor(n, padrao)
        for short in SHORTS:
            linha = [padrao, short]
            for pivo in ("ultimo", "mediana3"):
                saida, m = quicksort(arr, short, pivo)
                corretas = corretas and ordenacao_correta(arr, saida)
                linha += [milhar(m.comparacoes), milhar(m.copias), m.profundidade]
                if pivo == "mediana3":
                    melhores.setdefault(padrao, []).append((m.comparacoes + m.copias, short))
            linhas.append(linha)
    tabela(["padrão", "short", "comp. (último)", "cópias (último)", "prof.", "comp. (mediana de 3)",
            "cópias (mediana de 3)", "prof."], linhas, "<>>>>>>>")
    ok(corretas, "as 32 saídas conferem com sorted() (mesma coleção e em ordem)")
    print(f"pivô no fim: ordenado, reverso e quase ordenado caem no pior caso, ~n²/2 = {milhar(n * n // 2)} "
          f"comparações e profundidade ≈ n = {n}")
    print(f"mediana de 3: o pivô divide ao meio nos quatro padrões, ~n·log₂n = {milhar(round(n * log2(n)))} "
          "comparações e profundidade ≈ log₂ n")
    melhor = ", ".join(f"{padrao}: {min(valores)[1]}" for padrao, valores in melhores.items())
    print(f"short que somou menos comparações + cópias (mediana de 3): {melhor}")
    print("nos padrões quase em ordem, o trecho curto já está quase ordenado e o Insertion Sort é linear nele: "
          "short 32 vence")
    print("no aleatório, o trecho curto é desordenado e o Insertion Sort é quadrático nele: "
          "o ganho para em short ≈ 8 e depois piora")


def tarefa_2():
    titulo("Exercício 9 · Tarefa 2: quickselect(arr, goal_index) × ordenar tudo e indexar (pivô mediana de 3)")
    linhas, corretos = [], True
    for n in (1_000, 10_000, 100_000):
        arr = vetor(n, Cenario.ALEATORIO)
        for goal_index in (0, n // 2, n - 1):
            inicio = time.perf_counter()
            valor, m = quickselect(arr, goal_index, pivo="mediana3")
            ms_select = 1000 * (time.perf_counter() - inicio)
            inicio = time.perf_counter()
            saida, s = quicksort(arr, 16, pivo="mediana3")
            ms_sort = 1000 * (time.perf_counter() - inicio)
            corretos = corretos and valor == saida[goal_index] == sorted(arr)[goal_index]
            linhas.append([milhar(n), milhar(goal_index), milhar(valor), milhar(m.comparacoes), milhar(m.copias),
                           decimal(m.comparacoes / n, 2), milhar(s.comparacoes), milhar(s.copias),
                           decimal((s.comparacoes + s.copias) / (m.comparacoes + m.copias)), decimal(ms_select),
                           decimal(ms_sort)])
    tabela(["n", "goal_index", "valor", "comp. select", "cópias select", "comp. ÷ n", "comp. sort", "cópias sort",
            "sort ÷ select", "ms select", "ms sort"], linhas, ">>>>>>>>>>>")
    ok(corretos, "o valor devolvido é o que fica em goal_index na lista ordenada")
    print("quickselect só continua no lado que contém goal_index: n + n/2 + n/4 + ... ≈ 2n a 3n comparações, O(n) "
          "médio; ordenar é O(n log n)")
    print()
    titulo("pior caso do quickselect: vetor ordenado, pivô no fim, goal_index = 0")
    linhas = []
    for n in (500, 1_000, 2_000):
        arr = vetor(n, Cenario.ORDENADO)
        _, ultimo = quickselect(arr, 0)
        _, mediana = quickselect(arr, 0, pivo="mediana3")
        linhas.append([milhar(n), milhar(ultimo.comparacoes), milhar(n * (n - 1) // 2), ultimo.chamadas,
                       milhar(mediana.comparacoes), mediana.chamadas])
    tabela(["n", "comp. (último)", "n(n−1)/2", "partições (último)", "comp. (mediana de 3)",
            "partições (mediana de 3)"],
           linhas, ">>>>>>")
    print("com o pivô no fim, cada partição só tira o próprio pivô: O(n²) · a mediana de 3 volta a dividir ao meio")


class Carta:
    """Valor com rótulo: compara só pela chave, para tornar visível se a ordem dos iguais se mantém."""
    __slots__ = ("chave", "rotulo")

    def __init__(self, texto):
        self.chave, self.rotulo = int(texto[:-1]), texto[-1]

    def __lt__(self, outra):
        return self.chave < (outra.chave if isinstance(outra, Carta) else outra)

    def __eq__(self, outra):
        return self.chave == (outra.chave if isinstance(outra, Carta) else outra)

    def __repr__(self):
        return f"{self.chave}{self.rotulo}"


def nos(lista):
    no, saida = lista.head, []
    while no:
        saida.append(no)
        no = no.next
    return saida


def tarefa_3():
    titulo("Exercício 9 · Tarefa 3: partição numa SinglyLinkedList em menores, iguais e maiores que o pivô")
    lista = SinglyLinkedList(Carta(texto) for texto in "5a 3a 8a 5b 1a 5c 9a 3b 8b 2a".split())
    antes = {id(no) for no in nos(lista)}
    print(f"entrada: {lista}   pivô 5 (a letra marca a ordem de chegada dos valores iguais)")
    metricas = Metricas()
    menores, iguais, maiores = particionar_lista(lista, 5, metricas)
    depois = {id(no) for parte in (menores, iguais, maiores) for no in nos(parte)}
    tabela(["parte", "nós"], [["menores", str(menores)], ["iguais", str(iguais)], ["maiores", str(maiores)]], "<<")
    print(f"{metricas.comparacoes} comparações · {metricas.saltos} saltos · {metricas.ligacoes} ponteiros escritos · "
          f"{metricas.copias} cópias de valor")
    ok(antes == depois and [c.rotulo for c in iguais] == ["a", "b", "c"]
       and [repr(c) for c in menores] == ["3a", "1a", "3b", "2a"],
       "estável (3a antes de 3b, 5a 5b 5c) e os nós são os mesmos objetos: só os ponteiros next mudaram")
    print()
    titulo("QuickSort na lista (pivô = valor da cauda, partição em três, concatenação O(1)) × QuickSort no array")
    linhas = []
    for nome, arr in (("aleatório", vetor(5_000, Cenario.ALEATORIO)),
                      ("50 valores distintos", com_repetidos(5_000, 50)), ("ordenado", vetor(1_000, Cenario.ORDENADO))):
        m = Metricas()
        inicio = time.perf_counter()
        saida = list(quicksort_lista(SinglyLinkedList(arr), m))
        ms_lista = 1000 * (time.perf_counter() - inicio)
        inicio = time.perf_counter()
        _, a = quicksort(arr)
        ms_array = 1000 * (time.perf_counter() - inicio)
        linhas.append([nome, milhar(len(arr)), sim(ordenacao_correta(arr, saida)), milhar(m.comparacoes),
                       milhar(m.saltos), milhar(m.ligacoes), m.copias, m.profundidade, milhar(a.comparacoes),
                       milhar(a.copias), a.profundidade, decimal(ms_lista), decimal(ms_array)])
    tabela(["entrada", "n", "ordenou", "comp. lista", "saltos", "ponteiros", "cópias", "prof.", "comp. array",
            "cópias array", "prof.", "ms lista", "ms array"], linhas, "<>>>>>>>>>>>>")
    n = 5_000
    lista = SinglyLinkedList(vetor(n, Cenario.ALEATORIO))
    lista.metricas = Metricas()
    lista.get(n // 2)
    print(f"sem índice: buscar o elemento do meio para uma mediana de 3 custou {milhar(lista.metricas.saltos)} saltos "
          "(no array, 1 acesso)")
    print("e a partição de Hoare precisa de um ponteiro andando para trás, que a lista simples não tem (não há prev)")
    print("por isso a lista usa o pivô da cauda (O(1)) e uma única passada para a frente que religa nós: O(n) por "
          "partição, sem nenhuma troca de valores")
    print("o total continua O(n log n) médio e O(n²) no pior (ordenado: profundidade n)")
    print("com muitos repetidos, a parte 'iguais' sai inteira da recursão: a lista faz menos comparações que o array")
    print("no array, acesso direto e localidade de cache; na lista, um ponteiro seguido por nó e nós espalhados na "
          "memória")
    print("mesma ordem de grandeza, constante maior: no aleatório, a lista gasta mais tempo que o array (colunas ms)")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
