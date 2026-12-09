"""Árvore de diretórios em memória, sem o sistema de arquivos real (Exercício 7).

Cada nó tem nome, tipo e filhos (uma lista em ordem alfabética, para a listagem sair igual em toda
execução). Caminhos são absolutos e separados por "/": "/", "/docs", "/docs/notas.md".

Política de remoção: arquivo e diretório vazio saem direto; diretório com filhos só sai com
recursivo=True, que remove a subárvore inteira e devolve quantos nós saíram (como rmdir e rm -r).
A raiz não pode ser removida.
"""
from estruturas.metricas import Metricas

ARQUIVO, DIRETORIO = "arquivo", "diretorio"


class ErroDeDiretorio(Exception):
    pass


class CaminhoInvalido(ErroDeDiretorio, ValueError):
    pass


class CaminhoInexistente(ErroDeDiretorio, LookupError):
    pass


class CaminhoJaExiste(ErroDeDiretorio):
    pass


class NaoEDiretorio(ErroDeDiretorio):
    pass


class DiretorioNaoVazio(ErroDeDiretorio):
    pass


class NoFS:
    __slots__ = ("nome", "tipo", "filhos", "pai")

    def __init__(self, nome, tipo, pai=None):
        self.nome, self.tipo, self.pai = nome, tipo, pai
        self.filhos = []

    def e_diretorio(self):
        return self.tipo == DIRETORIO


def juntar(caminho, nome):
    return caminho.rstrip("/") + "/" + nome


# ------------------------------------------------------------------ Tarefa 1: travessia recursiva
def walk(raiz, prefixo="", metricas=None, nivel=1):
    """Caminhos completos em pré-ordem: o próprio nó, depois cada filho com a sua subárvore.

    Caso base: arquivo ou diretório vazio, que devolve só o próprio caminho. O(N) chamadas; a
    composição copia cada caminho uma vez por ancestral, O(N · h) cópias no total.
    """
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    caminho = "/" if raiz.pai is None and not prefixo else juntar(prefixo, raiz.nome)
    caminhos = [caminho]
    for filho in raiz.filhos:
        subarvore = walk(filho, caminho, metricas, nivel + 1)
        caminhos.extend(subarvore)
        metricas.copias += len(subarvore)
    return caminhos


def listar(raiz, nivel=0):
    """(nível, nome, tipo) em pré-ordem, para a listagem em profundidade com recuo."""
    linhas = [(nivel, raiz.nome, raiz.tipo)]
    for filho in raiz.filhos:
        linhas.extend(listar(filho, nivel + 1))
    return linhas


# ------------------------------------------------------------------ Tarefa 2: DirectoryTree
class DirectoryTree:
    def __init__(self, metricas=None):
        self.raiz = NoFS("/", DIRETORIO)
        self._tamanho = 1
        self.metricas = metricas or Metricas()

    def __len__(self):
        return self._tamanho

    @staticmethod
    def partes(path):
        """Valida e separa o caminho. Recusa relativo, vazio, '//', '.', '..' e barra no fim."""
        if not isinstance(path, str) or not path.startswith("/"):
            raise CaminhoInvalido(f"caminho {path!r}: deve ser absoluto, começando por '/'")
        if path == "/":
            return []
        nomes = path[1:].split("/")
        if any(nome in ("", ".", "..") for nome in nomes):
            raise CaminhoInvalido(f"caminho {path!r}: componente vazio, '.' ou '..'")
        return nomes

    def _filho(self, no, nome):
        for filho in no.filhos:
            self.metricas.comparacoes += 1
            if filho.nome == nome:
                return filho
        return None

    def _descer(self, nomes):
        no = self.raiz
        for nome in nomes:
            if not no.e_diretorio():
                return None
            no = self._filho(no, nome)
            self.metricas.saltos += 1
            if no is None:
                return None
        return no

    def search(self, path):
        """O nó do caminho, ou None. O(d · b): d componentes, b filhos por diretório no caminho."""
        return self._descer(self.partes(path))

    def insert(self, path, node_type):
        """Cria o nó; o diretório pai precisa existir. Devolve o nó criado."""
        if node_type not in (ARQUIVO, DIRETORIO):
            raise ValueError(f"node_type deve ser {ARQUIVO!r} ou {DIRETORIO!r}, não {node_type!r}")
        nomes = self.partes(path)
        if not nomes:
            raise CaminhoJaExiste("a raiz '/' já existe")
        pai = self._descer(nomes[:-1])
        if pai is None:
            raise CaminhoInexistente(f"insert({path!r}): o diretório pai não existe")
        if not pai.e_diretorio():
            raise NaoEDiretorio(f"insert({path!r}): {juntar('', '/'.join(nomes[:-1]))!r} é um arquivo")
        if self._filho(pai, nomes[-1]):
            raise CaminhoJaExiste(f"insert({path!r}): o caminho já existe")
        novo = NoFS(nomes[-1], node_type, pai)
        posicao = next((i for i, filho in enumerate(pai.filhos) if filho.nome > novo.nome), len(pai.filhos))
        pai.filhos.insert(posicao, novo)
        self.metricas.ligacoes += 2         # pai → filho e filho → pai
        self._tamanho += 1
        return novo

    def delete(self, path, recursivo=False):
        """Remove o nó (ver a política no topo do módulo). Devolve quantos nós saíram."""
        nomes = self.partes(path)
        if not nomes:
            raise CaminhoInvalido("a raiz '/' não pode ser removida")
        no = self._descer(nomes)
        if no is None:
            raise CaminhoInexistente(f"delete({path!r}): o caminho não existe")
        if no.filhos and not recursivo:
            raise DiretorioNaoVazio(f"delete({path!r}): o diretório tem {len(no.filhos)} filho(s); "
                                    "use recursivo=True para remover a subárvore")
        removidos = len(walk(no, juntar("", "/".join(nomes[:-1]))))
        no.pai.filhos.remove(no)
        no.pai = None
        self.metricas.ligacoes += 2
        self._tamanho -= removidos
        return removidos

    def walk(self):
        return walk(self.raiz)

    def verificar(self):
        """Invariantes: pai e filho apontam um para o outro, nomes únicos e em ordem, arquivo sem filhos."""
        contados, pendentes = 0, [self.raiz]
        while pendentes:
            no = pendentes.pop()
            contados += 1
            nomes = [filho.nome for filho in no.filhos]
            if (not no.e_diretorio() and no.filhos) or nomes != sorted(set(nomes)):
                return False
            if any(filho.pai is not no for filho in no.filhos):
                return False
            pendentes.extend(no.filhos)
        return contados == self._tamanho and self.raiz.pai is None


def montar(estrutura, arvore=None, prefixo=""):
    """DirectoryTree a partir de um dicionário: diretório → dicionário, arquivo → None."""
    arvore = arvore or DirectoryTree()
    for nome, conteudo in estrutura.items():
        caminho = juntar(prefixo, nome)
        arvore.insert(caminho, ARQUIVO if conteudo is None else DIRETORIO)
        if conteudo is not None:
            montar(conteudo, arvore, caminho)
    return arvore


# ------------------------------------------------------------------ Tarefa 3: caminho atual numa pilha
class _NoCaminho:
    __slots__ = ("nome", "abaixo")

    def __init__(self, nome, abaixo):
        self.nome, self.abaixo = nome, abaixo


class PathStackEncadeada:
    """Pilha do caminho como lista encadeada: o topo é o diretório mais fundo. push e pop O(1)."""

    def __init__(self, metricas=None):
        self._topo = None
        self.profundidade = 0
        self.metricas = metricas or Metricas()

    def push(self, nome):
        self._topo = _NoCaminho(nome, self._topo)
        self.metricas.ligacoes += 2
        self.profundidade += 1

    def pop(self):
        if self._topo is None:
            raise IndexError("pop(): o caminho está vazio")
        nome, self._topo = self._topo.nome, self._topo.abaixo
        self.metricas.ligacoes += 1
        self.profundidade -= 1
        return nome

    def caminho(self):
        """Do topo para a base e depois invertido: d saltos e d cópias. O(d)."""
        nomes, no = [], self._topo
        while no:
            nomes.append(no.nome)
            no = no.abaixo
            self.metricas.saltos += 1
        nomes.reverse()
        self.metricas.copias += len(nomes)
        return "/" + "/".join(nomes)


class PathStackLista:
    """A mesma pilha com list do Python: append e pop no fim, O(1) amortizado."""

    def __init__(self, metricas=None):
        self._nomes = []
        self.metricas = metricas or Metricas()

    @property
    def profundidade(self):
        return len(self._nomes)

    def push(self, nome):
        self._nomes.append(nome)
        self.metricas.ligacoes += 1

    def pop(self):
        if not self._nomes:
            raise IndexError("pop(): o caminho está vazio")
        self.metricas.ligacoes += 1
        return self._nomes.pop()

    def caminho(self):
        """Já está na ordem da raiz para o topo: d cópias no join, nenhum salto. O(d)."""
        self.metricas.copias += len(self._nomes)
        return "/" + "/".join(self._nomes)


def walk_com_pilha(raiz, pilha):
    """Pré-ordem mantendo o caminho atual na pilha: push ao entrar num nó, pop ao sair."""
    caminhos = [pilha.caminho()]
    for filho in raiz.filhos:
        pilha.push(filho.nome)
        caminhos.extend(walk_com_pilha(filho, pilha))
        pilha.pop()
    return caminhos
