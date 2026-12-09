"""Exercício 3: deduplicação O(n²) → O(n), os k menores por ordenação e por QuickSelect, e a variante em BST."""
import time
from math import log2

from algoritmos.selecao import deduplicate_fast, deduplicate_slow, k_smallest, k_smallest_bst
from apresentacao.terminal import compacta, decimal, executar_partes, milhar, ok, tabela, titulo
from dados import Cenario, com_repetidos, vetor
from estruturas.arvore_busca import BinarySearchTree
from verificacao import dedup_referencia

EXEMPLO = (3, 1, 3, 2, 1, 5, 2, 4, 5)
TAMANHOS_DEDUP = (1_000, 2_000, 4_000, 8_000)


def cronometrar(funcao, entrada):
    inicio = time.perf_counter()
    funcao(entrada)
    return time.perf_counter() - inicio


def tarefa_1():
    titulo(f"Exercício 3 · Tarefa 1: deduplicar {compacta(EXEMPLO)} preservando o primeiro aparecimento")
    lento, rapido = deduplicate_slow(EXEMPLO), deduplicate_fast(EXEMPLO)
    print(f"deduplicate_slow → {compacta(lento[0])} com {lento[1]} comparações · deduplicate_fast → "
          f"{compacta(rapido[0])} com {rapido[1]} comparações")
    print()
    titulo("Comparações em escala: metade dos valores repetidos e todos distintos (o pior caso do slow)")
    linhas, iguais = [], True
    for n in TAMANHOS_DEDUP:
        for nome, entrada in (("metade repetidos", com_repetidos(n, n // 2)),
                              ("todos distintos", vetor(n, Cenario.ALEATORIO))):
            saida_lenta, comp_lenta = deduplicate_slow(entrada)
            saida_rapida, comp_rapida = deduplicate_fast(entrada)
            iguais = iguais and saida_lenta == saida_rapida == dedup_referencia(entrada)
            linhas.append([milhar(n), nome, milhar(len(saida_rapida)), milhar(comp_lenta), milhar(comp_rapida),
                           decimal(comp_rapida / n, 2), f"×{milhar(round(comp_lenta / comp_rapida))}",
                           decimal(1000 * cronometrar(deduplicate_slow, entrada)),
                           decimal(1000 * cronometrar(deduplicate_fast, entrada))])
    tabela(["n", "entrada", "únicos", "comp slow", "comp fast", "fast ÷ n", "slow ÷ fast", "ms slow", "ms fast"],
           linhas, "><>>>>>>>")
    ok(iguais, "as duas versões devolvem a mesma lista, igual à referência dict.fromkeys, nos 8 casos")
    print("slow: cada valor é comparado com todos os já aceitos, até n(n − 1)/2 · fast: só com as chaves do mesmo "
          "bucket, menos de 1 por valor (α ≤ 0,75)")


def tarefa_2():
    titulo("Exercício 3 · Tarefa 2: os k menores ordenando tudo (A) ou com QuickSelect (B), vetor aleatório")
    linhas, iguais = [], True
    for n in (1_000, 10_000, 100_000):
        entrada = vetor(n, Cenario.ALEATORIO)
        for k in dict.fromkeys((1, 10, n // 100, n // 10, n // 2)):
            (a, m_a), (b, m_b) = k_smallest(entrada, k, "A"), k_smallest(entrada, k, "B")
            iguais = iguais and sorted(b) == a == sorted(entrada)[:k]
            linhas.append([milhar(n), milhar(k), milhar(m_a.comparacoes), milhar(m_b.comparacoes),
                           f"×{decimal(m_a.comparacoes / m_b.comparacoes)}", milhar(m_a.copias), milhar(m_b.copias),
                           decimal(m_b.comparacoes / n, 2)])
    tabela(["n", "k", "comp A (sort)", "comp B (select)", "A ÷ B", "cópias A", "cópias B", "B ÷ n"], linhas, ">>>>>>>>")
    ok(iguais, "B devolve os mesmos k menores que A (fora de ordem: ordenar os k custaria mais O(k log k))")
    print("A paga O(n log n) qualquer que seja k; B fica em O(n) médio, entre 1 e 4 comparações por elemento, e não "
          "cresce com n")


def tarefa_3():
    n, ks = 2_000, (1, 10, 200)
    titulo(f"Exercício 3 · Tarefa 3: k_smallest_bst com {milhar(n)} valores, em três ordens de inserção")
    linhas, iguais = [], True
    alturas = {}
    for ordem, cenario in (("aleatória", Cenario.ALEATORIO), ("crescente", Cenario.ORDENADO),
                           ("decrescente", Cenario.REVERSO)):
        entrada = vetor(n, cenario)
        arvore = BinarySearchTree(entrada)
        construcao = arvore.metricas.comparacoes
        alturas[ordem] = arvore.height()
        linha = [ordem, milhar(alturas[ordem]), milhar(construcao)]
        for k in ks:
            saida, metricas = k_smallest_bst(arvore.root, k)
            iguais = iguais and saida == sorted(entrada)[:k]
            linha.append(milhar(metricas.saltos))
        linhas.append(linha)
    tabela(["inserção", "altura h", "comparações para construir", *[f"nós visitados k = {k}" for k in ks]], linhas,
           "<>>>>>")
    ok(iguais, "os k menores da BST conferem com sorted(entrada)[:k] nas três árvores")
    print(f"aleatória: h = {alturas['aleatória']}, perto de 2·log₂ n ≈ {decimal(2 * log2(n), 0)}, e a busca custa "
          "O(h + k) · crescente: a raiz já é o menor, O(k)")
    print("mas construir a árvore crescente custou n(n−1)/2 comparações")
    print("decrescente: a árvore vira uma lista encadeada pela esquerda; o menor está no fundo e qualquer k custa "
          "O(n) só para chegar a ele")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
