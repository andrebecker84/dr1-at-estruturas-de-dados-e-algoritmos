"""Exercício 1: busca linear e binária instrumentadas, pré-condição com falha rápida e busca em lista encadeada."""
import random
import sys
import time
from math import floor, log2

from algoritmos.busca import (PreCondicaoViolada, binary_search, linear_search, linear_search_linked,
                              posicoes_da_amostra, verificar_amostral, verificar_completa)
from apresentacao.terminal import decimal, milhar, ok, porcentagem, tabela, titulo, executar_partes
from dados import CENARIOS_DE_BUSCA, SEMENTE, Cenario, vetor
from estruturas.lista_encadeada import SinglyLinkedList

ESCALAS = (100, 1_000, 10_000, 100_000, 1_000_000)
ALVOS = 15                                  # alvos presentes sorteados para o caso médio
AMOSTRAS = 200                              # vetores desordenados por tipo no teste de falso positivo


def alvos_presentes(arr, semente=SEMENTE):
    """Um alvo sorteado em cada um de ALVOS trechos iguais do vetor (amostra estratificada): a média das
    posições fica perto de n/2. As posições são as mesmas em todos os cenários, para comparar."""
    gerador = random.Random(semente)
    return [arr[int((i + gerador.random()) * len(arr) / ALVOS)] for i in range(ALVOS)]


def media(valores):
    return sum(valores) / len(valores)


def custo_binaria(arr, alvos):
    """Comparações médias da binária nos alvos presentes e no alvo ausente (um ímpar)."""
    presentes = [binary_search(arr, alvo, None)[1] for alvo in alvos]
    return media(presentes), binary_search(arr, 1, None)[1]


def tarefa_1():
    titulo("Exercício 1 · Tarefa 1: comparações de chaves por cenário e escala (alvo ausente = número ímpar)")
    linhas, corretas, limites = [], True, True
    for n in ESCALAS:
        for cenario in CENARIOS_DE_BUSCA:
            arr = vetor(n, cenario)
            alvos = alvos_presentes(arr)
            melhor = linear_search(arr, arr[0])[1]
            medio = media([linear_search(arr, alvo)[1] for alvo in alvos])
            pior = linear_search(arr, 1)[1]
            corretas = corretas and all(arr[linear_search(arr, alvo)[0]] == alvo for alvo in alvos[:3])
            try:
                medio_bin, pior_bin = custo_binaria(arr, alvos) if verificar_amostral(arr)[0] else (None, None)
                binaria = [decimal(medio_bin), milhar(pior_bin)] if medio_bin else ["recusada", "pré-condição"]
                limites = limites and (pior_bin is None or pior_bin <= 2 * floor(log2(n)) + 2)
            except PreCondicaoViolada:
                binaria = ["recusada", "pré-condição"]
            linhas.append([milhar(n), cenario, milhar(melhor), milhar(round(medio)), milhar(pior), *binaria,
                           decimal(log2(n))])
    tabela(["n", "cenário", "linear melhor", "linear médio", "linear pior", "binária média", "binária pior",
            "log₂ n"], linhas, "><>>>>>>")
    print("linear: o custo depende da posição do alvo, não da ordem do vetor; as mesmas posições dão as mesmas "
          "contagens")
    arr = vetor(1_000_000, Cenario.ALEATORIO)
    ordenado = sorted(arr)
    print("reverso e aleatório: a binária recusa o vetor (Tarefa 2)")
    print("depois de ordenar uma cópia, ela custa o mesmo que no ordenado: "
          f"{decimal(custo_binaria(ordenado, alvos_presentes(arr))[0])} comparações em média (n = 10⁶)")
    ok(corretas and binary_search(ordenado, ordenado[123_456], None)[0] == 123_456 and linear_search(arr, 1)[0] == -1,
       "posições corretas para alvos presentes e -1 para ausentes, nas duas buscas")
    ok(all(linha[4] == linha[0] for linha in linhas),
       "linear no pior caso: exatamente n comparações, em qualquer cenário")
    ok(limites, "binária: no máximo 2·⌊log₂ n⌋ + 2 comparações (igualdade e menor contam separadas)")


def desordenar(n, tipo, gerador):
    arr = vetor(n, Cenario.ORDENADO)
    if tipo == "aleatório":
        gerador.shuffle(arr)
    elif tipo == "reverso":
        arr.reverse()
    elif tipo == "quase ordenado (5%)":
        for _ in range(n // 20):
            i = gerador.randrange(n - 1)
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
    elif tipo == "uma troca de vizinhos":
        i = gerador.randrange(n - 1)
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    else:                                   # um elemento levado para longe
        i, j = sorted(gerador.sample(range(n), 2))
        arr.insert(j, arr.pop(i))
    return arr


def tarefa_2():
    titulo("Exercício 1 · Tarefa 2: verificar a pré-condição custa menos que ordenar")
    linhas = []
    for n in ESCALAS:
        arr = vetor(n, Cenario.ORDENADO)
        linhas.append([milhar(n), milhar(verificar_amostral(arr)[1]), milhar(verificar_completa(arr)[1]),
                       milhar(round(n * log2(n))), milhar(2 * floor(log2(n)) + 2)])
    tabela(["n", "amostral O(log n)", "completa O(n)", "ordenar ≈ n·log₂ n", "a própria busca (pior)"], linhas, ">>>>>")
    print()
    titulo(f"Falso positivo: {AMOSTRAS} vetores fora de ordem de cada tipo, n = 10.000")
    gerador, linhas = random.Random(SEMENTE), []
    for tipo in ("aleatório", "reverso", "quase ordenado (5%)", "uma troca de vizinhos", "um elemento deslocado"):
        vetores = [desordenar(10_000, tipo, gerador) for _ in range(AMOSTRAS)]
        amostral = sum(not verificar_amostral(arr)[0] for arr in vetores)
        completa = sum(not verificar_completa(arr)[0] for arr in vetores)
        linhas.append([tipo, porcentagem(amostral / AMOSTRAS), porcentagem(completa / AMOSTRAS),
                       porcentagem(1 - amostral / AMOSTRAS)])
    tabela(["vetor fora de ordem", "detectados (amostral)", "detectados (completa)", "falso positivo (amostral)"],
           linhas, "<>>>")
    try:
        binary_search([2, 4, 6, 8, 10, 12, 14, 18, 16, 20], 16)
    except PreCondicaoViolada as erro:
        print(f"detectado: PreCondicaoViolada · {erro}")
    escondido = [2, 4, 6, 10, 8, 12, 14, 16, 18, 20]
    print(f"falso positivo: em {escondido} a troca 10/8 fica fora da amostra {posicoes_da_amostra(10)}")
    print(f"a verificação passa e binary_search(…, 10) devolve {binary_search(escondido, 10)[0]}, embora 10 esteja na "
          "posição 3")
    ok(all(verificar_amostral(vetor(n, Cenario.ORDENADO))[0] for n in ESCALAS),
       "nenhum falso negativo: um vetor ordenado nunca é recusado")


def binaria_por_indice(lista, target):
    """Busca binária usando get(i) da lista encadeada: cada acesso ao meio percorre a lista desde a cabeça."""
    inicio, fim = 0, len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        valor = lista.get(meio)
        if valor == target:
            return meio
        inicio, fim = (meio + 1, fim) if valor < target else (inicio, meio - 1)
    return -1


def cronometrar(funcao, *args, repeticoes):
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        funcao(*args)
    return (time.perf_counter() - inicio) / repeticoes


def tarefa_3():
    titulo("Exercício 1 · Tarefa 3: a mesma busca linear em array e em SinglyLinkedList "
           "(vetor aleatório, alvo ausente)")
    linhas, iguais = [], True
    for n in ESCALAS:
        arr = vetor(n, Cenario.ALEATORIO)
        lista = SinglyLinkedList(arr)
        _, comp_array = linear_search(arr, 1)
        _, comp_lista, saltos = linear_search_linked(lista, 1)
        iguais = iguais and comp_array == comp_lista and all(
            linear_search(arr, alvo)[:2] == linear_search_linked(lista, alvo)[:2] for alvo in alvos_presentes(arr)[:5])
        repeticoes = max(1, 200_000 // n)
        t_array = cronometrar(linear_search, arr, 1, repeticoes=repeticoes)
        t_lista = cronometrar(linear_search_linked, lista, 1, repeticoes=repeticoes)
        linhas.append([milhar(n), milhar(comp_array), milhar(comp_lista), milhar(saltos),
                       decimal(t_array * 1e9 / n), decimal(t_lista * 1e9 / n), f"×{decimal(t_lista / t_array, 2)}"])
    tabela(["n", "comparações array", "comparações lista", "saltos (next)", "ns/elemento array",
            "ns/elemento lista", "lista ÷ array"], linhas, ">>>>>>>")
    print()
    titulo("Sem acesso por índice, a busca binária deixa de ser logarítmica")
    linhas = []
    for n in (1_000, 10_000, 100_000):
        lista = SinglyLinkedList(range(0, 2 * n, 2))
        lista.metricas.zerar()
        binaria_por_indice(lista, 1)
        linhas.append([milhar(n), milhar(2 * floor(log2(n)) + 2), milhar(lista.metricas.saltos),
                       decimal(lista.metricas.saltos / n, 2)])
    tabela(["n", "comparações (como no array)", "saltos para chegar aos meios", "saltos ÷ n"], linhas, ">>>>")
    ok(iguais, "mesmos dados, mesmas posições e mesmas comparações no array e na lista")
    arr = vetor(1_000, Cenario.ALEATORIO)
    print(f"memória por elemento: array {decimal((sys.getsizeof(arr) - sys.getsizeof([])) / len(arr))} bytes (uma "
          f"referência) · lista {sys.getsizeof(SinglyLinkedList(arr).head)} bytes (um objeto nó com value e next)")
    print("a diferença está no acesso: o array calcula o endereço de arr[i]; a lista só chega ao nó i seguindo i "
          "ponteiros")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
