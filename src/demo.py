"""Menu de demonstração: escolhe um exercício, mostra o comando, roda com progresso em
braile, exibe a saída real uma seção por vez (Enter passa para a próxima) e volta ao menu.
Cada seção cabe numa tela, então não é preciso rolar o terminal.

    cd src && python3 demo.py        (no Windows: cd src; python demo.py)

Os exercícios rodam com o mesmo Python que abriu o menu.
"""
import os
import platform
import re
import subprocess
import sys
import threading
import time

from apresentacao.terminal import cor

NO_WINDOWS = os.name == "nt"
PYTHON = "python" if NO_WINDOWS else "python3"      # como o comando é digitado em cada sistema
LISTAR = "dir /b" if NO_WINDOWS else "ls"
TESTES = f"{PYTHON} -m tests"                       # resumo por classe; o unittest puro está no README


def rodar(arquivo):
    return f"{PYTHON} {arquivo}"


# (opção, título, Big O de destaque, comandos)
DEMONSTRACOES = [
    ("0", "Organização do código", "", [LISTAR, f"{LISTAR} estruturas algoritmos tests"]),
    ("1", "Busca linear e binária com pré-condição", "O(n) · O(log n)", [rodar("ex01_buscas.py")]),
    ("2", "Ordenações quadráticas e por BST", "O(n²) · O(n + I)", [rodar("ex02_ordenacoes.py")]),
    ("3", "Otimização: dedup e k menores", "O(n²) → O(n)", [rodar("ex03_otimizacao.py")]),
    ("4", "Hash table com encadeamento", "O(1 + α)", [rodar("ex04_hashtable.py")]),
    ("5", "Pilha, fila e árvore de expressão", "O(1) · O(n)", [rodar("ex05_pilha_fila_expressao.py")]),
    ("6", "Simulador de checkout", "O(1) · O(h)", [rodar("ex06_simulador.py")]),
    ("7", "Árvore de diretórios", "O(N)", [rodar("ex07_diretorios.py")]),
    ("8", "Programação dinâmica (troco)", "Θ(φⁿ) → O(n·k)", [rodar("ex08_programacao_dinamica.py")]),
    ("9", "QuickSort e QuickSelect", "O(n log n) · O(n)", [rodar("ex09_quicksort_quickselect.py")]),
    ("10", "Lista encadeada", "O(1) · O(n)", [rodar("ex10_lista_encadeada.py")]),
    ("11", "Lista dupla e Deque", "O(1)", [rodar("ex11_deque.py")]),
    ("12", "Motor de indexação e consulta", "O(T) · O(r log r)", [rodar("ex12_motor_busca.py")]),
    ("t", "Testes automatizados", "", [TESTES]),
]

SPINNER = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
LARGURA_DA_BARRA = 24
TEMPO_MINIMO = 0.8          # segundos: mesmo um exercício rápido deixa o progresso visível
AMBIENTE = {**os.environ, "FORCE_COLOR": "1", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
ANSI = re.compile(r"\033\[[0-9;]*m")


def limpar_tela():
    """Limpa a tela e também o histórico de rolagem: subir o terminal não mostra telas anteriores."""
    print("\033[H\033[2J\033[3J", end="", flush=True)


def cabecalho():
    sistema = "Windows" if NO_WINDOWS else "Linux"
    linhas = ["DR1-AT · Velocidade e Qualidade com Estruturas de Dados e Algoritmos",
              "André Luis Becker · Prof. Ian Monteiro Nunes · Infnet",
              f"Python {platform.python_version()} · {sistema}"]
    largura = max(len(linha) for linha in linhas) + 4
    print(cor("36", "╭" + "─" * largura + "╮"))
    for linha in linhas:
        print(cor("36", "│") + "  " + cor("1", linha.ljust(largura - 2)) + cor("36", "│"))
    print(cor("36", "╰" + "─" * largura + "╯"))


def mostrar_menu():
    limpar_tela()
    cabecalho()
    print()
    for opcao, titulo, big_o, _ in DEMONSTRACOES:
        print(f"  {cor('1;33', opcao.rjust(2))}  {titulo:<42} {cor('35', big_o)}")
    print(f"\n  {cor('2', 'um número e a Tarefa, como 12 4, roda só aquela parte')}")
    print(f"\n  {cor('1;33', ' s')}  Sair\n")


def barra(quadro):
    """Faixa de braile que corre da esquerda para a direita enquanto o comando executa."""
    posicao = quadro % (LARGURA_DA_BARRA + 4)
    return "".join("⣿" if posicao - 4 <= i < posicao else "⣀" for i in range(LARGURA_DA_BARRA))


def para_executar(comando):
    """O comando que roda de fato: o mesmo Python que abriu o menu e, no Linux, o ls com cores e colunas
    (com a saída capturada ele perderia as duas). O comando mostrado na tela continua o digitável."""
    if comando.startswith(PYTHON + " "):
        return f'"{sys.executable}"' + comando[len(PYTHON):]
    if comando.startswith("ls"):
        return comando.replace("ls", "ls -C --color=always", 1)
    return comando


def executar(comando):
    """Mostra o comando e roda com progresso em braile. Devolve (saída, segundos); quem imprime é o chamador."""
    print(cor("1;32", "$ ") + cor("1", comando))
    inicio = time.monotonic()
    processo = subprocess.Popen(para_executar(comando), shell=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, encoding="utf-8", env=AMBIENTE)
    lida = []                   # lida em paralelo: sem isso, uma saída longa enche o pipe e o exercício trava
    leitor = threading.Thread(target=ler, args=(processo, lida))
    leitor.start()
    quadro = 0
    while processo.poll() is None or time.monotonic() - inicio < TEMPO_MINIMO:
        decorrido = time.monotonic() - inicio
        simbolo = cor("1;36", SPINNER[quadro % len(SPINNER)])
        print(f"\r{simbolo} executando  {cor('36', barra(quadro))}  {decorrido:4.1f} s", end="", flush=True)
        quadro += 1
        time.sleep(0.08)
    leitor.join()
    print("\r\033[K", end="")
    return lida[0], time.monotonic() - inicio


def ler(processo, destino):
    destino.append(processo.stdout.read())


def secoes(saida):
    """Divide a saída nas seções que os exercícios imprimem (título sublinhado com ─). As Verificações
    ficam junto da seção anterior, que é curta o bastante; uma saída sem títulos vira uma seção só."""
    linhas = saida.rstrip("\n").split("\n")
    limpas = [ANSI.sub("", linha) for linha in linhas]
    inicios = [i for i in range(len(linhas) - 1) if re.fullmatch("─{4,}", limpas[i + 1])]
    if len(inicios) < 2:
        return ["\n".join(linhas)]
    inicios[0] = 0
    partes = []
    for inicio, fim in zip(inicios, inicios[1:] + [len(linhas)]):
        texto = "\n".join(linhas[inicio:fim]).rstrip("\n")
        if partes and limpas[inicio].startswith("Verificações"):
            partes[-1] += "\n\n" + texto
        else:
            partes.append(texto)
    return partes


def titulo_da_tela(nome, big_o, parte=None, total=None):
    contador = f"  {cor('2', f'parte {parte} de {total}')}" if total and total > 1 else ""
    print(cor("1;36", nome) + (f"  {cor('35', big_o)}" if big_o else "") + contador)
    print(cor("2", "─" * 60) + "\n")


def resumo(saidas, segundos):
    texto = ANSI.sub("", "".join(saidas))
    aprovadas, falhas = texto.count("[OK]"), texto.count("[FALHA]")
    verificacoes = f" · {aprovadas} verificação(ões) [OK]" if aprovadas else ""
    testes = re.search(r"Ran (\d+) tests? in .*\n\nOK", texto)
    verificacoes += f" · {testes.group(1)} testes passando" if testes else ""
    if falhas:
        print(cor("1;31", f"\n✖ {falhas} verificação(ões) com [FALHA]"))
    else:
        print(cor("1;32", f"\n✔ concluído em {segundos:.1f} s{verificacoes}"))


def demonstrar(opcao, titulo, big_o, comandos):
    """Roda os comandos e mostra a saída. Um exercício com várias seções é mostrado uma seção por
    tela: Enter passa para a próxima, e a tela é limpa antes, então nada precisa ser rolado."""
    nome = titulo if opcao in ("0", "t") else f"Exercício {opcao} · {titulo}"
    limpar_tela()
    titulo_da_tela(nome, big_o)
    saidas, total = [], 0.0
    for comando in comandos:
        saida, segundos = executar(comando)
        saidas.append(saida)
        total += segundos
        partes = secoes(saida)
        if len(partes) == 1:
            print(saida, end="" if saida.endswith("\n") else "\n")
            continue
        for indice, parte in enumerate(partes, 1):
            if indice > 1:
                input(cor("2", f"\n⣿ Enter: parte {indice} de {len(partes)} "))
            limpar_tela()
            titulo_da_tela(nome, big_o, indice, len(partes))
            if indice == 1:
                print(cor("1;32", "$ ") + cor("1", comando))
            print(parte)
    resumo(saidas, total)


def so_a_parte(demonstracao, parte):
    """Com a Tarefa escolhida, o comando do exercício ganha o número dela (python3 ex12_motor_busca.py 4)."""
    if not parte:
        return demonstracao
    opcao, titulo, big_o, comandos = demonstracao
    return opcao, f"{titulo} · Tarefa {parte}", big_o, [f"{comando} {parte}" for comando in comandos]


def main():
    if NO_WINDOWS:
        os.system("")       # liga as sequências de cor (ANSI) no console do Windows
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    por_opcao = {demonstracao[0]: demonstracao for demonstracao in DEMONSTRACOES}
    while True:
        mostrar_menu()
        escolha = input(cor("1", "Escolha uma opção: ")).strip().lower()
        if escolha == "s":
            break
        opcao, _, parte = escolha.partition(" ")
        parte = parte.strip()
        if opcao not in por_opcao or parte and not (opcao.isdigit() and opcao != "0" and parte.isdigit()):
            continue
        demonstrar(*so_a_parte(por_opcao[opcao], parte))
        if input(cor("2", "\n⣿ Enter para voltar ao menu · s para sair: ")).strip().lower() == "s":
            break
    limpar_tela()
    print(cor("1;36", "Obrigado!"))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
