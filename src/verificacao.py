"""Conferências usadas nos scripts e nos testes. Ficam fora do núcleo para não se misturarem à contagem.

Aqui podem aparecer as ferramentas prontas que os exercícios evitam (sorted, set, dict,
collections.deque), porque servem só de referência independente para conferir o resultado.
"""


def esta_ordenada(seq):
    return all(seq[i] <= seq[i + 1] for i in range(len(seq) - 1))


def mesma_colecao(a, b):
    """Mesmos elementos com as mesmas quantidades, em qualquer ordem."""
    contagem = {}
    for valor in a:
        contagem[valor] = contagem.get(valor, 0) + 1
    for valor in b:
        contagem[valor] = contagem.get(valor, 0) - 1
    return all(quantidade == 0 for quantidade in contagem.values())


def ordenacao_correta(entrada, saida):
    """A saída está em ordem e é uma permutação da entrada."""
    return esta_ordenada(saida) and mesma_colecao(entrada, saida)


def dedup_referencia(seq):
    """Primeiros aparecimentos, na ordem, com o dict do Python."""
    return list(dict.fromkeys(seq))


def consulta_referencia(documentos_tokenizados, termos_por_doc, consulta_posfixa):
    """Avalia a pós-fixa com set, sobre os termos de cada documento: a resposta esperada do motor."""
    todos = set(range(len(documentos_tokenizados)))
    pilha = []
    for token in consulta_posfixa:
        if token == "NOT":
            pilha.append(todos - pilha.pop())
        elif token in ("AND", "OR"):
            b, a = pilha.pop(), pilha.pop()
            pilha.append(a & b if token == "AND" else a | b)
        else:
            pilha.append({d for d in todos if token in termos_por_doc[d]})
    return sorted(pilha.pop())


def levenshtein_iterativo(a, b):
    """Distância de edição pela tabela de baixo para cima, para conferir as versões recursivas."""
    anterior = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        atual = [i]
        for j, cb in enumerate(b, 1):
            atual.append(min(anterior[j] + 1, atual[j - 1] + 1, anterior[j - 1] + (ca != cb)))
        anterior = atual
    return anterior[-1]


def troco_forca_bruta(amount, coins):
    """Menor número de moedas por busca em largura sobre os valores: referência independente da PD."""
    if amount == 0:
        return 0
    vistos, nivel, fronteira = {0}, 0, [0]
    while fronteira:
        nivel += 1
        proxima = []
        for valor in fronteira:
            for moeda in coins:
                soma = valor + moeda
                if soma == amount:
                    return nivel
                if soma < amount and soma not in vistos:
                    vistos.add(soma)
                    proxima.append(soma)
        fronteira = proxima
    return float("inf")
