"""Motor de indexação e consulta (Exercício 12): as estruturas do trabalho trabalhando juntas.

- HashTableChained: índice invertido termo → SinglyLinkedList de ocorrências (doc_id, posições);
  também a memoização da distância de edição e as tabelas auxiliares da consulta.
- SinglyLinkedList com cauda: as ocorrências entram no fim em O(1) e ficam em ordem de doc_id, porque
  os documentos são indexados em ordem.
- BinarySearchTree: os termos, para listagem em ordem alfabética e busca em árvore; a Queue faz o
  percurso em largura do diagnóstico.
- Stack: conversão infixa → pós-fixa (shunting-yard) e avaliação da consulta.
- QuickSort instrumentado (mediana de três e corte para Insertion Sort, do Exercício 9): ranqueamento.
- Programação dinâmica com recursão e memo: sugestão de termo pela distância de edição.
"""
import re
import unicodedata
from math import log2

from algoritmos.dinamica import edicao_memo
from algoritmos.ordenacao import quicksort
from estruturas.arvore_busca import BinarySearchTree
from estruturas.hashtable import HashTableChained
from estruturas.lista_encadeada import SinglyLinkedList
from estruturas.metricas import Metricas
from estruturas.pilha_fila import Stack

STOPWORDS = frozenset("a o e as os de da do das dos em no na nos nas um uma uns umas por para com sem se que ao aos "
                      "ou mais muito mesmo ja sao foi ser ter tem cada como quando sobre entre".split())
PRECEDENCIA = {"OR": 1, "AND": 2, "NOT": 3}
TOKEN_DA_CONSULTA = re.compile(r"\(|\)|[^\s()]+")


class ConsultaInvalida(ValueError):
    """Consulta com parênteses desbalanceados, operador sem operando ou vazia."""


class Ocorrencia:
    __slots__ = ("doc_id", "posicoes")

    def __init__(self, doc_id, posicoes):
        self.doc_id, self.posicoes = doc_id, posicoes

    def __repr__(self):
        return f"({self.doc_id}, {self.posicoes})"


# ------------------------------------------------------------------ tokenização
def normalizar(texto):
    """Minúsculas e sem acentos: "Árvore" e "arvore" são o mesmo termo."""
    decomposto = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in decomposto if not unicodedata.combining(c))


def tokenizar(texto):
    """Termos normalizados com a posição de cada um no texto (contando as stopwords, que ficam fora do índice)."""
    palavras = re.findall(r"[a-z0-9]+", normalizar(texto))
    return [(posicao, termo) for posicao, termo in enumerate(palavras) if termo not in STOPWORDS]


# ------------------------------------------------------------------ operações em listas ordenadas
def interseccao(a, b, metricas, adaptativa=True):
    """Doc_ids presentes nas duas listas crescentes.

    Intercalação: O(|a| + |b|). Adaptativa: quando uma lista é muito menor, cada elemento dela é
    procurado na maior por busca binária a partir da última posição, O(|a| · log |b|).
    """
    if len(a) > len(b):
        a, b = b, a
    if adaptativa and a and len(a) * log2(len(b) + 1) < len(a) + len(b):
        return _interseccao_binaria(a, b, metricas)
    saida, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        metricas.comparacoes += 1
        if a[i] == b[j]:
            saida.append(a[i])
            i, j = i + 1, j + 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return saida


def _interseccao_binaria(a, b, metricas):
    saida, inicio = [], 0
    for valor in a:
        fim = len(b) - 1
        while inicio <= fim:
            meio = (inicio + fim) // 2
            metricas.comparacoes += 1
            if b[meio] < valor:
                inicio = meio + 1
            else:
                fim = meio - 1
        if inicio < len(b):
            metricas.comparacoes += 1
            if b[inicio] == valor:
                saida.append(valor)
    return saida


def uniao(a, b, metricas):
    """Intercalação sem repetir: O(|a| + |b|)."""
    saida, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        metricas.comparacoes += 1
        if a[i] == b[j]:
            saida.append(a[i])
            i, j = i + 1, j + 1
        elif a[i] < b[j]:
            saida.append(a[i])
            i += 1
        else:
            saida.append(b[j])
            j += 1
    return saida + a[i:] + b[j:]


def complemento(a, total, metricas):
    """Doc_ids de 0 a total − 1 que não estão em a: O(total)."""
    saida, i = [], 0
    for doc_id in range(total):
        if i < len(a):
            metricas.comparacoes += 1
            if a[i] == doc_id:
                i += 1
                continue
        saida.append(doc_id)
    return saida


# ------------------------------------------------------------------ consulta: parsing
def tokens_da_consulta(consulta):
    """Separa termos, operadores e parênteses. Entre dois operandos sem operador, entra um AND implícito.

    Operador só em maiúsculas (AND, OR, NOT), como nos buscadores: "and" minúsculo é termo, e o doc 11,
    que fala dos próprios operadores, continua encontrável.
    """
    tokens = []
    for token in TOKEN_DA_CONSULTA.findall(consulta):
        inicia_operando = token == "(" or token == "NOT" or token not in PRECEDENCIA and token != ")"
        if tokens and inicia_operando and (tokens[-1] == ")" or tokens[-1] not in PRECEDENCIA and tokens[-1] != "("):
            tokens.append("AND")
        tokens.append(token)
    return tokens


def termo_da_consulta(token):
    """O termo passa pela mesma normalização dos documentos: "Árvore" vira "arvore"."""
    termo = "".join(re.findall(r"[a-z0-9]+", normalizar(token)))
    if not termo:
        raise ConsultaInvalida(f"termo {token!r} sem letras nem dígitos")
    return termo


def para_posfixa(tokens):
    """Shunting-yard com a Stack: NOT > AND > OR; AND e OR associam à esquerda, NOT à direita. O(t)."""
    if not tokens:
        raise ConsultaInvalida("consulta vazia")
    pilha, saida = Stack(len(tokens)), []
    for posicao, token in enumerate(tokens, 1):
        if token == "(":
            pilha.push(token)
        elif token == ")":
            while not pilha.is_empty() and pilha.peek() != "(":
                saida.append(pilha.pop())
            if pilha.is_empty():
                raise ConsultaInvalida(f"')' na posição {posicao} sem '(' correspondente")
            pilha.pop()
        elif token in PRECEDENCIA:
            while (token != "NOT" and not pilha.is_empty() and pilha.peek() in PRECEDENCIA
                   and PRECEDENCIA[pilha.peek()] >= PRECEDENCIA[token]):
                saida.append(pilha.pop())
            pilha.push(token)
        else:
            saida.append(termo_da_consulta(token))
    while not pilha.is_empty():
        token = pilha.pop()
        if token == "(":
            raise ConsultaInvalida("'(' sem ')' correspondente")
        saida.append(token)
    return saida


# ------------------------------------------------------------------ o motor
class MotorDeBusca:
    def __init__(self, documentos, adaptativa=True):
        self.documentos = list(documentos)
        self.indice = HashTableChained()
        self.termos = BinarySearchTree()
        self.adaptativa = adaptativa
        self.tokens_indexados = 0
        for doc_id, texto in enumerate(self.documentos):
            self._indexar(doc_id, texto)

    # ---------------------------------------------------------- indexação
    def _indexar(self, doc_id, texto):
        """O(tokens do documento) operações esperadas na hash table, mais O(h) na BST por termo novo."""
        posicoes = HashTableChained()
        for posicao, termo in tokenizar(texto):
            lista = posicoes.get(termo, None)
            if lista is None:
                posicoes.put(termo, [posicao])
            else:
                lista.append(posicao)
            self.tokens_indexados += 1
        for termo, lista in posicoes.items():
            ocorrencias = self.indice.get(termo, None)
            if ocorrencias is None:
                ocorrencias = SinglyLinkedList()
                self.indice.put(termo, ocorrencias)
                self.termos.insert(termo, ocorrencias)
            ocorrencias.insert_last(Ocorrencia(doc_id, lista))

    def ocorrencias(self, termo):
        """A lista encadeada de (doc_id, posições) do termo, ou uma lista vazia."""
        return self.indice.get(normalizar(termo), None) or SinglyLinkedList()

    def doc_ids(self, termo):
        return [ocorrencia.doc_id for ocorrencia in self.ocorrencias(termo)]

    def vocabulario(self):
        """Termos em ordem alfabética: a travessia in-order da BST."""
        return [no.key for no in self.termos.in_order()]

    # ---------------------------------------------------------- consulta
    def consultar(self, consulta, metricas=None):
        """(doc_ids em ordem crescente, termos da consulta, métricas). Avalia a pós-fixa com a Stack."""
        metricas = metricas or Metricas()
        posfixa = para_posfixa(tokens_da_consulta(consulta))
        if not any(token not in PRECEDENCIA for token in posfixa):
            raise ConsultaInvalida(f"consulta {consulta!r} sem nenhum termo")
        pilha, termos = Stack(len(posfixa)), []
        for token in posfixa:
            if token == "NOT":
                if pilha.is_empty():
                    raise ConsultaInvalida("NOT sem operando")
                pilha.push(complemento(pilha.pop(), len(self.documentos), metricas))
            elif token in PRECEDENCIA:
                if len(pilha) < 2:
                    raise ConsultaInvalida(f"{token} precisa de 2 operandos, mas há {len(pilha)}")
                direita, esquerda = pilha.pop(), pilha.pop()
                if token == "AND":
                    pilha.push(interseccao(esquerda, direita, metricas, self.adaptativa))
                else:
                    pilha.push(uniao(esquerda, direita, metricas))
            else:
                termos.append(token)
                pilha.push(self.doc_ids(token))
        if len(pilha) != 1:
            raise ConsultaInvalida(f"sobram {len(pilha)} operandos sem operador")
        return pilha.pop(), termos, metricas

    # ---------------------------------------------------------- ranqueamento
    def pontuar(self, doc_ids, termos):
        """score(d) = Σ tf(t, d) · idf(t) + 1 / (1 + primeira posição de t em d), para cada termo t de d.

        Cada lista de ocorrências é percorrida uma vez e indexada por doc_id numa HashTableChained, para
        não percorrer a lista encadeada de novo a cada documento.
        """
        por_termo = []
        for termo in dict.fromkeys(termos):
            tabela = HashTableChained()
            for ocorrencia in self.ocorrencias(termo):
                tabela.put(ocorrencia.doc_id, ocorrencia)
            if len(tabela):
                por_termo.append((log2(1 + len(self.documentos) / len(tabela)), tabela))
        pontos = []
        for doc_id in doc_ids:
            score = 0.0
            for idf, tabela in por_termo:
                ocorrencia = tabela.get(doc_id, None)
                if ocorrencia:
                    score += len(ocorrencia.posicoes) * idf + 1 / (1 + ocorrencia.posicoes[0])
            pontos.append((round(score, 4), doc_id))
        return pontos

    def buscar(self, consulta):
        """Consulta completa: doc_ids, pontuação e ordenação pelo QuickSort instrumentado."""
        doc_ids, termos, m_consulta = self.consultar(consulta)
        chaves = [(-score, doc_id) for score, doc_id in self.pontuar(doc_ids, termos)]
        ordenadas, m_ordenacao = quicksort(chaves, short=8, pivo="mediana3")
        ranking = [(doc_id, -negativo) for negativo, doc_id in ordenadas]
        ausentes = [termo for termo in dict.fromkeys(termos) if termo not in self.indice and termo not in STOPWORDS]
        sugestoes = {termo: self.sugerir(termo) for termo in ausentes}
        return Resultado(consulta, ranking, sugestoes, m_consulta, m_ordenacao)

    # ---------------------------------------------------------- sugestão (programação dinâmica)
    def sugerir(self, termo, limite=2, podar=True, metricas=None):
        """Termo do vocabulário mais próximo pela distância de edição (empate: maior df, depois ordem
        alfabética), ou None se nenhum está a até limite edições.

        Poda: a distância é pelo menos a diferença de comprimento, então um termo com
        |len(a) − len(b)| maior que a melhor distância já achada (ou que o limite) nem é calculado.
        """
        metricas = metricas or Metricas()
        alvo, melhor, escolhido = normalizar(termo), limite + 1, None
        for candidato in self.vocabulario():
            diferenca = abs(len(candidato) - len(alvo))
            if podar and diferenca > min(melhor, limite):
                continue
            distancia = edicao_memo(alvo, candidato, metricas)
            df = len(self.indice.get(candidato))
            if distancia < melhor or distancia == melhor and escolhido and df > escolhido[1]:
                melhor, escolhido = distancia, (candidato, df)
        return (escolhido[0], melhor) if escolhido and melhor <= limite else None

    # ---------------------------------------------------------- diagnóstico da BST (Queue)
    def diagnostico(self):
        """Percurso em largura da BST de termos: nós por nível, ocupação e altura comparada à mínima."""
        niveis = self.termos.por_nivel()
        n = self.termos.distintas
        altura = len(niveis) - 1
        minima = max(0, (n).bit_length() - 1)
        linhas = [(nivel, len(nos), len(nos) / 2 ** nivel, [no.key for no in nos]) for nivel, nos in enumerate(niveis)]
        return Diagnostico(n, altura, minima, linhas, _fracao_equilibrada(niveis))


def _fracao_equilibrada(niveis):
    """Fração de nós com |altura(esq) − altura(dir)| ≤ 1, com as alturas calculadas do último nível para o primeiro."""
    altura, equilibrados, total = {}, 0, 0
    for nos in reversed(niveis):
        for no in nos:
            esquerda, direita = altura.get(id(no.left), -1), altura.get(id(no.right), -1)
            altura[id(no)] = 1 + max(esquerda, direita)
            equilibrados += abs(esquerda - direita) <= 1
            total += 1
    return equilibrados / total if total else 1.0


class Resultado:
    def __init__(self, consulta, ranking, sugestoes, m_consulta, m_ordenacao):
        self.consulta, self.ranking, self.sugestoes = consulta, ranking, sugestoes
        self.m_consulta, self.m_ordenacao = m_consulta, m_ordenacao


class Diagnostico:
    def __init__(self, termos, altura, minima, niveis, equilibrados):
        self.termos, self.altura, self.minima = termos, altura, minima
        self.niveis, self.equilibrados = niveis, equilibrados
