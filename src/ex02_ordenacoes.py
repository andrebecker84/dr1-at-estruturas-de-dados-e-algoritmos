"""Exercício 2: Bubble, Selection e Insertion Sort instrumentados, quatro padrões de entrada e a ordenação por BST."""
from math import log2

from algoritmos.ordenacao import bubble_sort, insertion_sort, ordenar_por_bst, selection_sort
from apresentacao.terminal import compacta, decimal, executar_partes, milhar, ok, tabela, titulo
from dados import Cenario, vetor
from estruturas.arvore_busca import BinarySearchTree
from verificacao import ordenacao_correta

ALGORITMOS = (("bubble", bubble_sort), ("selection", selection_sort), ("insertion", insertion_sort))
TAMANHOS = (250, 500, 1_000, 2_000)
EXEMPLO = (5, 2, 4, 6, 1, 3)


def tarefa_1():
    titulo(f"Exercício 2 · Tarefa 1: as três ordenações em {compacta(EXEMPLO)} (troca = 3 cópias)")
    linhas = []
    for nome, algoritmo in ALGORITMOS:
        saida, metricas = algoritmo(EXEMPLO)
        linhas.append([nome, compacta(saida), metricas.comparacoes, metricas.copias])
    tabela(["algoritmo", "saída", "comparações", "cópias"], linhas, "<<>>")
    print("insertion: cada passada copia o elemento para temp (1), desloca os maiores (1 por casa) e grava temp (1)")
    print()
    n = 100
    reverso = vetor(n, Cenario.REVERSO)
    quadratico = n * (n - 1) // 2
    resultados = {nome: algoritmo(reverso)[1] for nome, algoritmo in ALGORITMOS}
    titulo(f"Pior caso conferido com as fórmulas: vetor reverso, n = {n}")
    formulas = {"bubble": "3·n(n−1)/2", "selection": "3·⌊n/2⌋", "insertion": "n(n−1)/2 + 2(n−1)"}
    tabela(["algoritmo", "comparações", "fórmula", "cópias", "fórmula"],
           [[nome, milhar(m.comparacoes), "n(n−1)/2", milhar(m.copias), formulas[nome]]
            for nome, m in resultados.items()],
           "<><><")
    ok(resultados["bubble"].comparacoes == quadratico and resultados["bubble"].copias == 3 * quadratico,
       "bubble: n(n−1)/2 comparações e uma troca por comparação")
    ok(resultados["selection"].copias == 3 * (n // 2),
       "selection: só ⌊n/2⌋ trocas, porque cada uma põe dois valores no lugar")
    ok(resultados["insertion"].copias == quadratico + 2 * (n - 1),
       "insertion: n(n−1)/2 deslocamentos mais temp e gravação")


def tarefa_2():
    titulo("Exercício 2 · Tarefa 2: comparações e cópias por padrão de entrada (semente 42)")
    linhas, corretas, custos = [], True, {}
    for cenario in Cenario:
        for n in TAMANHOS:
            entrada, linha = vetor(n, cenario), [cenario, milhar(n)]
            for nome, algoritmo in ALGORITMOS:
                saida, metricas = algoritmo(entrada)
                corretas = corretas and ordenacao_correta(entrada, saida)
                custos[(nome, cenario, n)] = metricas
                linha += [milhar(metricas.comparacoes), milhar(metricas.copias)]
            linhas.append(linha)
    tabela(["padrão", "n", "bubble comp", "bubble cópias", "selection comp", "selection cópias", "insertion comp",
            "insertion cópias"], linhas, "<>>>>>>>")
    print()
    n = TAMANHOS[-1]
    titulo(f"Quem mais ganha com o quase ordenado (n = {milhar(n)}): custo em relação ao aleatório")
    linhas = []
    for nome, _ in ALGORITMOS:
        quase, aleatorio = custos[(nome, Cenario.QUASE_ORDENADO, n)], custos[(nome, Cenario.ALEATORIO, n)]
        dobro = custos[(nome, Cenario.ALEATORIO, n)].comparacoes / custos[(nome, Cenario.ALEATORIO, n // 2)].comparacoes
        linhas.append([nome, milhar(quase.comparacoes), decimal(100 * quase.comparacoes / aleatorio.comparacoes) + "%",
                       milhar(quase.copias), decimal(100 * quase.copias / max(1, aleatorio.copias)) + "%",
                       f"×{decimal(dobro, 2)}"])
    tabela(["algoritmo", "comp quase ordenado", "do aleatório", "cópias quase ordenado", "do aleatório",
            "comp ao dobrar n (aleatório)"], linhas, "<>>>>>")
    tartaruga = vetor(n, Cenario.ORDENADO)
    tartaruga.append(tartaruga.pop(0) - 1)  # o menor valor no fim: ainda quase ordenado, só 1 elemento fora do lugar
    custo = {nome: algoritmo(tartaruga)[1].comparacoes for nome, algoritmo in ALGORITMOS}
    print(f"quase ordenado com o menor no fim: bubble {milhar(custo['bubble'])}, selection "
          f"{milhar(custo['selection'])}, insertion {milhar(custo['insertion'])} comparações")
    ok(corretas, f"as {len(Cenario) * len(TAMANHOS) * len(ALGORITMOS)} ordenações conferem com a entrada e estão "
                 "em ordem")
    print("insertion custa n − 1 + inversões, qualquer que seja a posição da desordem")
    print("o bubble precisa de uma passada por casa que um elemento recua, e o menor no fim recua n − 1 casas")


def em_ordem(arvore):
    return " ".join(f"{no.key}×{no.count}" if no.count > 1 else str(no.key) for no in arvore.in_order())


def operacoes_bst():
    arvore = BinarySearchTree([50, 30, 70, 20, 40, 60, 80, 30])
    titulo("Exercício 2 · Tarefa 3: a BST, inserida com [50 30 70 20 40 60 80 30] (a repetida soma no count do nó)")
    passos = [("search(60)", "search", 60, "achou na descida 50 → 70 → 60"), ("search(65)", "search", 65, "ausente"),
              ("delete(20)", "delete", 20, "folha: só sai"), ("delete(30)", "delete", 30, "repetida: count 2 → 1"),
              ("delete(30)", "delete", 30, "um filho (40) sobe para o lugar"),
              ("delete(50)", "delete", 50, "dois filhos: recebe o sucessor 60"),
              ("delete(99)", "delete", 99, "ausente")]
    linhas = []
    for rotulo, operacao, chave, caso in passos:
        arvore.metricas.zerar()
        resultado = getattr(arvore, operacao)(chave)
        texto = ("nó " + str(resultado.key) if resultado else "None") if operacao == "search" else str(resultado)
        linhas.append([rotulo, texto, arvore.metricas.comparacoes, caso, em_ordem(arvore), arvore.root.key,
                       arvore.height(), "sim" if arvore.verificar() else "não"])
    tabela(["operação", "devolve", "comparações", "caso", "in-order depois", "raiz", "altura", "invariante"], linhas,
           "<<><<>>>")
    print("invariante conferida a cada passo: esquerda < nó < direita em toda a árvore, e contagem de nós e "
          "ocorrências")
    print()


def tarefa_3():
    operacoes_bst()
    titulo("Ordenar com a BST (inserções + in-order) e comparar com o Insertion Sort")
    linhas, validas = [], True
    for cenario in Cenario:
        for n in (500, 2_000):
            entrada = vetor(n, cenario)
            saida, m_bst, arvore = ordenar_por_bst(entrada)
            validas = validas and ordenacao_correta(entrada, saida) and arvore.verificar()
            _, m_ins = insertion_sort(entrada)
            vencedor = "BST" if m_bst.comparacoes < m_ins.comparacoes else "insertion"
            linhas.append([cenario, milhar(n), milhar(m_bst.comparacoes), milhar(arvore.height()),
                           decimal(m_bst.comparacoes / (n * log2(n)), 2), milhar(m_ins.comparacoes),
                           milhar(m_ins.copias), vencedor])
    tabela(["padrão", "n", "BST comparações", "altura", "BST ÷ n·log₂ n", "insertion comp", "insertion cópias",
            "menos comparações"], linhas, "<>>>>>><")
    ok(validas, "in-order de todas as árvores igual à entrada ordenada, e a invariante da BST vale em todas")
    print("ordenado, reverso e quase ordenado degeneram a BST numa lista (altura ≈ n): n(n−1)/2 comparações, O(n²)")
    print("aleatório: altura perto de 2·log₂ n e ≈ 1,1·n·log₂ n comparações, O(n log n), contra ≈ n²/4 do insertion")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
