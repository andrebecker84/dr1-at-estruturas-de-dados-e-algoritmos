"""Entradas dos experimentos. A semente é fixa: toda execução gera os mesmos dados."""
import random
from enum import StrEnum

SEMENTE = 42
FRACAO_FORA_DO_LUGAR = 20                   # quase ordenado: 1 troca de vizinhos a cada 20 elementos


class Cenario(StrEnum):
    ORDENADO = "ordenado"
    REVERSO = "reverso"
    QUASE_ORDENADO = "quase ordenado"
    ALEATORIO = "aleatório"


CENARIOS_DE_BUSCA = (Cenario.ORDENADO, Cenario.REVERSO, Cenario.ALEATORIO)


def vetor(n, cenario, semente=SEMENTE):
    """n inteiros pares distintos (0, 2, ..., 2n − 2) na ordem do cenário. Um número ímpar nunca está no vetor."""
    gerador = random.Random(semente)
    valores = list(range(0, 2 * n, 2))
    if cenario is Cenario.REVERSO:
        valores.reverse()
    elif cenario is Cenario.ALEATORIO:
        gerador.shuffle(valores)
    elif cenario is Cenario.QUASE_ORDENADO:
        for _ in range(max(1, n // FRACAO_FORA_DO_LUGAR)):
            i = gerador.randrange(n - 1)
            valores[i], valores[i + 1] = valores[i + 1], valores[i]
    return valores


def com_repetidos(n, distintos, semente=SEMENTE):
    """n inteiros sorteados entre 0 e distintos − 1: a fração de repetidos cresce quando distintos diminui."""
    gerador = random.Random(semente)
    return [gerador.randrange(distintos) for _ in range(n)]


def chaves_que_colidem(n, bits=20):
    """Múltiplos de 2^bits: com o índice h mod m (m potência de 2 até 2^bits) todos caem no bucket 0."""
    return [i << bits for i in range(n)]


# ------------------------------------------------------------------ Exercício 6
EVENTOS_EXEMPLO = "aabbc.AcdB-ddddddD.BBaA*CCx#"
CAPACIDADE_EXEMPLO = 4


def eventos_aleatorios(n, chegada=0.55, snapshot=0.02, semente=SEMENTE):
    """String de n eventos: chegada com probabilidade chegada, snapshot raro e o resto saídas."""
    gerador = random.Random(semente)
    eventos = []
    for _ in range(n):
        sorteio, fila = gerador.random(), gerador.choice("abcd")
        eventos.append("." if sorteio < snapshot else fila if sorteio < snapshot + chegada else fila.upper())
    return "".join(eventos)


# ------------------------------------------------------------------ Exercício 7
ESTRUTURA_DIRETORIOS = {
    "README.md": None,
    "docs": {"relatorio.md": None, "imagens": {"grafico.png": None, "tela.png": None}},
    "src": {
        "main.py": None,
        "estruturas": {"__init__.py": None, "fila.py": None, "pilha.py": None},
        "testes": {"test_fila.py": None},
    },
    "dados": {"brutos": {"2026": {"jan.csv": None, "fev.csv": None}}, "limpos": {}},
}


def arvore_sintetica(profundidade, largura, arquivos_por_diretorio=2):
    """Estrutura com largura subdiretórios por nível e alguns arquivos em cada um, para medir em escala."""
    if profundidade == 0:
        return {f"f{i}.txt": None for i in range(arquivos_por_diretorio)}
    estrutura = {f"f{i}.txt": None for i in range(arquivos_por_diretorio)}
    for i in range(largura):
        estrutura[f"d{i}"] = arvore_sintetica(profundidade - 1, largura, arquivos_por_diretorio)
    return estrutura


# ------------------------------------------------------------------ Exercício 8
MOEDAS = (1, 3, 4)                         # o guloso erra: 6 = 4 + 1 + 1, mas o ótimo é 3 + 3
MOEDAS_REAIS = (1, 5, 10, 25, 50)          # centavos


# ------------------------------------------------------------------ Exercício 12
DOCUMENTOS = (
    "A tabela hash guarda pares chave e valor; colisões são resolvidas por encadeamento em listas.",
    "A pilha segue a ordem LIFO: o último elemento empilhado é o primeiro a sair.",
    "A fila segue a ordem FIFO e é usada para atender requisições na ordem de chegada.",
    "A árvore de busca binária mantém as chaves em ordem; a busca custa a altura da árvore.",
    "Uma árvore degenerada vira uma lista encadeada e a busca passa a ser linear.",
    "O QuickSort particiona o vetor em torno de um pivô; no pior caso a ordenação é quadrática.",
    "O QuickSelect usa a mesma partição do QuickSort para achar a mediana em tempo linear.",
    "A busca binária exige o vetor ordenado e descarta metade dos elementos a cada comparação.",
    "Memoização guarda o resultado de cada subproblema numa tabela hash e evita recálculo.",
    "A distância de edição compara duas palavras com programação dinâmica e sugere correções.",
    "O índice invertido associa cada termo à lista de documentos em que ele aparece.",
    "Logs de auditoria são indexados por termo para consultas rápidas com AND, OR e NOT.",
    "A lista duplamente encadeada permite inserir e remover nas duas pontas em tempo constante.",
    "O deque é construído sobre a lista duplamente encadeada e serve de buffer de eventos.",
)

CONSULTAS = (
    "hash",
    "busca AND binaria",
    "(pilha OR fila) AND ordem",
    "lista AND NOT duplamente",
    "arvore busca",
    "quicksort OR quickselect",
    "NOT (hash OR lista OR arvore)",
    "particao AND mediana",
)

CONSULTAS_COM_ERRO = ("tabela hahs", "arvroe AND binaria", "memoizacao OR programacao")
CONSULTAS_INVALIDAS = ("(hash AND fila", "hash AND", "OR fila", "hash)", "()")


def corpus_sintetico(documentos, palavras_por_documento=60, vocabulario=2_000, semente=SEMENTE):
    """Documentos com termos t0, t1, ... sorteados pela lei de Zipf (o termo de posição r tem peso 1/r),
    como em texto real: poucos termos muito frequentes e uma cauda longa de raros."""
    gerador = random.Random(semente)
    termos = [f"t{r}" for r in range(vocabulario)]
    pesos = [1 / (r + 1) for r in range(vocabulario)]
    return [" ".join(gerador.choices(termos, pesos, k=palavras_por_documento)) for _ in range(documentos)]
