"""Exercício 5: Stack e Queue de capacidade fixa e a árvore de expressão montada a partir da pós-fixa."""
import sys

from apresentacao.terminal import cor, executar_partes, milhar, ok, sim, tabela, titulo
from estruturas import arvore_expressao as expressao
from estruturas.metricas import Metricas
from estruturas.pilha_fila import (Queue, QueueOverflowError, QueueUnderflowError, Stack, StackOverflowError,
                                   StackUnderflowError)

EXPRESSAO = "3 4 + 2 * 7 /"
INVALIDAS = ("", "+", "3 +", "3 4", "3 4 + 5", "3 x +", "1 2 3 + + *")


def tentar(operacao, *args):
    """Executa e devolve o texto do resultado ou da exceção, para a tabela de passos."""
    try:
        resultado = operacao(*args)
        return "ok" if resultado is None else repr(resultado)
    except (StackOverflowError, StackUnderflowError, QueueOverflowError, QueueUnderflowError) as erro:
        return cor("1;31", type(erro).__name__) + f": {erro}"


def tarefa_1():
    titulo("Exercício 5 · Tarefa 1: Stack(3), com overflow e underflow")
    pilha, linhas = Stack(3), []
    for rotulo, operacao, args in (("push(1)", pilha.push, (1,)), ("push(2)", pilha.push, (2,)),
                                   ("push(3)", pilha.push, (3,)), ("push(4)", pilha.push, (4,)),
                                   ("pop()", pilha.pop, ()), ("pop()", pilha.pop, ()), ("pop()", pilha.pop, ()),
                                   ("pop()", pilha.pop, ())):
        linhas.append([rotulo, tentar(operacao, *args), "[" + " ".join(map(str, pilha)) + "]", len(pilha),
                       sim(pilha.verificar())])
    tabela(["operação", "resultado", "pilha (fundo → topo)", "len", "invariante"], linhas, "<<<>>")
    print()
    titulo("Queue(4) com wraparound: depois da última posição, o fim volta para a posição 0 do array")
    fila, linhas = Queue(4), []
    passos = [("enqueue", v) for v in "ABCDE"] + [("dequeue", None)] * 2 + [("enqueue", v) for v in "FG"] + \
             [("dequeue", None)] * 5
    for nome, valor in passos:
        resultado = tentar(fila.enqueue, valor) if nome == "enqueue" else tentar(fila.dequeue)
        inicio, fim = fila.posicoes()
        interno = "[" + " ".join(v if v else "·" for v in fila._dados) + "]"
        linhas.append([f"{nome}({valor!r})" if valor else f"{nome}()", resultado, interno, inicio, fim, len(fila),
                       sim(fila.verificar())])
    tabela(["operação", "resultado", "array interno", "início", "fim", "len", "invariante"], linhas, "<<<>>>>")
    ok(fila.voltas >= 2 and fila.is_empty(),
       f"o início e o fim deram {fila.voltas} voltas no array; nenhuma posição se perdeu")
    print("a operação recusada levanta a exceção específica e não muda o estado (len e array iguais à linha anterior)")


def tarefa_2():
    arvore = expressao.construir(EXPRESSAO)
    titulo(f"Exercício 5 · Tarefa 2: árvore da pós-fixa {EXPRESSAO!r}, montada com a Stack")
    print(f"infixa: {expressao.infixa(arvore.raiz)} · {arvore.tamanho} nós · altura {arvore.altura}")
    for nivel, tokens in enumerate(expressao.niveis(arvore)):
        print(f"  nível {nivel}: {'  '.join(tokens)}")
    print("operando → folha empilhada · operador → desempilha a direita e a esquerda e empilha o nó que as une")
    print()
    titulo("Entradas inválidas: a montagem para no primeiro problema e diz onde ele está")
    linhas, recusadas = [], 0
    for entrada in INVALIDAS:
        try:
            expressao.construir(entrada)
            linhas.append([repr(entrada), "aceita"])
        except expressao.ExpressaoInvalida as erro:
            recusadas += 1
            linhas.append([repr(entrada), f"ExpressaoInvalida: {erro}"])
    arvore = expressao.construir("4 2 2 - /")
    try:
        expressao.avaliar_iterativo(arvore)
    except ZeroDivisionError as erro:
        linhas.append(["'4 2 2 - /'", f"monta, mas a avaliação levanta ZeroDivisionError: {erro}"])
    tabela(["entrada", "resultado"], linhas, "<<")
    ok(recusadas == len(INVALIDAS), "todas as entradas inválidas são recusadas com a causa: operador sem 2 operandos, "
                                    "sobras ao final, token desconhecido ou vazia")


def equilibrada(folhas):
    """Pós-fixa de uma soma de 'folhas' uns em árvore equilibrada: altura ⌈log₂ folhas⌉."""
    if folhas == 1:
        return "1"
    metade = folhas // 2
    return f"{equilibrada(metade)} {equilibrada(folhas - metade)} +"


def degenerada(folhas):
    """1 1 + 1 + 1 + …: cada operador pega o anterior como filho esquerdo, altura folhas − 1."""
    return "1" + " 1 +" * (folhas - 1)


def tarefa_3():
    titulo("Exercício 5 · Tarefa 3: pós-ordem recursiva × iterativa com Stack (limite de recursão: "
           f"{sys.getrecursionlimit()})")
    linhas, iguais = [], True
    for forma, gerar in (("equilibrada", equilibrada), ("degenerada", degenerada)):
        for folhas in (8, 500, 5_000, 50_000):
            arvore = expressao.construir(gerar(folhas))
            m_rec, m_it = Metricas(), Metricas()
            try:
                recursivo = expressao.avaliar_recursivo(arvore.raiz, m_rec)
                rec = [milhar(recursivo), milhar(m_rec.chamadas), milhar(m_rec.profundidade)]
            except RecursionError:
                recursivo, rec = None, [cor("1;31", "RecursionError"), "—", f"> {milhar(sys.getrecursionlimit())}"]
            iterativo = expressao.avaliar_iterativo(arvore, m_it)
            iguais = iguais and iterativo == folhas and recursivo in (None, folhas)
            linhas.append([forma, milhar(arvore.tamanho), milhar(arvore.altura), *rec, milhar(iterativo),
                           milhar(m_it.profundidade)])
    tabela(["árvore", "nós", "altura", "recursiva", "chamadas", "pilha de chamadas", "iterativa", "pico da Stack"],
           linhas, "<>>>>>>>")
    ok(iguais, "as duas avaliações dão o mesmo valor sempre que a recursiva termina; a iterativa termina em todos "
               "os casos")
    print("tempo O(n) nas duas: cada nó é visitado uma vez · memória O(altura): quadros de chamada na recursiva, "
          "itens da Stack na iterativa")
    print("a árvore degenerada tem altura n − 1: a recursiva estoura o limite do Python; a iterativa só depende da "
          "memória")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
