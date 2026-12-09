"""Programação dinâmica: troco mínimo (Exercício 8) e distância de edição (Exercício 12).

min_coins(amount, coins): menor número de moedas que somam amount, com moedas ilimitadas de cada
valor; INFINITO quando não há como. O estado de uma chamada é só o valor que falta: as moedas são
as mesmas em toda a execução, então entram na chave apenas se a tabela for reaproveitada entre
execuções com moedas diferentes (por isso cada execução usa uma tabela nova).
"""
from estruturas.hashtable import HashTableChained
from estruturas.metricas import Metricas

INFINITO = float("inf")


def _exigir_moedas(amount, coins):
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
        raise ValueError(f"amount deve ser um inteiro não negativo, não {amount!r}")
    if not coins or any(isinstance(c, bool) or not isinstance(c, int) or c <= 0 for c in coins):
        raise ValueError("coins deve ter ao menos uma moeda, todas inteiras e positivas")


# ------------------------------------------------------------------ recursão pura
def min_coins(amount, coins, metricas=None, ao_visitar=None, nivel=1):
    """Recursão pura: 1 + o melhor entre os restos amount − c. Exponencial: cada chamada abre até
    len(coins) ramos e os mesmos restos reaparecem por caminhos diferentes."""
    if nivel == 1:
        _exigir_moedas(amount, coins)
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if ao_visitar:
        ao_visitar(amount)
    if amount == 0:                         # caso base: nada a pagar
        return 0
    melhor = INFINITO
    for moeda in coins:
        if moeda <= amount:
            melhor = min(melhor, 1 + min_coins(amount - moeda, coins, metricas, ao_visitar, nivel + 1))
    return melhor


# ------------------------------------------------------------------ memoização com a HashTableChained
def min_coins_memo(amount, coins, metricas=None, memo=None, nivel=1):
    """A mesma recursão, consultando a tabela antes de resolver um estado e guardando depois.

    Cada valor de 0 a amount é resolvido uma vez e abre até len(coins) ramos: O(amount · len(coins))
    chamadas e O(amount) entradas na tabela.
    """
    if nivel == 1:
        _exigir_moedas(amount, coins)
    metricas = metricas or Metricas()
    memo = memo if memo is not None else HashTableChained()
    metricas.entrar(nivel)
    if amount == 0:
        return 0
    guardado = memo.get(amount, None)
    if guardado is not None:
        return guardado
    melhor = INFINITO
    for moeda in coins:
        if moeda <= amount:
            melhor = min(melhor, 1 + min_coins_memo(amount - moeda, coins, metricas, memo, nivel + 1))
    memo.put(amount, melhor)
    return melhor


def moedas_usadas(amount, coins):
    """Reconstrói uma solução ótima de baixo para cima (tabela iterativa): a lista de moedas, ou None."""
    _exigir_moedas(amount, coins)
    melhor, escolha = [0] + [INFINITO] * amount, [0] * (amount + 1)
    for valor in range(1, amount + 1):
        for moeda in coins:
            if moeda <= valor and melhor[valor - moeda] + 1 < melhor[valor]:
                melhor[valor], escolha[valor] = melhor[valor - moeda] + 1, moeda
    if melhor[amount] == INFINITO:
        return None
    usadas = []
    while amount:
        usadas.append(escolha[amount])
        amount -= escolha[amount]
    return sorted(usadas, reverse=True)


def guloso(amount, coins):
    """Sempre a maior moeda que cabe: rápido, mas nem sempre ótimo (é o contraexemplo da PD)."""
    usadas = []
    for moeda in sorted(coins, reverse=True):
        while moeda <= amount:
            usadas.append(moeda)
            amount -= moeda
    return usadas if amount == 0 else None


# ------------------------------------------------------------------ árvore de subproblemas
class NoEstado:
    __slots__ = ("estado", "filhos", "memo", "resultado")

    def __init__(self, estado, memo=False):
        self.estado, self.memo, self.filhos, self.resultado = estado, memo, [], None


def arvore_de_subproblemas(amount, coins, memoizar=True):
    """Registra uma execução como árvore: cada nó é um estado (o valor que falta) e cada filho é uma
    transição (pagar uma moeda). Com memoizar=True, um estado já resolvido vira folha marcada "memo"."""
    _exigir_moedas(amount, coins)
    memo = HashTableChained()

    def resolver(valor):
        if memoizar and valor in memo:
            no = NoEstado(valor, memo=True)
            no.resultado = memo.get(valor)
            return no
        no = NoEstado(valor)
        melhor = 0 if valor == 0 else INFINITO
        for moeda in coins:
            if moeda <= valor:
                filho = resolver(valor - moeda)
                no.filhos.append(filho)
                melhor = min(melhor, 1 + filho.resultado)
        no.resultado = melhor
        if memoizar:
            memo.put(valor, melhor)
        return no

    return resolver(amount)


def buscar_estado(raiz, estado, metricas=None):
    """Busca em profundidade pelo primeiro nó com o estado pedido: O(nós da árvore) no pior caso, pois
    a árvore não é ordenada pelo estado. Devolve (nó, caminho de estados desde a raiz) ou (None, [])."""
    metricas = metricas or Metricas()
    pendentes = [(raiz, [raiz.estado])]
    while pendentes:
        no, caminho = pendentes.pop()
        metricas.comparacoes += 1
        if no.estado == estado:
            return no, caminho
        for filho in reversed(no.filhos):
            pendentes.append((filho, caminho + [filho.estado]))
            metricas.saltos += 1
    return None, []


def contar_nos(raiz):
    total, pendentes = 0, [raiz]
    while pendentes:
        no = pendentes.pop()
        total += 1
        pendentes.extend(no.filhos)
    return total


def indexar_estados(raiz):
    """Índice estado → primeiro nó, numa HashTableChained: depois de O(nós) para montar, cada busca é O(1) esperado."""
    indice, pendentes = HashTableChained(), [raiz]
    while pendentes:
        no = pendentes.pop()
        if no.estado not in indice:
            indice.put(no.estado, no)
        pendentes.extend(reversed(no.filhos))
    return indice


# ------------------------------------------------------------------ distância de edição (Exercício 12)
def edicao_pura(a, b, metricas=None, i=None, j=None, nivel=1):
    """Levenshtein recursivo sem memo: três ramos por chamada (apagar, inserir, trocar). Exponencial."""
    metricas = metricas or Metricas()
    i, j = len(a) if i is None else i, len(b) if j is None else j
    metricas.entrar(nivel)
    if i == 0 or j == 0:                    # caso base: falta inserir ou apagar o resto
        return i + j
    metricas.comparacoes += 1
    custo = 0 if a[i - 1] == b[j - 1] else 1
    return min(edicao_pura(a, b, metricas, i - 1, j, nivel + 1) + 1,
               edicao_pura(a, b, metricas, i, j - 1, nivel + 1) + 1,
               edicao_pura(a, b, metricas, i - 1, j - 1, nivel + 1) + custo)


def edicao_memo(a, b, metricas=None, memo=None, i=None, j=None, nivel=1):
    """Levenshtein com memo na HashTableChained. Estado mínimo: (i, j), o tamanho dos prefixos; as duas
    palavras são fixas na execução. (len a + 1) · (len b + 1) estados: O(m · n)."""
    metricas = metricas or Metricas()
    memo = memo if memo is not None else HashTableChained()
    i, j = len(a) if i is None else i, len(b) if j is None else j
    metricas.entrar(nivel)
    if i == 0 or j == 0:
        return i + j
    guardado = memo.get((i, j), None)
    if guardado is not None:
        return guardado
    metricas.comparacoes += 1
    custo = 0 if a[i - 1] == b[j - 1] else 1
    resultado = min(edicao_memo(a, b, metricas, memo, i - 1, j, nivel + 1) + 1,
                    edicao_memo(a, b, metricas, memo, i, j - 1, nivel + 1) + 1,
                    edicao_memo(a, b, metricas, memo, i - 1, j - 1, nivel + 1) + custo)
    memo.put((i, j), resultado)
    return resultado
