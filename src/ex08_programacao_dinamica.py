"""Exercício 8: min_coins por recursão pura, memoização na HashTableChained e a árvore de subproblemas."""
import time

from algoritmos.dinamica import (INFINITO, arvore_de_subproblemas, buscar_estado, contar_nos, guloso, indexar_estados,
                                 min_coins, min_coins_memo, moedas_usadas)
from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, sim, tabela, titulo
from dados import MOEDAS, MOEDAS_REAIS
from estruturas.hashtable import HashTableChained
from estruturas.metricas import Metricas
from verificacao import troco_forca_bruta


def pura(amount, coins):
    """Executa a recursão pura e devolve (resultado, métricas, estados distintos, segundos)."""
    metricas, vistos = Metricas(), set()
    inicio = time.perf_counter()
    resultado = min_coins(amount, coins, metricas, ao_visitar=vistos.add)
    return resultado, metricas, len(vistos), time.perf_counter() - inicio


def memoizada(amount, coins):
    """Executa a versão com memo e devolve (resultado, métricas, tabela, segundos)."""
    metricas, memo = Metricas(), HashTableChained()
    inicio = time.perf_counter()
    resultado = min_coins_memo(amount, coins, metricas, memo)
    return resultado, metricas, memo, time.perf_counter() - inicio


def formatar(moedas):
    return "sem solução" if moedas is None else " + ".join(map(str, moedas)) + f"  ({len(moedas)} moedas)"


def tarefa_1():
    titulo(f"Exercício 8 · Tarefa 1: min_coins(amount, coins) por recursão pura, moedas {MOEDAS}")
    print("min_coins(0) = 0 · min_coins(v) = 1 + min(min_coins(v − c) para cada moeda c ≤ v) · sem moeda que "
          "caiba: infinito")
    linhas = []
    for amount in (5, 10, 15, 20, 25, 30):
        resultado, metricas, distintos, segundos = pura(amount, MOEDAS)
        linhas.append([amount, resultado, milhar(metricas.chamadas), distintos, decimal(metricas.chamadas / distintos),
                       metricas.profundidade, decimal(1000 * segundos)])
    tabela(["amount", "mínimo", "chamadas", "subproblemas distintos", "chamadas por subproblema", "profundidade", "ms"],
           linhas, ">>>>>>>")
    print("distintos = amount + 1 (todo valor de 0 a amount reaparece) · chamadas: C(v) = 1 + C(v−1) + C(v−3) + C(v−4)")
    print("a equação x⁴ = x³ + x + 1 tem raiz φ ≈ 1,618: as chamadas crescem ~1,62× por unidade de amount, Θ(φⁿ), "
          "exponencial")
    print()
    titulo("conferência com força bruta e o contraexemplo do guloso")
    linhas = []
    for amount, coins in ((6, MOEDAS), (11, (5, 7)), (7, (2, 4)), (0, MOEDAS), (63, MOEDAS_REAIS), (30, (1, 15, 25))):
        resultado = min_coins_memo(amount, coins)
        linhas.append([amount, str(coins), "infinito" if resultado == INFINITO else resultado,
                       formatar(moedas_usadas(amount, coins)), formatar(guloso(amount, coins)),
                       "sim" if resultado == troco_forca_bruta(amount, coins) else cor("1;31", "não")])
    tabela(["amount", "coins", "min_coins", "uma solução ótima", "guloso (maior moeda primeiro)",
            "igual à força bruta"],
           linhas, "><>><>")
    print("o guloso acerta com moedas reais, mas erra em 6 com (1, 3, 4) e em 30 com (1, 15, 25): é por isso que o "
          "problema pede PD")


def tarefa_2():
    titulo(f"Exercício 8 · Tarefa 2: memoização na HashTableChained (chave = valor que falta), moedas {MOEDAS}")
    linhas = []
    for amount in (5, 10, 15, 20, 25, 30, 100, 800):
        resultado, metricas, memo, segundos = memoizada(amount, MOEDAS)
        chamadas_puras = milhar(pura(amount, MOEDAS)[1].chamadas) if amount <= 30 else cor("2", "inviável")
        linhas.append([amount, resultado, chamadas_puras, milhar(metricas.chamadas), len(memo) + 1,
                       decimal(metricas.chamadas / (amount + 1), 2), memo.rehashes, decimal(1000 * segundos, 2)])
    tabela(["amount", "mínimo", "chamadas sem memo", "chamadas com memo", "estados resolvidos", "chamadas ÷ (amount+1)",
            "rehashes do memo", "ms"], linhas, ">>>>>>>>")
    print(f"com memo, cada valor é resolvido uma vez e abre até {len(MOEDAS)} ramos: chamadas ≤ 1 + amount · |coins|, "
          "O(amount · |coins|) tempo e O(amount) memória")
    print(f"sem memo, Θ(φⁿ): em amount = 30 a recursão pura faz {milhar(pura(30, MOEDAS)[1].chamadas)} chamadas, "
          f"a memoizada faz {memoizada(30, MOEDAS)[1].chamadas}")
    print()
    titulo("a chave do memo: estado mínimo suficiente")
    print("o resultado de uma chamada depende só de (amount, coins); coins não muda dentro de uma execução, então "
          "a chave é amount")
    memo = HashTableChained()
    certo_reais = min_coins_memo(10, MOEDAS_REAIS, memo=memo)
    errado = min_coins_memo(10, MOEDAS, memo=memo)
    certo = min_coins_memo(10, MOEDAS)
    linhas = [["memo novo", str(MOEDAS_REAIS), certo_reais, sim(certo_reais == troco_forca_bruta(10, MOEDAS_REAIS))],
              ["o mesmo memo de cima", str(MOEDAS), errado, sim(errado == certo)],
              ["memo novo", str(MOEDAS), certo, sim(certo == troco_forca_bruta(10, MOEDAS))]]
    tabela(["tabela usada", "coins", "min_coins(10)", "correto"], linhas, "<<>>")
    print(f"reaproveitando a tabela, min_coins(10, {MOEDAS}) devolve {errado}, o valor guardado para a moeda de 10, "
          f"quando o certo é {certo} ({' + '.join(map(str, moedas_usadas(10, MOEDAS)))})")
    print("ou cada execução usa um memo novo (o que o código faz), ou a chave precisa ser (amount, coins); amount "
          "sozinho basta dentro de uma execução")
    ok(errado == certo_reais != certo, "a chave amount é suficiente dentro de uma execução e insuficiente entre "
       "execuções com moedas diferentes")


def desenhar(no, prefixo="", ultimo=True, raiz=True):
    marca = cor("1;33", " (memo)") if no.memo else ""
    rotulo = f"{no.estado} → {no.resultado}{marca}"
    print("  " + (rotulo if raiz else prefixo + ("└─ " if ultimo else "├─ ") + rotulo))
    filhos = no.filhos
    for indice, filho in enumerate(filhos):
        desenhar(filho, "" if raiz else prefixo + ("   " if ultimo else "│  "), indice == len(filhos) - 1, False)


def tarefa_3():
    amount = 6
    titulo(f"Exercício 8 · Tarefa 3: árvore de subproblemas de min_coins({amount}, {MOEDAS}) com memo")
    print("nó = estado (valor que falta) → resultado · filho = transição (pagar 1, 3 ou 4) · (memo) = já "
          "resolvido, vira folha")
    raiz = arvore_de_subproblemas(amount, MOEDAS)
    desenhar(raiz)
    sem_memo = arvore_de_subproblemas(amount, MOEDAS, memoizar=False)
    print(f"{contar_nos(raiz)} nós com memo contra {contar_nos(sem_memo)} sem memo, para {amount + 1} estados "
          "distintos")
    print()
    titulo("busca por um estado na árvore: DFS, porque a árvore não está ordenada pelo estado")
    linhas = []
    for amount, estado in ((6, 2), (20, 7), (20, 21), (25, 26)):
        for memoizar in (True, False):
            raiz = arvore_de_subproblemas(amount, MOEDAS, memoizar)
            metricas = Metricas()
            no, caminho = buscar_estado(raiz, estado, metricas)
            indice = indexar_estados(raiz)
            antes = indice.metricas.comparacoes
            achado = indice.get(estado, None)
            linhas.append([amount, "sim" if memoizar else "não", milhar(contar_nos(raiz)), estado,
                           len(caminho) - 1 if no else cor("2", "ausente"), milhar(metricas.comparacoes),
                           indice.metricas.comparacoes - antes, sim(achado is no)])
    tabela(["amount", "memo", "nós da árvore", "estado buscado", "profundidade do nó", "nós visitados pela DFS",
            "comparações no índice", "mesmo nó"], linhas, ">>>>>>>>")
    print("DFS: O(nós) no pior caso (estado ausente); como o ramo de pagar 1 vem primeiro, o estado v − k aparece na "
          "profundidade k, após k + 1 visitas")
    print("sem memo a árvore tem Θ(φⁿ) nós e a busca herda esse custo · com memo são O(amount · |coins|) nós")
    print("um índice estado → nó na hashtable custa O(nós) para montar e O(1) esperado por busca: vale quando há "
          "muitas buscas")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
