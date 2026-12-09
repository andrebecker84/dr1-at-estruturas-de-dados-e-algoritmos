"""Exercício 10: SinglyLinkedList completa, operações por posição com validação e o custo de cada operação."""
import time

from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, sim, tabela, titulo
from estruturas.lista_encadeada import SinglyLinkedList
from estruturas.metricas import Metricas


def executar(lista, chamada):
    """Avalia a chamada sobre a lista e devolve o resultado como texto, ou o erro com a mensagem."""
    try:
        resultado = eval(chamada, {}, {"lista": lista})
        return "None" if resultado is None else repr(resultado)
    except (IndexError, TypeError) as erro:
        return cor("1;31", type(erro).__name__) + f": {erro}"


def demonstrar(lista, chamadas, coluna_invariantes=True):
    """Executa as chamadas em sequência, mostra cada passo e devolve se as invariantes valeram em todos."""
    linhas, sempre = [], True
    for chamada in chamadas:
        resultado = executar(lista, "lista." + chamada)
        sempre = sempre and lista.verificar()
        linhas.append([chamada, resultado, str(lista), len(lista)]
                      + ([sim(lista.verificar())] if coluna_invariantes else []))
    cabecalho = ["operação", "devolve", "lista depois", "len"] + (["invariantes"] if coluna_invariantes else [])
    tabela(cabecalho, linhas, "<<<>>")
    return sempre


def tarefa_1():
    titulo("Exercício 10 · Tarefa 1: insert_first, insert_last, search, delete, __len__ e __str__")
    lista = SinglyLinkedList()
    print(f"lista vazia: str = {lista} · len = {len(lista)} · search(1) = {lista.search(1)} · delete(1) = "
          f"{lista.delete(1)}")
    demonstrar(lista, ["insert_first(3)", "insert_first(1)", "insert_last(5)", "insert_last(7)", "insert_last(5)",
                       "search(5)", "search(4)", "delete(1)", "delete(5)", "delete(7)", "insert_last(9)", "delete(4)",
                       "delete(3)", "delete(5)", "delete(9)", "insert_last(2)"])
    print("search devolve o índice da primeira ocorrência ou -1 · delete remove só a primeira ocorrência e devolve "
          "True/False")
    print("remover a cauda (delete(7)) ou esvaziar a lista (delete(9)) atualiza o ponteiro de cauda: o insert_last "
          "seguinte continua certo")


def tarefa_2():
    titulo("Exercício 10 · Tarefa 2: insert_at(index, value) e delete_at(index) com validação")
    lista = SinglyLinkedList([10, 20, 30])
    print(f"início: {lista}")
    sempre = demonstrar(lista, ["insert_at(0, 5)", "insert_at(2, 15)", "insert_at(5, 40)", "insert_at(7, 99)",
                                "insert_at(-1, 99)", "insert_at('2', 99)", "insert_at(True, 99)", "delete_at(5)",
                                "delete_at(6)", "delete_at(0)", "delete_at(1)", "insert_last(50)", "get(3)", "get(4)"],
                        coluna_invariantes=False)
    ok(sempre, "depois de cada operação, inclusive as recusadas, os nós alcançáveis batem com len e a cauda é o "
               "último nó")
    vazia = SinglyLinkedList()
    print(f"lista vazia: delete_at(0) → {executar(vazia, 'lista.delete_at(0)')} · insert_at(0, 1) → "
          f"{executar(vazia, 'lista.insert_at(0, 1)')} → {vazia}")
    print("insert_at aceita 0..len (len = no fim) e delete_at aceita 0..len−1; negativo, não inteiro e bool são "
          "recusados antes de andar")


def lista_de(n, metricas=None):
    return SinglyLinkedList(range(n), metricas=metricas)


def tarefa_3():
    titulo("Exercício 10 · Tarefa 3: custo por operação em Big O")
    tabela(["operação", "com cauda", "sem cauda", "por quê"], [
        ["insert_first", "O(1)", "O(1)", "um nó novo vira a cabeça"],
        ["insert_last", "O(1)", "O(n)", "com cauda, liga direto no último; sem, anda da cabeça até ele"],
        ["search(value)", "O(n)", "O(n)", "só se chega a um nó seguindo next desde a cabeça"],
        ["delete(value)", "O(n)", "O(n)", "achar o nó é linear; desligá-lo é O(1) com o anterior em mãos"],
        ["insert_at / delete_at / get", "O(index)", "O(index)", "anda index − 1 nós até o anterior; no pior caso O(n)"],
        ["remover o último", "O(n)", "O(n)", "a cauda não ajuda: sem prev, é preciso achar o penúltimo (Exercício 11)"],
        ["__len__", "O(1)", "O(1)", "o tamanho é mantido a cada inserção e remoção"],
        ["__str__ / iteração", "O(n)", "O(n)", "visita todos os nós"],
    ], "<<<<")
    print()
    titulo("experimento: custo da busca linear conforme a posição do alvo (média de 20 buscas)")
    linhas = []
    for n in (1_000, 10_000, 100_000):
        metricas = Metricas()
        lista = lista_de(n, metricas)
        for rotulo, alvo in (("início", 0), ("meio", n // 2), ("fim", n - 1), ("ausente", -1)):
            metricas.zerar()
            inicio = time.perf_counter()
            for _ in range(20):
                posicao = lista.search(alvo)
            microssegundos = 1e6 * (time.perf_counter() - inicio) / 20
            comparacoes = metricas.comparacoes // 20
            linhas.append([milhar(n), rotulo, posicao, milhar(comparacoes), decimal(microssegundos),
                           decimal(1000 * microssegundos / comparacoes, 0)])
    tabela(["n", "alvo", "search devolve", "comparações", "µs por busca", "ns por comparação"], linhas, ">>>>>>")
    print("comparações = posição + 1 (ou n, se ausente): o tempo cresce 10× quando n cresce 10× e o custo por "
          "comparação fica estável: O(n)")
    print()
    titulo("decisão de projeto: ponteiro de cauda, medido em n chamadas de insert_last")
    linhas, anterior = [], None
    for n in (500, 1_000, 2_000, 4_000):
        medidas = []
        for com_cauda in (True, False):
            lista = SinglyLinkedList(com_cauda=com_cauda)
            inicio = time.perf_counter()
            for valor in range(n):
                lista.insert_last(valor)
            medidas.append((lista.metricas.saltos, 1000 * (time.perf_counter() - inicio), lista.verificar()))
        (s_com, ms_com, ok_com), (s_sem, ms_sem, ok_sem) = medidas
        crescimento = decimal(ms_sem / anterior) + "×" if anterior else "—"
        anterior = ms_sem
        linhas.append([milhar(n), s_com, decimal(ms_com, 2), milhar(s_sem), milhar(n * (n - 1) // 2 - (n - 1)),
                       decimal(ms_sem, 1), crescimento, sim(ok_com and ok_sem)])
    tabela(["n", "saltos com cauda", "ms com cauda", "saltos sem cauda", "(n−1)(n−2)/2", "ms sem cauda",
            "tempo ÷ anterior", "invariantes"], linhas, ">>>>>>>>")
    print("sem cauda, a k-ésima inserção anda k − 1 nós: construir a lista custa O(n²); dobrar n quadruplica o tempo")
    print("com cauda, cada insert_last é O(1) e a construção é O(n), ao preço de um ponteiro a mais e de mantê-lo "
          "certo em delete, delete_at e concatenar")
    print("mantive a cauda: insert_last é a operação mais usada no projeto (montar listas, fila de ocorrências do "
          "índice, partição do Exercício 9)")
    ok(all(linha[1] == 0 for linha in linhas), "com cauda, nenhum salto em nenhuma inserção no fim")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
