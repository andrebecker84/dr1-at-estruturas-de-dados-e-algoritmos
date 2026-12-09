"""Exercício 11: DoublyLinkedList com sentinelas, Deque sobre ela e a bateria de sequências contra collections.deque."""
import random
import time
from collections import deque

from algoritmos.indexador import normalizar
from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, sim, tabela, titulo
from dados import SEMENTE
from estruturas.lista_dupla import Deque, DoublyLinkedList, EstruturaVaziaError


def executar(estrutura, chamada):
    """Executa estrutura.chamada e devolve (texto do resultado, ponteiros escritos)."""
    antes = estrutura.metricas.ligacoes
    try:
        resultado = eval("estrutura." + chamada, {}, {"estrutura": estrutura})
        texto = "None" if resultado is None else repr(resultado)
    except EstruturaVaziaError as erro:
        texto = cor("1;31", type(erro).__name__) + f": {erro}"
    return texto, estrutura.metricas.ligacoes - antes


def demonstrar(estrutura, chamadas):
    linhas = []
    for chamada in chamadas:
        texto, ligacoes = executar(estrutura, chamada)
        linhas.append([chamada, texto, str(estrutura), len(estrutura), ligacoes, sim(estrutura.verificar())])
    tabela(["operação", "devolve", "depois", "len", "ponteiros escritos", "invariantes"], linhas, "<<<>>>")


def tarefa_1():
    titulo("Exercício 11 · Tarefa 1: DoublyLinkedList com nós prev/next e duas sentinelas")
    lista = DoublyLinkedList()
    demonstrar(lista, ["is_empty()", "insert_first(2)", "insert_first(1)", "insert_last(3)", "insert_last(4)",
                       "is_empty()", "delete_first()", "delete_last()", "delete_last()", "delete_first()", "is_empty()",
                       "delete_first()", "delete_last()", "insert_last(7)"])
    lista = DoublyLinkedList(range(1, 6))
    print(f"ida pelos next: {list(lista)} · volta pelos prev: {list(reversed(lista))}")
    print("sentinelas: cabeça ⇄ [nós reais] ⇄ cauda; todo nó real tem prev e next preenchidos, então inserir e "
          "remover nas pontas não tem caso especial")
    print("inserção escreve 4 ponteiros, remoção escreve 2 (e zera os do nó removido): O(1) com qualquer tamanho")


def eh_palindromo(texto):
    """Compara as pontas do deque até sobrar no máximo um caractere: n/2 pares de remoções O(1)."""
    letras = Deque(c for c in normalizar(texto) if c.isalnum())
    while len(letras) > 1:
        if letras.remove_left() != letras.remove_right():
            return False
    return True


def tarefa_2():
    titulo("Exercício 11 · Tarefa 2: Deque sobre a lista duplamente encadeada")
    fila_dupla = Deque()
    demonstrar(fila_dupla, ["insert_right('b')", "insert_left('a')", "insert_right('c')", "peek_left()", "peek_right()",
                            "remove_left()", "remove_right()", "remove_right()", "peek_left()", "peek_right()",
                            "remove_left()", "remove_right()", "insert_left('z')"])
    print("deque vazio: remove_* e peek_* levantam EstruturaVaziaError (subclasse de IndexError) com o nome do método; "
          "não devolvo None")
    print("porque None poderia ser um valor guardado · os nós removidos têm prev e next zerados, e o coletor de "
          "lixo os libera")
    print()
    titulo("uso das duas pontas: palíndromo removendo um caractere de cada lado (sem acentos, pontuação e espaços)")
    frases = ("arara", "Socorram-me, subi no ônibus em Marrocos", "deque", "a", "")
    tabela(["texto", "palíndromo"], [[repr(frase), sim(eh_palindromo(frase))] for frase in frases], "<>")


OPERACOES = ("insert_left", "insert_right", "remove_left", "remove_right", "peek_left", "peek_right")
EQUIVALENTE = {"insert_left": "appendleft", "insert_right": "append", "remove_left": "popleft", "remove_right": "pop"}


def aplicar(meu, oraculo, operacao, valor):
    """Aplica a mesma operação no Deque e no collections.deque e devolve se os dois responderam igual."""
    try:
        if operacao.startswith("insert"):
            getattr(meu, operacao)(valor)
            getattr(oraculo, EQUIVALENTE[operacao])(valor)
            return True, False
        resposta = getattr(meu, operacao)()
    except EstruturaVaziaError:
        return len(oraculo) == 0, True
    if operacao.startswith("remove"):
        esperado = getattr(oraculo, EQUIVALENTE[operacao])()
    else:
        esperado = oraculo[0] if operacao == "peek_left" else oraculo[-1]
    return resposta == esperado, False


def sequencia(nome, n, gerador):
    """Gera n operações do padrão pedido. Os padrões alternam pontas e forçam passagens pelo deque vazio."""
    if nome == "alterna pontas":
        return [OPERACOES[i % 4] for i in range(n)]
    if nome == "pilha (só esquerda)":
        return ["insert_left" if gerador.random() < 0.5 else "remove_left" for _ in range(n)]
    if nome == "fila (direita → esquerda)":
        return ["insert_right" if gerador.random() < 0.55 else "remove_left" for _ in range(n)]
    if nome == "enche e esvazia":
        bloco = [*["insert_left", "insert_right"] * 50, *["remove_right", "remove_left"] * 51]
        return (bloco * (n // len(bloco) + 1))[:n]
    pesos = (3, 3, 3, 3, 1, 1)
    return gerador.choices(OPERACOES, pesos, k=n)


PADROES = ("alterna pontas", "pilha (só esquerda)", "fila (direita → esquerda)", "enche e esvazia", "aleatório")


def tarefa_3():
    titulo("Exercício 11 · Tarefa 3: bateria de sequências, cada operação comparada com collections.deque")
    gerador, linhas, tudo_certo = random.Random(SEMENTE), [], True
    for nome in PADROES:
        for n in (1_000, 100_000):
            meu, oraculo = Deque(), deque()
            iguais, vazias, maior, esvaziou, sempre_valeu = True, 0, 0, 0, True
            for indice, operacao in enumerate(sequencia(nome, n, gerador)):
                igual, em_vazio = aplicar(meu, oraculo, operacao, indice)
                iguais, vazias = iguais and igual, vazias + em_vazio
                maior = max(maior, len(meu))
                if indice % 1_000 == 999:
                    sempre_valeu = sempre_valeu and meu.verificar()
                esvaziou += operacao.startswith("remove") and not em_vazio and len(meu) == 0
            final = iguais and list(meu) == list(oraculo) and list(reversed(meu._lista)) == list(reversed(oraculo))
            invariantes = sempre_valeu and meu.verificar() and len(meu) == len(oraculo)
            tudo_certo = tudo_certo and final and invariantes
            linhas.append([nome, milhar(n), milhar(maior), milhar(esvaziou), milhar(vazias), sim(final),
                           sim(invariantes), decimal(meu.metricas.ligacoes / n, 2)])
    tabela(["sequência", "operações", "maior tamanho", "esvaziou", "ops. em vazio (erro)", "= collections.deque",
            "invariantes", "ponteiros/op."], linhas, "<>>>>>>>")
    print("invariantes conferidas a cada 1.000 operações e no fim de cada sequência · em vazio, o esperado é "
          "EstruturaVaziaError com o oráculo também vazio")
    ok(tudo_certo, "toda resposta, o conteúdo final nos dois sentidos e as invariantes (next.prev, prev.next, tamanho) "
       "conferem")
    print()
    titulo("O(1) nas pontas: 100.000 operações sobre deques já com N elementos")
    linhas = []
    for tamanho in (1_000, 10_000, 100_000, 1_000_000):
        meu = Deque(range(tamanho))
        meu.metricas.zerar()
        inicio = time.perf_counter()
        for valor in range(25_000):
            meu.insert_left(valor)
            meu.remove_right()
            meu.insert_right(valor)
            meu.remove_left()
        nanos = 1e9 * (time.perf_counter() - inicio) / 100_000
        linhas.append([milhar(tamanho), milhar(meu.metricas.ligacoes), decimal(meu.metricas.ligacoes / 100_000, 1),
                       decimal(nanos, 0), sim(meu.verificar() and len(meu) == tamanho)])
    tabela(["N (tamanho)", "ponteiros escritos", "por operação", "ns por operação", "invariantes"], linhas, ">>>>>")
    tabela(["operação", "custo", "motivo"], [
        ["insert_left / insert_right", "O(1)", "4 ponteiros entre a sentinela e o vizinho"],
        ["remove_left / remove_right", "O(1)", "2 ponteiros religam os vizinhos do nó removido"],
        ["peek_left / peek_right", "O(1)", "sentinela.next ou sentinela.prev"],
        ["len / is_empty", "O(1)", "tamanho mantido a cada operação"],
        ["verificar()", "O(n)", "percorre ida e volta: é teste, não entra nas operações"],
    ], "<<<")
    print("os ponteiros por operação ficam em 3,0 e o tempo não cresce com N: o custo independe do tamanho")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
