"""Exercício 12: motor de indexação e consulta com hashtable, lista encadeada, BST, pilha, fila, QuickSort e PD."""
import textwrap
import time
from math import log2

from algoritmos.dinamica import edicao_memo, edicao_pura
from algoritmos.indexador import (ConsultaInvalida, MotorDeBusca, para_posfixa, tokenizar,
                                  tokens_da_consulta)
from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, porcentagem, sim, tabela, titulo
from dados import CONSULTAS, CONSULTAS_COM_ERRO, CONSULTAS_INVALIDAS, DOCUMENTOS, corpus_sintetico
from estruturas.metricas import Metricas
from verificacao import consulta_referencia, levenshtein_iterativo


def motor():
    return MotorDeBusca(DOCUMENTOS)


def cortar(texto, largura):
    return texto if len(texto) <= largura else texto[:largura - 1] + "…"


def tarefa_1():
    titulo(f"Exercício 12 · Tarefa 1: índice invertido sobre {len(DOCUMENTOS)} documentos definidos em dados.py")
    tabela(["doc", "texto"], [[doc_id, texto] for doc_id, texto in enumerate(DOCUMENTOS)], "><")
    tokens = tokenizar(DOCUMENTOS[3])
    print("tokenizar(doc 3): minúsculas, sem acento, sem pontuação e sem stopwords, com a posição original de cada "
          "termo")
    print("  " + " ".join(f"{termo}@{posicao}" for posicao, termo in tokens))
    m = motor()
    indice = m.indice
    print(f"índice: {len(indice)} termos · {m.tokens_indexados} tokens · HashTableChained com {indice.capacidade} "
          f"buckets, carga {decimal(indice.fator_de_carga, 2)}, {indice.rehashes} rehashes, maior bucket "
          f"{max(indice.comprimentos())}")
    print()
    titulo("termo → SinglyLinkedList de ocorrências (doc_id, posições), em ordem de doc_id")
    linhas = [[termo, len(m.ocorrencias(termo)), str(m.ocorrencias(termo))] for termo in
              ("busca", "arvore", "lista", "encadeada", "hash", "ordem")]
    tabela(["termo", "df", "ocorrências"], linhas, "<><")
    print()
    titulo(f"BST de termos: {m.termos.distintas} nós, altura {m.termos.height()} (a mínima seria "
           f"{m.termos.distintas.bit_length() - 1})")
    vocabulario = m.vocabulario()
    print(textwrap.fill(" ".join(vocabulario), 146, initial_indent="  ", subsequent_indent="  ", max_lines=3,
                        placeholder=" …"))
    linhas = []
    for termo in ("busca", "quicksort", "arvore", "deque", "heap", "zebra"):
        m.termos.metricas.zerar()
        no = m.termos.search(termo)
        linhas.append([termo, sim(no is not None), m.termos.metricas.comparacoes, len(no.value) if no else 0])
    tabela(["busca na BST", "achou", "comparações", "df"], linhas, "<>>>")
    ok(vocabulario == sorted(indice.keys()) and m.termos.verificar() and indice.verificar(),
       "in-order da BST = chaves da hashtable ordenadas; invariantes das duas estruturas conferem")


def tarefa_2():
    m = motor()
    titulo("Exercício 12 · Tarefa 2: consultas booleanas (Stack: infixa → pós-fixa → avaliação)")
    termos_por_doc = [{termo for _, termo in tokenizar(texto)} for texto in DOCUMENTOS]
    linhas, todas = [], True
    for consulta in CONSULTAS:
        tokens = tokens_da_consulta(consulta)
        posfixa = para_posfixa(tokens)
        doc_ids, _, metricas = m.consultar(consulta)
        esperado = consulta_referencia(DOCUMENTOS, termos_por_doc, posfixa)
        todas = todas and doc_ids == esperado
        linhas.append([consulta, " ".join(tokens), " ".join(posfixa), str(doc_ids), metricas.comparacoes,
                       sim(doc_ids == esperado)])
    tabela(["consulta", "tokens (AND implícito)", "pós-fixa", "doc_ids", "comparações", "= referência"], linhas,
           "<<<<>>")
    ok(todas, "as 8 respostas batem com a avaliação por conjuntos (set) feita à parte")
    print("NOT > AND > OR · AND: intercalação das listas crescentes · OR: intercalação sem repetir · NOT: complemento "
          "em relação aos doc_ids")
    print(f"operadores só em maiúsculas, como nos buscadores: 'and' minúsculo é termo, e consultar('and') = "
          f"{m.consultar('and')[0]} (o doc que fala dos operadores)")
    linhas = []
    for consulta in CONSULTAS_INVALIDAS + ("", "hash AND ###"):
        try:
            m.consultar(consulta)
            resultado = "aceita"
        except ConsultaInvalida as erro:
            resultado = cor("1;31", "ConsultaInvalida") + f": {erro}"
        linhas.append([repr(consulta), resultado])
    tabela(["consulta inválida", "resultado"], linhas, "<<")
    print()
    d = m.diagnostico()
    titulo(f"diagnóstico da BST por largura (Queue): {d.termos} termos, altura {d.altura} contra mínima {d.minima}, "
           f"{porcentagem(d.equilibrados)} dos nós com |h(esq) − h(dir)| ≤ 1")
    linhas = [[nivel, quantos, porcentagem(ocupacao, 0), cortar(" ".join(termos), 96)]
              for nivel, quantos, ocupacao, termos in d.niveis]
    tabela(["nível", "termos", "ocupação (÷ 2ⁿ)", "termos do nível, da esquerda para a direita"], linhas, ">>><")
    print(f"os níveis 0 a {sum(ocupacao == 1 for _, _, ocupacao, _ in d.niveis) - 1} estão cheios; depois a "
          "ocupação cai e a árvore se alonga")
    print(f"inserida na ordem de aparição dos termos, sem rebalanceamento, ela fica {d.altura - d.minima} níveis acima "
          "da mínima: a busca custa até h + 1 comparações")


def mostrar_ranking(m, consulta):
    resultado = m.buscar(consulta)
    linhas = []
    for posicao, (doc_id, score) in enumerate(resultado.ranking, 1):
        detalhes = []
        termos_da_consulta = [t for t in para_posfixa(tokens_da_consulta(consulta)) if t not in ("AND", "OR", "NOT")]
        for termo in dict.fromkeys(termos_da_consulta):
            ocorrencia = next((o for o in m.ocorrencias(termo) if o.doc_id == doc_id), None)
            if ocorrencia:
                detalhes.append(f"{termo}: tf {len(ocorrencia.posicoes)}, 1ª pos. {ocorrencia.posicoes[0]}")
        linhas.append([posicao, doc_id, decimal(score, 3), " · ".join(detalhes), cortar(DOCUMENTOS[doc_id], 52)])
    tabela(["#", "doc", "score", "termos no documento", "texto"], linhas, ">>><<")
    mo = resultado.m_ordenacao
    print(f"QuickSort (mediana de 3, short 8) sobre {len(resultado.ranking)} pares (−score, doc_id): {mo.comparacoes} "
          f"comparações, {mo.copias} cópias, {mo.chamadas} chamadas")


def tarefa_3():
    m = motor()
    titulo("Exercício 12 · Tarefa 3: ranqueamento, score = Σ tf · idf + 1/(1 + primeira posição)")
    mostrar_ranking(m, "busca OR lista OR arvore")
    print("idf = log₂(1 + N/df): termo raro pesa mais · a posição premia o termo que aparece no começo do texto")
    grande = MotorDeBusca(corpus_sintetico(4_000, 40))
    linhas = []
    for consulta in ("t900 OR t901", "t30 OR t31", "t5 OR t6", "t1 OR t2"):
        resultado = grande.buscar(consulta)
        r, mo = len(resultado.ranking), resultado.m_ordenacao
        scores = [score for _, score in resultado.ranking]
        linhas.append([consulta, milhar(r), milhar(mo.comparacoes), milhar(mo.copias), mo.profundidade,
                       decimal(mo.comparacoes / (r * log2(r)), 2), sim(scores == sorted(scores, reverse=True))])
    tabela(["consulta (4.000 docs Zipf)", "resultados r", "comparações", "cópias", "profundidade", "comp. ÷ r·log₂ r",
            "ordem decrescente"], linhas, "<>>>>>>")
    print("comparações ≈ 1,1 · r·log₂ r e profundidade ≈ 2·log₂ r: o QuickSort do ranqueamento fica no caso médio, "
          "O(r log r)")
    print()
    titulo("sugestão para termos ausentes: distância de edição com memo na HashTableChained (chave (i, j))")
    linhas = []
    for consulta in CONSULTAS_COM_ERRO:
        resultado = m.buscar(consulta)
        for termo, sugestao in resultado.sugestoes.items():
            pura, memo = Metricas(), Metricas()
            edicao_pura(termo, sugestao[0], pura)
            edicao_memo(termo, sugestao[0], memo)
            corrigida = consulta.replace(termo, sugestao[0])
            linhas.append([repr(consulta), termo, f"{sugestao[0]} (distância {sugestao[1]})", milhar(pura.chamadas),
                           memo.chamadas, sim(sugestao[1] == levenshtein_iterativo(termo, sugestao[0])),
                           f"{corrigida!r} → {[doc for doc, _ in m.buscar(corrigida).ranking]}"])
        if not resultado.sugestoes:
            linhas.append([repr(consulta), cor("2", "nenhum"), cor("2", "todos os termos existem"), "", "", "",
                           f"{[doc for doc, _ in resultado.ranking]}"])
    tabela(["consulta", "ausente", "você quis dizer", "chamadas sem memo", "com memo", "= Levenshtein",
            "refazendo a busca"],
           linhas, "<<<>>><")
    a, b = "ordenacao", "ordenada"
    pura, memo = Metricas(), Metricas()
    edicao_pura(a, b, pura)
    edicao_memo(a, b, memo)
    print(f"{a!r} × {b!r}: {milhar(pura.chamadas)} chamadas sem memo (≈ 3^min(m, n)) contra {memo.chamadas} com memo "
          f"(≤ 3·(m+1)(n+1)): O(m·n) estados")
    print()
    titulo("custo assintótico (T tokens, V termos, h altura da BST, N documentos, q termos na consulta, r resultados)")
    tabela(["etapa", "custo", "de onde vem"], [
        ["indexação", "O(T) esperado + O(V · h)",
         "1 put/get na hashtable e 1 insert_last O(1) por token; 1 insert na BST por termo novo"],
        ["listagem e busca de termo", "O(V) · O(h)", "in-order com Stack · descida na BST (h ≥ log₂ V)"],
        ["parsing da consulta", "O(t)", "shunting-yard: cada token entra e sai da Stack uma vez"],
        ["AND / OR", "O(|a| + |b|)", "intercalação de listas crescentes; AND adaptativo: O(|a| · log |b|)"],
        ["NOT", "O(N)", "complemento em relação a todos os doc_ids"],
        ["ranqueamento", "O(Σ df + r · q) + O(r log r)", "tabela doc_id → ocorrência por termo; QuickSort médio"],
        ["sugestão", "O(V · m · n)", "uma distância de edição O(m·n) por termo do vocabulário (antes da poda)"],
        ["diagnóstico", "O(V)", "percurso em largura com a Queue"],
    ], "<<<")


def tarefa_4():
    m = motor()
    linhas = []
    for termo in ("hahs", "arvroe", "quicksrot", "memorizacao", "deqeu", "xyz"):
        resposta = {}
        for podar in (False, True):
            metricas = Metricas()
            inicio = time.perf_counter()
            resposta[podar] = m.sugerir(termo, podar=podar, metricas=metricas)
            ms = 1000 * (time.perf_counter() - inicio)
            resposta[(podar, "ms")] = ms
            resposta[(podar, "chamadas")] = metricas.chamadas
        linhas.append([termo, str(resposta[True]), sim(resposta[True] == resposta[False]),
                       milhar(resposta[(False, "chamadas")]), milhar(resposta[(True, "chamadas")]),
                       porcentagem(1 - resposta[(True, "chamadas")] / resposta[(False, "chamadas")]),
                       decimal(resposta[(False, "ms")], 2), decimal(resposta[(True, "ms")], 2)])
    titulo("Exercício 12 · Tarefa 3 (cont.): otimização 1, poda por comprimento na sugestão (|len(a) − len(b)| ≤ "
           f"distância), vocabulário de {len(m.indice)} termos")
    tabela(["termo", "sugestão (termo, distância)", "mesma resposta", "chamadas sem poda", "com poda", "economia",
            "ms sem", "ms com"], linhas, "<<>>>>>>")
    print("a distância de edição nunca é menor que a diferença de comprimento: termos fora da faixa não podem vencer e "
          "nem são calculados")
    print("o custo segue O(V · m · n) no pior caso, mas o fator V cai para os termos de comprimento parecido")
    print()
    docs = 8_000
    grande = MotorDeBusca(corpus_sintetico(docs, 40))
    titulo("otimização 2: AND adaptativo (busca binária na lista maior quando |a|·log₂|b| < |a| + |b|), "
           f"{milhar(docs)} docs com termos Zipf")
    linhas = []
    for consulta in ("t0 AND t1500", "t1999 AND t0", "t0 AND t1 AND t1999", "t3 AND t40", "t0 AND t1"):
        partes = [grande.doc_ids(t) for t in consulta.split(" AND ")]
        resultados = {}
        for adaptativa in (False, True):
            grande.adaptativa = adaptativa
            resultados[adaptativa] = grande.consultar(consulta)
        mesmo = resultados[True][0] == resultados[False][0]
        sem, com = resultados[False][2].comparacoes, resultados[True][2].comparacoes
        linhas.append([consulta, " · ".join(milhar(len(p)) for p in partes), milhar(len(resultados[True][0])),
                       milhar(sem), milhar(com), decimal(sem / com, 1) + "×", sim(mesmo)])
    tabela(["consulta", "df de cada termo", "resultado", "comparações intercalando", "adaptativo", "ganho",
            "mesma resposta"], linhas, "<>>>>>>")
    print("termo frequente com termo raro: O(|a| · log |b|) em vez de O(|a| + |b|) · dois frequentes: o critério "
          "mantém a intercalação")
    print("próximo passo natural: em cadeias de AND, intersectar primeiro os termos de menor df (t0 AND t1 AND t1999 "
          "faria 2 buscas pequenas)")
    print()
    titulo("indexação em escala (40 palavras por documento)")
    linhas = []
    for docs in (1_000, 2_000, 4_000, 8_000):
        textos = corpus_sintetico(docs, 40)
        inicio = time.perf_counter()
        motor_n = MotorDeBusca(textos)
        segundos = time.perf_counter() - inicio
        linhas.append([milhar(docs), milhar(motor_n.tokens_indexados), milhar(len(motor_n.indice)),
                       decimal(1000 * segundos, 0), decimal(1e6 * segundos / motor_n.tokens_indexados, 2),
                       motor_n.indice.rehashes, decimal(motor_n.indice.fator_de_carga, 2), motor_n.termos.height(),
                       len(motor_n.indice).bit_length() - 1])
    tabela(["documentos", "tokens T", "termos V", "ms", "µs por token", "rehashes", "carga", "altura BST", "mínima"],
           linhas, ">>>>>>>>>")
    print("µs por token estável: indexar é O(T) · a BST não se ajusta sozinha (altura acima da mínima): uma AVL ou "
          "rubro-negra garantiria O(log V)")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3, tarefa_4)
