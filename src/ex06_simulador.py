"""Exercício 6: simulador de checkout com quatro filas, log de operações e índice dos atendidos numa BST."""
from math import log2

from algoritmos.simulador import FILAS, SimuladorCheckout
from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, tabela, titulo
from dados import CAPACIDADE_EXEMPLO, EVENTOS_EXEMPLO, eventos_aleatorios

CORES = {"chegada": "32", "saida": "36", "snapshot": "35", "overflow": "1;31", "underflow": "1;31", "invalido": "1;31"}
NOMES = {"saida": "saída", "invalido": "inválido"}


def tipo(registro):
    return cor(CORES[registro.tipo], NOMES.get(registro.tipo, registro.tipo))


def simular_exemplo():
    return SimuladorCheckout(CAPACIDADE_EXEMPLO).processar(EVENTOS_EXEMPLO)


def tarefa_1():
    titulo(f"Exercício 6 · Tarefa 1: eventos {EVENTOS_EXEMPLO!r}, quatro filas de capacidade {CAPACIDADE_EXEMPLO}")
    print("minúscula = chegada · maiúscula = saída · não alfabético = snapshot · "
          "t = posição do evento (timestamp lógico)")
    simulador = simular_exemplo()
    linhas = [[registro.t, repr(registro.evento), tipo(registro), registro.texto]
              for registro in simulador.log]
    tabela(["t", "evento", "tipo", "registro"], linhas, "><<<")


def tarefa_2():
    simulador = simular_exemplo()
    titulo("Exercício 6 · Tarefa 2: identificadores, erros registrados e consistência do estado")
    erros = [registro for registro in simulador.log if registro.erro]
    tabela(["t", "evento", "erro", "contexto registrado"],
           [[registro.t, repr(registro.evento), tipo(registro), registro.texto] for registro in erros], "><<<")
    print()
    linhas = []
    for fila in FILAS:
        contagem = simulador.contagem(fila)
        atendidos = [a for a in simulador.listar_atendidos() if a.fila == fila]
        espera = decimal(sum(a.espera for a in atendidos) / len(atendidos)) if atendidos else "—"
        linhas.append([fila, contagem.get("chegada", 0), contagem.get("overflow", 0), len(atendidos),
                       contagem.get("underflow", 0), len(simulador.filas[fila]),
                       " ".join(c.id for c in simulador.filas[fila]) or "—", espera])
    tabela(["fila", "entraram", "overflow", "atendidos", "underflow", "na fila", "quem ficou", "espera média"],
           linhas, "<>>>>><>")
    contagem = simulador.contagem()
    print("registros: " + " · ".join(f"{NOMES.get(nome, nome)} {quantidade}" for nome, quantidade in contagem.items()))
    ok(len(simulador.log) == len(EVENTOS_EXEMPLO), "um registro por evento: a simulação não parou em nenhum erro")
    ok(simulador.verificar(), "entraram = atendidos + na fila, identificadores sequenciais por fila e BST válida")


def tarefa_3():
    simulador = simular_exemplo()
    titulo("Exercício 6 · Tarefa 3: índice dos atendidos numa BST com chave = identificador ('B2' < 'B10')")
    linhas = []
    for atendimento in simulador.listar_atendidos():
        linhas.append([atendimento.id, atendimento.fila, f"{atendimento.ordem}º", atendimento.chegada,
                       atendimento.saida, atendimento.espera])
    tabela(["id (in-order)", "fila", "ordem de atendimento", "t chegada", "t saída", "espera"], linhas, "<<>>>>")
    for identificador in ("B2", "D3", "A9"):
        antes = simulador.indice.metricas.comparacoes
        achado = simulador.buscar(identificador)
        gasto = simulador.indice.metricas.comparacoes - antes
        texto = f"{achado.ordem}º atendido, saiu em t = {achado.saida}" if achado else "não atendido"
        print(f"buscar({identificador!r}) → {texto} · {gasto} comparações")
    print()
    titulo("Custo por operação em escala: 4 filas de capacidade 50, três padrões de entrada")
    linhas = []
    for nome, chegada in (("equilibrado", 0.49), ("sobrecarga", 0.75), ("ocioso", 0.30)):
        for n in (1_000, 10_000):
            simulador = SimuladorCheckout(50).processar(eventos_aleatorios(n, chegada))
            arvore, contagem = simulador.indice, simulador.contagem()
            insercao = arvore.metricas.comparacoes / max(1, simulador.atendidos)
            arvore.metricas.zerar()
            for atendimento in simulador.listar_atendidos():
                simulador.buscar(atendimento.id)
            busca = arvore.metricas.comparacoes / max(1, simulador.atendidos)
            linhas.append([nome, milhar(n), milhar(simulador.atendidos), milhar(contagem.get("overflow", 0)),
                           milhar(contagem.get("underflow", 0)), milhar(arvore.height()),
                           decimal(log2(max(2, simulador.atendidos))), decimal(insercao, 1), decimal(busca, 1)])
    tabela(["padrão", "eventos", "atendidos", "overflow", "underflow", "altura BST", "log₂ n", "comp/inserção",
            "comp/busca"], linhas, "<>>>>>>>>")
    print("chegada e saída na fila: O(1) · snapshot: O(clientes nas filas) · inserção e busca na BST: O(h) · "
          "listagem: O(n)")
    print("os ids de uma fila chegam em ordem crescente (A1, A2, ...): "
          "a BST cresce como 4 espinhas e h fica em ≈ n/4, O(n)")
    print("uma árvore balanceada (AVL) levaria h a O(log n); se a ordem não importasse, a HashTableChained daria O(1)")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
