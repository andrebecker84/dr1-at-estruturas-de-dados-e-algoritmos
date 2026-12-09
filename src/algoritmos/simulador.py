"""Simulador de checkout com quatro filas e índice dos atendidos numa BST (Exercício 6).

Cada caractere da string é um evento, e a posição dele (a partir de 1) é o timestamp lógico:
- letra minúscula a..d: chegada de um cliente na fila A..D;
- letra maiúscula A..D: saída (atendimento) do primeiro cliente da fila;
- qualquer caractere não alfabético: snapshot do estado das quatro filas;
- outra letra: erro "fila inexistente", registrado sem interromper a simulação.
Decisões: o identificador é a letra da fila e o número sequencial de quem entrou nela (B17 é o 17º
cliente aceito na fila B); uma chegada recusada por overflow não consome número. Overflow e
underflow viram registros de erro com o contexto, e a simulação segue.
"""
from dataclasses import dataclass

from estruturas.arvore_busca import BinarySearchTree
from estruturas.pilha_fila import Queue, QueueOverflowError, QueueUnderflowError

FILAS = "ABCD"
CAPACIDADE_PADRAO = 5


@dataclass
class Cliente:
    id: str
    fila: str
    chegada: int


@dataclass
class Atendimento:
    id: str
    fila: str
    ordem: int              # 1º, 2º, ... cliente atendido na simulação toda
    chegada: int
    saida: int

    @property
    def espera(self):
        return self.saida - self.chegada


@dataclass
class Registro:
    t: int
    evento: str
    tipo: str               # chegada, saida, snapshot, overflow, underflow, invalido
    fila: str               # A..D, ou "" no snapshot e no evento inválido
    texto: str

    @property
    def erro(self):
        return self.tipo in ("overflow", "underflow", "invalido")


def chave_cliente(identificador):
    """Ordem natural do identificador: "B9" < "B10", que como string viria depois."""
    return identificador[0], int(identificador[1:])


class SimuladorCheckout:
    def __init__(self, capacidade=CAPACIDADE_PADRAO):
        self.filas = {nome: Queue(capacidade) for nome in FILAS}
        self._proximo = {nome: 1 for nome in FILAS}
        self.indice = BinarySearchTree(chave=chave_cliente)
        self.log = []
        self.snapshots = []
        self.atendidos = 0

    def processar(self, eventos, inicio=1):
        for t, evento in enumerate(eventos, inicio):
            self.evento(t, evento)
        return self

    def evento(self, t, caractere):
        if not caractere.isalpha():
            return self._snapshot(t, caractere)
        nome = caractere.upper()
        if nome not in self.filas:
            return self._registrar(t, caractere, "invalido", "", f"fila {nome!r} não existe (as filas são {FILAS})")
        if caractere.islower():
            return self._chegada(t, caractere, nome)
        return self._saida(t, caractere, nome)

    def _chegada(self, t, caractere, nome):
        fila = self.filas[nome]
        cliente = Cliente(f"{nome}{self._proximo[nome]}", nome, t)
        try:
            fila.enqueue(cliente)
        except QueueOverflowError:
            ocupantes = " ".join(c.id for c in fila)
            return self._registrar(t, caractere, "overflow", nome, f"chegada em {nome} recusada: fila cheia "
                                   f"{len(fila)}/{fila.capacidade} [{ocupantes}]")
        self._proximo[nome] += 1
        self._registrar(t, caractere, "chegada", nome,
                        f"{cliente.id} entrou em {nome} ({len(fila)}/{fila.capacidade})")

    def _saida(self, t, caractere, nome):
        fila = self.filas[nome]
        try:
            cliente = fila.dequeue()
        except QueueUnderflowError:
            return self._registrar(t, caractere, "underflow", nome, f"saída de {nome} sem cliente: fila vazia")
        self.atendidos += 1
        atendimento = Atendimento(cliente.id, nome, self.atendidos, cliente.chegada, t)
        self.indice.insert(cliente.id, atendimento)
        self._registrar(t, caractere, "saida", nome,
                        f"{cliente.id} atendido em {nome}, esperou {atendimento.espera} evento(s), "
                        f"{atendimento.ordem}º atendimento")

    def _snapshot(self, t, caractere):
        estado = {nome: [c.id for c in fila] for nome, fila in self.filas.items()}
        self.snapshots.append((t, estado))
        resumo = " · ".join(f"{nome}[{' '.join(ids)}]" for nome, ids in estado.items())
        self._registrar(t, caractere, "snapshot", "", resumo)

    def _registrar(self, t, evento, tipo, fila, texto):
        self.log.append(Registro(t, evento, tipo, fila, texto))

    # ------------------------------------------------------------ consultas ao índice
    def buscar(self, identificador):
        """Metadados do atendimento, ou None. O(h) comparações na BST."""
        no = self.indice.search(identificador)
        return no.value if no else None

    def listar_atendidos(self):
        """Atendimentos em ordem de identificador (in-order). O(n)."""
        return [no.value for no in self.indice.in_order()]

    def contagem(self, fila=None):
        """Quantos registros de cada tipo, no total ou só de uma fila."""
        tipos = {}
        for registro in self.log:
            if fila is None or registro.fila == fila:
                tipos[registro.tipo] = tipos.get(registro.tipo, 0) + 1
        return tipos

    def verificar(self):
        """Consistência: entraram = atendidos + na fila, ids sequenciais por fila e índice válido."""
        na_fila = sum(len(fila) for fila in self.filas.values())
        entraram = sum(numero - 1 for numero in self._proximo.values())
        sequenciais = all([c.id for c in self.filas[nome]] == [f"{nome}{k}" for k in range(
            self._proximo[nome] - len(self.filas[nome]), self._proximo[nome])] for nome in FILAS)
        return entraram == self.atendidos + na_fila and sequenciais and self.indice.verificar()
