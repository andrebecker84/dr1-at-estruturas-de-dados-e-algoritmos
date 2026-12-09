"""Exercício 7: árvore de diretórios em memória, walk recursivo, DirectoryTree e o caminho atual numa lista
encadeada."""
import sys
import textwrap
import time

from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, sim, tabela, titulo
from dados import ESTRUTURA_DIRETORIOS, arvore_sintetica
from estruturas.arvore_diretorios import (ARQUIVO, DIRETORIO, ErroDeDiretorio, PathStackEncadeada, PathStackLista,
                                          _NoCaminho, listar, montar, walk, walk_com_pilha)
from estruturas.metricas import Metricas


def tarefa_1():
    arvore = montar(ESTRUTURA_DIRETORIOS)
    titulo("Exercício 7 · Tarefa 1: a árvore em memória (nós com nome, tipo e filhos) e walk(root) em pré-ordem")
    metricas = Metricas()
    caminhos = walk(arvore.raiz, metricas=metricas)
    for (nivel, nome, tipo), caminho in zip(listar(arvore.raiz), caminhos):
        rotulo = cor("1;34", nome + ("/" if tipo == DIRETORIO and nome != "/" else "")) if tipo == DIRETORIO else nome
        print(f"  {cor('2', '│  ' * nivel)}{rotulo:<34}{cor('2', caminho)}")
    print(f"{len(caminhos)} caminhos · {metricas.chamadas} chamadas (uma por nó) · profundidade "
          f"{metricas.profundidade} · {metricas.copias} cópias de caminho na composição")
    print("caso base: arquivo ou diretório vazio devolve só o próprio caminho · composição: o nó, depois a lista "
          "de cada filho")
    print()
    titulo("walk em escala: árvores com largura 3 e 2 arquivos por diretório")
    linhas = []
    for profundidade in (2, 4, 6, 8):
        arvore = montar(arvore_sintetica(profundidade, 3))
        metricas = Metricas()
        caminhos = walk(arvore.raiz, metricas=metricas)
        linhas.append([profundidade, milhar(len(arvore)), milhar(metricas.chamadas), metricas.profundidade,
                       milhar(metricas.copias), decimal(metricas.copias / len(arvore), 2),
                       sim(len(caminhos) == len(arvore))])
    tabela(["níveis de diretório", "nós N", "chamadas", "profundidade h", "cópias", "cópias ÷ N", "um caminho por nó"],
           linhas, ">>>>>>>")
    print("chamadas = N, O(N) · pilha de chamadas = h + 1 · cada caminho é recopiado uma vez por ancestral: "
          "O(N · h) cópias")


def tentar(operacao, *args, **kwargs):
    try:
        resultado = operacao(*args, **kwargs)
        if hasattr(resultado, "nome"):
            return f"nó {resultado.nome!r} ({resultado.tipo})"
        return "None (não existe)" if resultado is None else repr(resultado)
    except ErroDeDiretorio as erro:
        return cor("1;31", type(erro).__name__) + ": " + str(erro).split("): ", 1)[-1]


def tarefa_2():
    arvore = montar(ESTRUTURA_DIRETORIOS)
    titulo("Exercício 7 · Tarefa 2: DirectoryTree com validações (política de delete no rodapé)")
    passos = [
        ("insert('/docs/notas.md', arquivo)", arvore.insert, ("/docs/notas.md", ARQUIVO), {}),
        ("insert('/docs/notas.md', arquivo)", arvore.insert, ("/docs/notas.md", ARQUIVO), {}),
        ("insert('/README.md/x', arquivo)", arvore.insert, ("/README.md/x", ARQUIVO), {}),
        ("insert('/tmp/log.txt', arquivo)", arvore.insert, ("/tmp/log.txt", ARQUIVO), {}),
        ("insert('docs/a.md', arquivo)", arvore.insert, ("docs/a.md", ARQUIVO), {}),
        ("insert('/src/../x', diretorio)", arvore.insert, ("/src/../x", DIRETORIO), {}),
        ("search('/src/estruturas/fila.py')", arvore.search, ("/src/estruturas/fila.py",), {}),
        ("search('/src/estruturas/deque.py')", arvore.search, ("/src/estruturas/deque.py",), {}),
        ("delete('/docs/notas.md')", arvore.delete, ("/docs/notas.md",), {}),
        ("delete('/dados/limpos')", arvore.delete, ("/dados/limpos",), {}),
        ("delete('/src')", arvore.delete, ("/src",), {}),
        ("delete('/src', recursivo=True)", arvore.delete, ("/src",), {"recursivo": True}),
        ("delete('/src/main.py')", arvore.delete, ("/src/main.py",), {}),
        ("delete('/')", arvore.delete, ("/",), {}),
    ]
    linhas = []
    for rotulo, operacao, args, kwargs in passos:
        linhas.append([rotulo, tentar(operacao, *args, **kwargs), len(arvore), sim(arvore.verificar())])
    tabela(["operação", "resultado", "nós", "invariantes"], linhas, "<<>>")
    print("walk depois das operações:")
    print(textwrap.fill(" ".join(arvore.walk()), 140, initial_indent="  ", subsequent_indent="  "))
    print("política: arquivo e diretório vazio saem direto; diretório com filhos exige recursivo=True e remove a "
          "subárvore toda (como rm -r); a raiz não sai")
    ok(arvore.verificar() and arvore.search("/src") is None and len(arvore) == len(arvore.walk()),
       "depois de cada operação, pai e filho apontam um para o outro, os nomes são únicos e o tamanho bate com o walk")


def tarefa_3():
    titulo("Exercício 7 · Tarefa 3: o caminho atual numa pilha encadeada × list do Python "
           "(árvore de 6 níveis, largura 3)")
    arvore = montar(arvore_sintetica(6, 3))
    esperado, linhas = walk(arvore.raiz), []
    for nome, classe in (("lista encadeada", PathStackEncadeada), ("list do Python", PathStackLista)):
        pilha = classe()
        inicio = time.perf_counter()
        caminhos = walk_com_pilha(arvore.raiz, pilha)
        segundos = time.perf_counter() - inicio
        m = pilha.metricas
        linhas.append([nome, sim(caminhos == esperado), milhar(len(arvore) - 1), milhar(m.ligacoes), milhar(m.saltos),
                       milhar(m.copias), decimal(1000 * segundos)])
    tabela(["path stack", "mesmos caminhos do walk", "push = pop", "ponteiros/slots escritos", "saltos", "cópias",
            "ms"], linhas, "<>>>>>>")
    no = sys.getsizeof(_NoCaminho("x", None))
    print("push e pop: O(1) nas duas · montar o caminho: O(d) nas duas, mas a encadeada segue d ponteiros do topo "
          "para a base e inverte")
    print(f"memória por nível: nó encadeado {no} bytes contra 8 bytes de uma posição da list (que dobra de tamanho "
          "e às vezes copia tudo, O(1) amortizado)")
    print("a encadeada nunca realoca e permite compartilhar o prefixo entre ramos; a list tem acesso direto e gasta "
          "menos memória")
    print("para este uso (empilhar e montar o caminho), a list é suficiente")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
