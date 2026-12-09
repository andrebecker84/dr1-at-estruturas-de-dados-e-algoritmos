<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1E3A8A,100:2A78D6&height=170&section=header&text=Relat%C3%B3rio%20do%20DR1-AT&fontSize=42&fontColor=ffffff&fontAlignY=36&desc=Velocidade%20e%20Qualidade%20com%20Estruturas%20de%20Dados%20e%20Algoritmos&descAlignY=60&descSize=17" width="100%" />

# 📑 Estruturas de Dados e Algoritmos em Python: o Assessment

**Evidências dos 12 exercícios: o trecho principal do código, as telas do terminal, uma por Tarefa, e a análise dos números**

[![Notebook](https://img.shields.io/badge/Notebook-an%C3%A1lise%20completa-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://nbviewer.org/github/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos/blob/main/andre_becker_DR1_AT.ipynb)
[![Enunciado](https://img.shields.io/badge/Enunciado-na%20%C3%ADntegra-1E3A8A?style=flat-square)](context/enunciado-DR1-AT.md)
[![Rubrica](https://img.shields.io/badge/Rubrica-crit%C3%A9rios-1E3A8A?style=flat-square)](context/rubrica-DR1-AT.md)
[![README](https://img.shields.io/badge/README-vis%C3%A3o%20geral-52514E?style=flat-square)](../README.md)

</div>

| | |
|---|---|
| **Bloco** | Ciência da Computação · DR1-AT |
| **Disciplina** | Velocidade e Qualidade com Estruturas de Dados e Algoritmos |
| **Trimestre** | 26E4 |
| **Professor** | Ian Monteiro Nunes |
| **Aluno** | André Luis Becker |
| **Sala** | GRLENGR2C2-N2-L1 |
| **Repositório** | [andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos](https://github.com/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos) |

<!--
Base do documento de entrega em PDF. Os blocos "codigo" reproduzem trechos de src/; o que fica entre
"so-github" e as âncoras <a id> aparece só aqui, no GitHub.
A análise completa, com a teoria e os gráficos, está no notebook andre_becker_DR1_AT.ipynb.
-->

<!-- so-github -->
<a id="sumario"></a>

## 📚 Sumário

| | Seção | | Seção |
|:-:|---|:-:|---|
| | [Apresentação](#apresentacao) · [Rubrica](#rubrica) | 7 | [Árvore de diretórios](#exercicio-7) |
| 1 | [Busca linear e binária](#exercicio-1) | 8 | [Programação dinâmica](#exercicio-8) |
| 2 | [Ordenações quadráticas e BST](#exercicio-2) | 9 | [QuickSort e QuickSelect](#exercicio-9) |
| 3 | [Otimização orientada a Big O](#exercicio-3) | 10 | [Lista encadeada](#exercicio-10) |
| 4 | [Hash table com encadeamento](#exercicio-4) | 11 | [Lista dupla e Deque](#exercicio-11) |
| 5 | [Pilha, fila e expressões](#exercicio-5) | 12 | [Motor de indexação e consulta](#exercicio-12) |
| 6 | [Simulador de checkout](#exercicio-6) | | [Testes](#testes) · [Referências](#referencias) · [Vídeo](#video) |

---
<!-- /so-github -->

<a id="apresentacao"></a>

## Apresentação

Implementei os 12 exercícios em Python 3.15.2, só com a biblioteca padrão: as estruturas (lista
encadeada, lista dupla, pilha, fila circular, hash table, BST e as árvores de expressão e de
diretórios) estão em `src/estruturas/`, os algoritmos em `src/algoritmos/`, e cada exercício é um
script `src/exNN_*.py` com uma parte por Tarefa (`python3 ex04_hashtable.py 2` roda só a Tarefa 2).
Meço o custo contando passos, não tempo: comparações de chaves, cópias (uma troca vale 3), chamadas,
profundidade da pilha, saltos de ponteiro e ponteiros escritos. Cada script confere o próprio
resultado com `[OK]` ou `[FALHA]`, contra uma referência independente (`sorted`, `set`, `dict`,
`collections.deque`, força bruta). As telas são do meu terminal, o WezTerm com o Ubuntu 24.04 do WSL2
e o shell fish, capturadas direto da janela, sem edição. A Figura N.P é a Tarefa P do Exercício N.

| Ex. | Problema | Resultado principal | Big O |
|---|---|---|---|
| 1 | Busca linear e binária | 10⁶ elementos: 1.000.000 contra 40 comparações; pré-condição em 40 leituras | O(n) · O(log n) |
| 2 | Ordenações e BST | quase ordenado: insertion faz 0,2% das comparações do aleatório | O(n²) · O(n + I) |
| 3 | Dedup e k menores | 31.996.000 → 2.348 comparações; QuickSelect 7,3× mais barato que ordenar | O(n²) → O(n) |
| 4 | Hash table | 1 + α/2 comparações medidas = teoria; ataque h mod m: 2.000 chaves num bucket | O(1 + α) |
| 5 | Pilha, fila, expressão | overflow e underflow explícitos; recursiva estoura em altura 4.999, iterativa não | O(1) · O(n) |
| 6 | Simulador de checkout | 28 eventos, 5 erros registrados, nenhum interrompe; BST degrada para h ≈ n/4 | O(1) · O(h) |
| 7 | Árvore de diretórios | 1 chamada por nó; delete de diretório exige recursivo=True | O(N) |
| 8 | Troco mínimo | 2.550.408 → 86 chamadas (amount 30) com memo na HashTableChained | Θ(φⁿ) → O(n·k) |
| 9 | QuickSort e QuickSelect | mediana de 3: 2.000.998 → 22.379 comparações no ordenado | O(n log n) · O(n) |
| 10 | Lista encadeada | sem cauda, montar 4.000 nós custa 7.994.001 saltos; com cauda, 0 | O(1) · O(n) |
| 11 | Deque | 10 sequências, até 100.000 operações, idênticas ao collections.deque | O(1) |
| 12 | Motor de busca | AND adaptativo 19 a 27× mais barato; poda corta 40 a 75% da sugestão | O(T) · O(r log r) |

Os 68 testes de `src/tests/` passam (Figura 13.2). O notebook, com a teoria, os gráficos e as
justificativas de cada exercício, e o código estão no repositório:

[Repositório no GitHub: andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos](https://github.com/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos)

[Notebook no nbviewer: andre_becker_DR1_AT.ipynb](https://nbviewer.org/github/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos/blob/main/andre_becker_DR1_AT.ipynb)

[Notebook publicado como página: andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/)

<a id="rubrica"></a>

## Onde cada critério da rubrica é atendido

| Competência | Critério | Evidência |
|---|---|---|
| 1. Big O | buscas com retorno correto e não encontrado | Ex. 1 (Figuras 1.1 a 1.3), Ex. 10 (10.1) |
| 1. Big O | instrumentação de comparações e cópias | Ex. 1, 2, 3, 9 (todas as tabelas) |
| 1. Big O | melhor, médio e pior caso | Ex. 1.1, 2.2, 3.3, 9.1, 9.2 |
| 1. Big O | otimizar mantendo corretude por testes | Ex. 3 (dedup e k menores), Ex. 12 (duas otimizações), Figura 13.1 |
| 1. Big O | justificar com trade-offs e evidências | Ex. 1.2, 3.2, 10.3, 12.4 |
| 2. Hash, filas e pilhas | hash table com encadeamento e put/get/delete | Ex. 4 (Figuras 4.1 a 4.3) |
| 2. Hash, filas e pilhas | pilha e fila com invariantes, overflow e underflow | Ex. 5 (Figura 5.1) |
| 2. Hash, filas e pilhas | parsing e avaliação com entradas inválidas | Ex. 5 (5.2), Ex. 12 (12.2) |
| 2. Hash, filas e pilhas | simulador com filas, rastreável e consistente | Ex. 6 (Figuras 6.1 a 6.3) |
| 2. Hash, filas e pilhas | documentação e testes de casos de borda | docstrings de `src/estruturas/`, Figura 13.1 |
| 3. Recursão e PD | travessia recursiva com caso base e composição | Ex. 7 (7.1), Ex. 5 (5.3) |
| 3. Recursão e PD | sobreposição de subproblemas e memoização | Ex. 8 (8.1 a 8.3), Ex. 12 (12.3) |
| 3. Recursão e PD | QuickSort e QuickSelect instrumentados | Ex. 9 (9.1 e 9.2), Ex. 3 (3.2) |
| 3. Recursão e PD | Big O da recursão, profundidade e memória | Ex. 5.3, 8.1, 9.1, 9.3 |
| 3. Recursão e PD | PD num módulo aplicado com ganho medido | Ex. 12 (sugestão de termo, 12.3) |
| 4. Listas e árvores | lista encadeada com casos de borda | Ex. 10 (10.1 e 10.2) |
| 4. Listas e árvores | eficiência da lista contra array | Ex. 1 (1.3), Ex. 9 (9.3), Ex. 10 (10.3) |
| 4. Listas e árvores | lista dupla e deque O(1) | Ex. 11 (11.1 a 11.3) |
| 4. Listas e árvores | BST com inserção, busca e deleção | Ex. 2 (2.3), Ex. 6 (6.3), Ex. 12 (12.1) |
| 4. Listas e árvores | árvores e listas num sistema maior | Ex. 12 (12.1 a 12.4) |

<a id="exercicio-1"></a>

## Exercício 1: Busca linear e binária, pré-condição e lista encadeada

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-buscas-2A78D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28n%29%20%C2%B7%20O%28log%20n%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/busca.py linear_search,verificar_amostral,binary_search -->
```python
def linear_search(arr, target):
    comparacoes = 0
    for i, valor in enumerate(arr):
        comparacoes += 1
        if valor == target:
            return i, comparacoes
    return -1, comparacoes

def verificar_amostral(arr):
    posicoes, comparacoes = posicoes_da_amostra(len(arr)), 0
    pares = list(zip(posicoes, posicoes[1:])) + [(p, p + 1) for p in posicoes if p + 1 < len(arr)]
    for i, j in pares:
        comparacoes += 1
        if arr[i] > arr[j]:
            return False, comparacoes, (i, j)
    return True, comparacoes, None

def binary_search(sorted_arr, target, verificacao="amostral"):
    if verificacao:
        ordenado, _, par = VERIFICACOES[verificacao](sorted_arr)
        if not ordenado:
            i, j = par
            raise PreCondicaoViolada(f"binary_search: vetor fora de ordem (posição {i} = {sorted_arr[i]} > "
                                     f"posição {j} = {sorted_arr[j]}); ordene antes ou use linear_search")
    comparacoes, inicio, fim = 0, 0, len(sorted_arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if sorted_arr[meio] == target:
            return meio, comparacoes
        comparacoes += 1
        if sorted_arr[meio] < target:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes
```
<!-- /codigo -->

![Figura 1.1. Exercício 1, Tarefa 1: comparações das duas buscas em cinco escalas e três cenários](../evidencias/telas/01-1-buscas.png)

As duas buscas devolvem a posição e o número de comparações de chaves; alvo ausente devolve -1 (uso
números ímpares, que nunca estão no vetor). A linear não depende da ordem dos dados, só da posição do
alvo: melhor caso 1 comparação, médio ≈ n/2 (491.582 em 10⁶, com alvos espalhados pelo vetor) e pior
n. A binária conta a igualdade e o menor separados, então o pior caso é 2·⌊log₂ n⌋ + 2: 40 em 10⁶,
contra 1.000.000 da linear. Nos cenários reverso e aleatório ela recusa o vetor, que é a Tarefa 2.

![Figura 1.2. Exercício 1, Tarefa 2: custo da verificação de pré-condição e taxa de falso positivo](../evidencias/telas/01-2-buscas.png)

Ordenar para poder buscar custaria ≈ n·log₂ n (19,9 milhões de comparações em 10⁶), e conferir o
vetor inteiro custa n − 1. Minha falha rápida lê ⌈log₂ n⌉ + 1 posições espaçadas e o vizinho de cada
uma: 40 leituras em 10⁶, o mesmo custo da própria busca, O(log n). Se a amostra acha uma inversão,
levanta `PreCondicaoViolada` dizendo onde. O risco é o falso positivo: a amostra pega 100% dos
vetores aleatórios e reversos, mas só 48% dos quase ordenados e 0,5% de uma troca isolada. A tela
mostra o caso: em `[2, 4, 6, 10, 8, ...]` a troca fica fora da amostra e a busca devolve -1 para um
valor presente. Nunca há falso negativo. Por isso `verificacao="completa"` continua disponível
quando a origem dos dados não é confiável.

![Figura 1.3. Exercício 1, Tarefa 3: a mesma busca linear no array e na SinglyLinkedList](../evidencias/telas/01-3-buscas.png)

Nos mesmos dados, as comparações são idênticas: n para o alvo ausente nos dois. A diferença prática
está no acesso: o array calcula o endereço de `arr[i]`, a lista só chega ao nó i seguindo i ponteiros
(n saltos, e cada nó ocupa 48 bytes contra os 8 de uma referência no array). Para a busca linear isso
pesa só na constante: a lista levou de 0,9 a 1,7 vez o tempo do array. Para a binária é fatal: chegar aos meios custa ≈ n
saltos, e ela deixa de ser logarítmica.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-2"></a>

## Exercício 2: Ordenações quadráticas com instrumentação e BST

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-ordena%C3%A7%C3%A3o-6250D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28n%C2%B2%29%20%C2%B7%20O%28n%20%2B%20I%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/ordenacao.py bubble_sort,selection_sort,insertion_sort_trecho -->
```python
def bubble_sort(arr, metricas=None):
    metricas, lista = metricas or Metricas(), list(arr)
    limite = len(lista) - 1
    while limite > 0:
        ultima_troca = 0
        for i in range(limite):
            metricas.comparacoes += 1
            if lista[i] > lista[i + 1]:
                trocar(lista, i, i + 1, metricas)
                ultima_troca = i
        limite = ultima_troca               # depois da última troca, tudo já está no lugar
    return lista, metricas

def selection_sort(arr, metricas=None):
    metricas, lista = metricas or Metricas(), list(arr)
    for inicio in range(len(lista) - 1):
        menor = inicio
        for i in range(inicio + 1, len(lista)):
            metricas.comparacoes += 1
            if lista[i] < lista[menor]:
                menor = i
        trocar(lista, inicio, menor, metricas)
    return lista, metricas

def insertion_sort_trecho(lista, inicio, fim, metricas):
    for i in range(inicio + 1, fim + 1):
        temp = lista[i]
        metricas.copias += 1
        j = i - 1
        while j >= inicio:
            metricas.comparacoes += 1
            if lista[j] <= temp:
                break
            lista[j + 1] = lista[j]
            metricas.copias += 1
            j -= 1
        lista[j + 1] = temp
        metricas.copias += 1
```
<!-- /codigo -->

![Figura 2.1. Exercício 2, Tarefa 1: as três ordenações num exemplo e o pior caso conferido com as fórmulas](../evidencias/telas/02-1-ordenacoes.png)

Uma troca vale 3 cópias (temp, a, b). No Insertion Sort a passada copia o elemento para `temp`,
desloca os maiores uma casa cada (1 cópia por casa) e grava `temp`. As contagens do vetor reverso
batem exatamente com as fórmulas: n(n − 1)/2 comparações nas três, e cópias 3·n(n − 1)/2 (bubble),
3·⌊n/2⌋ (selection) e n(n − 1)/2 + 2(n − 1) (insertion).

![Figura 2.2. Exercício 2, Tarefa 2: quatro padrões, quatro tamanhos e quem ganha com o quase ordenado](../evidencias/telas/02-2-ordenacoes.png)

O experimento usa semente 42 e 4 padrões × 4 tamanhos, e as 48 saídas conferem com a entrada. O
Selection compara sempre n(n − 1)/2, qualquer que seja a entrada. No quase ordenado (n = 2.000), o
Insertion faz 2.089 comparações, 0,2% das 1.028.183 do aleatório, porque o custo dele é n − 1 mais o
número de inversões: **O(n + I)**. O Bubble com parada antecipada também cai, mas depende de onde está
a desordem: com o menor elemento no fim ele precisa de uma passada por casa e volta a 1.999.000
comparações, enquanto o Insertion faz 3.997. Por isso o Insertion é quem mais se beneficia. Dobrar n
multiplica o custo do aleatório por 4: quadrático.

<!-- codigo: estruturas/arvore_busca.py BinarySearchTree.insert,BinarySearchTree.delete -->
```python
def insert(self, key, value=None):
    self._total += 1
    if self.root is None:
        self.root = NoArvore(key, value)
        self._nos += 1
        return self.root
    no = self.root
    while True:
        lado = self._comparar(key, no.key)
        if lado == 0:
            no.count += 1
            if value is not None:
                no.value = value
            return no
        filho = no.left if lado < 0 else no.right
        if filho is None:
            novo = NoArvore(key, value)
            if lado < 0:
                no.left = novo
            else:
                no.right = novo
            self.metricas.ligacoes += 1
            self._nos += 1
            return novo
        no = filho

def delete(self, key):
    pai, no = None, self.root
    while no:
        lado = self._comparar(key, no.key)
        if lado == 0:
            break
        pai, no = no, (no.left if lado < 0 else no.right)
    if no is None:
        return False
    self._total -= 1
    if no.count > 1:
        no.count -= 1
        return True
    if no.left and no.right:
        pai_sucessor, sucessor = no, no.right
        while sucessor.left:
            pai_sucessor, sucessor = sucessor, sucessor.left
        no.key, no.value, no.count = sucessor.key, sucessor.value, sucessor.count
        pai, no = pai_sucessor, sucessor
    filho = no.left or no.right
    if pai is None:
        self.root = filho
    elif pai.left is no:
        pai.left = filho
    else:
        pai.right = filho
    self.metricas.ligacoes += 1
    self._nos -= 1
    return True
```
<!-- /codigo -->

![Figura 2.3. Exercício 2, Tarefa 3: inserção, busca e deleção na BST, e a ordenação por BST contra o Insertion Sort](../evidencias/telas/02-3-ordenacoes.png)

A BST guarda repetidas num contador do nó, e a deleção trata os três casos: folha sai, com um filho
o filho sobe, com dois filhos o nó recebe o sucessor (o menor da subárvore direita). A invariante
(esquerda < nó < direita, mais as contagens) é conferida depois de cada passo. Para ordenar, insiro
tudo e faço o in-order com a Stack: a saída confere com a entrada ordenada nos 8 casos. O custo é
Σ profundidades: no aleatório 24.179 comparações para n = 2.000 (≈ 1,1·n·log₂ n, altura 23), contra
1.028.183 do Insertion. Nos padrões já ordenados a BST degenera numa lista (altura n − 1) e faz
n(n − 1)/2 comparações, enquanto o Insertion é linear. Em Big O: BST O(n log n) médio e O(n²) no
pior; Insertion O(n + I).

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-3"></a>

## Exercício 3: Otimização orientada a Big O

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-otimiza%C3%A7%C3%A3o-EB6834?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28n%C2%B2%29%20%E2%86%92%20O%28n%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/selecao.py deduplicate_slow,deduplicate_fast,k_smallest,k_smallest_select,k_smallest_bst -->
```python
def deduplicate_slow(arr):
    unicos, comparacoes = [], 0
    for valor in arr:
        repetido = False
        for aceito in unicos:
            comparacoes += 1
            if aceito == valor:
                repetido = True
                break
        if not repetido:
            unicos.append(valor)
    return unicos, comparacoes

def deduplicate_fast(arr):
    vistos, unicos = HashTableChained(), []
    for valor in arr:
        if vistos.put(valor, True):         # True só na primeira vez que a chave aparece
            unicos.append(valor)
    return unicos, vistos.metricas.comparacoes

def k_smallest(arr, k, versao="B"):
    if versao not in ("A", "B"):
        raise ValueError(f'versao deve ser "A" ou "B", não {versao!r}')
    return k_smallest_sort(arr, k) if versao == "A" else k_smallest_select(arr, k)

def k_smallest_select(arr, k):
    _exigir_k(arr, k)
    metricas = Metricas()
    if k == 0:
        return [], metricas
    lista = list(arr)
    selecionar_no_lugar(lista, k - 1, metricas)
    return lista[:k], metricas

def k_smallest_bst(root, k, metricas=None):
    metricas = metricas or Metricas()
    if k <= 0 or root is None:
        return [], metricas
    saida, pilha, no = [], [], root
    while (no or pilha) and len(saida) < k:
        while no:
            pilha.append(no)
            no = no.left
            metricas.saltos += 1
        no = pilha.pop()
        saida.extend([no.key] * min(no.count, k - len(saida)))
        no = no.right
        metricas.saltos += 1
    return saida, metricas
```
<!-- /codigo -->

![Figura 3.1. Exercício 3, Tarefa 1: deduplicação ingênua e com hash table, preservando a ordem](../evidencias/telas/03-1-otimizacao.png)

A versão lenta compara cada valor com todos os já aceitos: até n(n − 1)/2, 31.996.000 comparações
para 8.000 valores distintos. A rápida guarda os vistos na minha `HashTableChained` e só compara com
as chaves do mesmo bucket: 2.348 comparações, menos de 1 por valor, porque o fator de carga fica
abaixo de 0,75. As duas preservam o primeiro aparecimento e devolvem a mesma lista que
`dict.fromkeys` nos 8 casos (e nos 400 casos aleatórios dos testes). O tempo acompanha: de 1.065 ms
para 14 ms.

![Figura 3.2. Exercício 3, Tarefa 2: os k menores ordenando tudo (A) ou com QuickSelect (B)](../evidencias/telas/03-2-otimizacao.png)

A versão A ordena com o meu QuickSort e corta os k primeiros: O(n log n) qualquer que seja k. A B roda
o QuickSelect no índice k − 1, que deixa os k menores nas primeiras posições sem ordenar o resto:
O(n) médio. Em 100.000 elementos, A faz 2.089.841 comparações e B de 285.577 a 394.504, de 5,3 a 7,3
vezes menos, entre 1,4 e 4 comparações por elemento. O trade-off é que B devolve os k fora de ordem;
se a ordem fosse necessária, ordenar só os k custaria mais O(k log k).

![Figura 3.3. Exercício 3, Tarefa 3: k_smallest_bst em árvores aleatória, crescente e decrescente](../evidencias/telas/03-3-otimizacao.png)

`k_smallest_bst` faz um in-order interrompido: desce pela esquerda até o menor e para no k-ésimo,
visitando O(h + k) nós. Na árvore aleatória (h = 23) são 29 nós para k = 10. Na crescente a raiz já é
o menor, mas construir a árvore custou n(n − 1)/2. Na decrescente a árvore é uma lista pela esquerda:
qualquer k custa 2.000 nós só para chegar ao menor, O(n).

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-4"></a>

## Exercício 4: Hash table com colisões e encadeamento por lista

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-hash%20table-1BAF7A?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%281%20%2B%20%CE%B1%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: estruturas/hashtable.py hash_chave,HashTableChained.indice,HashTableChained.put,HashTableChained.delete,HashTableChained._rehash -->
```python
def hash_chave(chave):
    if isinstance(chave, bool):
        return int(chave)
    if isinstance(chave, int):
        return chave & MASCARA_64
    if isinstance(chave, str):
        h = 14695981039346656037
        for byte in chave.encode("utf-8"):
            h = ((h ^ byte) * 1099511628211) & MASCARA_64
        return h
    if isinstance(chave, tuple):
        h = 3141592653589793
        for item in chave:
            h = ((h * 1000003) ^ hash_chave(item)) & MASCARA_64
        return h
    raise TypeError(f"chave sem hash definido: {type(chave).__name__}")

def indice(self, key):
    h = hash_chave(key)
    if self.espalhamento == "modulo":
        return h % self.capacidade
    return ((h * FIBONACCI) & MASCARA_64) >> (64 - self._bits)

def put(self, key, value):
    i, _, par = self._procurar(key)
    if par:
        par.value = value
        return False
    self._buckets[i] = _Par(key, value, self._buckets[i])
    self.metricas.ligacoes += 2
    self._tamanho += 1
    if self.fator_de_carga > self.carga_maxima:
        self._rehash(self.capacidade * 2)
    return True

def delete(self, key):
    i, anterior, par = self._procurar(key)
    if par is None:
        raise KeyError(key)
    if anterior is None:
        self._buckets[i] = par.next
    else:
        anterior.next = par.next
    self.metricas.ligacoes += 1
    self._tamanho -= 1
    return par.value

def _rehash(self, nova_capacidade):
    antigos = self._buckets
    self._bits = (nova_capacidade - 1).bit_length()
    self._buckets = [None] * (1 << self._bits)
    for par in antigos:
        while par:
            seguinte = par.next
            i = self.indice(par.key)
            par.next = self._buckets[i]
            self._buckets[i] = par
            self.pares_movidos += 1
            par = seguinte
    self.rehashes += 1
```
<!-- /codigo -->

![Figura 4.1. Exercício 4, Tarefa 1: os buckets e as operações put, get, delete e len](../evidencias/telas/04-1-hashtable.png)

Cada bucket é uma lista encadeada de pares. O `put` procura a chave antes de inserir: se ela existe,
atualiza o valor sem duplicar (`put('kiwi', 20)` devolve False e `len` continua 6). `get` e `delete`
de chave ausente levantam `KeyError`, como o `dict`, para que uma ausência nunca seja confundida com
um valor guardado; `get` aceita um padrão. O hash é determinístico (FNV-1a para strings), porque o
`hash()` do Python muda a cada execução e as contagens deixariam de ser reproduzíveis.

![Figura 4.2. Exercício 4, Tarefa 2: rehash ao passar do limiar de carga 0,75](../evidencias/telas/04-2-hashtable.png)

Passou de α = 0,75, a capacidade dobra e cada par é religado no bucket novo. Depois de cada um dos 9
rehashes, todas as chaves já inseridas continuam acessíveis com o valor certo. Mover 3.075 pares em
3.000 inserções dá 1,02 por inserção: dobrar a capacidade deixa o rehash O(1) amortizado.

![Figura 4.3. Exercício 4, Tarefa 3: comparações por busca conforme a carga, e um cenário adversarial](../evidencias/telas/04-3-hashtable.png)

Com 25.000 chaves e cinco limiares, as comparações medidas batem com a teoria do encadeamento: 1 + α/2
para a chave presente e α para a ausente (1,38 medido contra 1,38 da fórmula em α = 0,76). O custo
depende de α, não de n: com o limiar fixo, a busca é **O(1 + α)**. No cenário adversarial, 2.000
chaves múltiplas de 2²⁰ têm os 20 bits baixos iguais: com `h mod m` todas caem no bucket 0, a
inserção custa 1.999.000 comparações e a busca vira linear, O(n), e o rehash não resolve. O hashing de
Fibonacci (multiplicar por ⌊2⁶⁴/φ⌋ e usar os bits altos) espalha as mesmas chaves: maior bucket 2.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-5"></a>

## Exercício 5: Pilha, fila e árvore de expressão

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-pilha%20e%20fila-1BAF7A?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%281%29%20%C2%B7%20O%28n%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: estruturas/pilha_fila.py Stack.push,Stack.pop,Queue.enqueue,Queue.dequeue,Queue.verificar -->
```python
def push(self, valor):
    if self.is_full():
        raise StackOverflowError(f"push({valor!r}): pilha cheia ({self.capacidade}/{self.capacidade})")
    self._topo += 1
    self._dados[self._topo] = valor
    self.maior_ocupacao = max(self.maior_ocupacao, self._topo + 1)

def pop(self):
    if self.is_empty():
        raise StackUnderflowError("pop(): pilha vazia")
    valor = self._dados[self._topo]
    self._dados[self._topo] = None
    self._topo -= 1
    return valor

def enqueue(self, valor):
    if self.is_full():
        raise QueueOverflowError(f"enqueue({valor!r}): fila cheia ({self.capacidade}/{self.capacidade})")
    fim = self._fim
    self._dados[fim] = valor
    if fim == self.capacidade - 1 and self.capacidade > 1:
        self.voltas += 1
    self._tamanho += 1

def dequeue(self):
    if self.is_empty():
        raise QueueUnderflowError("dequeue(): fila vazia")
    valor = self._dados[self._inicio]
    self._dados[self._inicio] = None
    self._inicio = (self._inicio + 1) % self.capacidade
    if self._inicio == 0 and self.capacidade > 1:
        self.voltas += 1
    self._tamanho -= 1
    return valor

def verificar(self):
    ocupadas = {(self._inicio + k) % self.capacidade for k in range(self._tamanho)}
    livres_vazias = all(self._dados[i] is None for i in range(self.capacidade) if i not in ocupadas)
    return 0 <= self._tamanho <= self.capacidade and 0 <= self._inicio < self.capacidade and livres_vazias
```
<!-- /codigo -->

![Figura 5.1. Exercício 5, Tarefa 1: Stack(3) e Queue(4) com overflow, underflow e wraparound](../evidencias/telas/05-1-pilha-fila-expressao.png)

As duas têm capacidade fixa sobre um array. Invariantes: na pilha, `-1 ≤ topo < capacidade` e as
posições acima do topo vazias; na fila, `0 ≤ tamanho ≤ capacidade`, `fim = (início + tamanho) mod
capacidade` e as posições livres vazias. Overflow e underflow levantam exceções específicas
(`StackOverflowError`, `QueueUnderflowError`...) e a operação recusada não muda o estado. A fila é
circular: o fim volta à posição 0 depois da última, e início e fim deram 2 voltas no array sem perder
posição. Todas as operações são O(1).

<!-- codigo: estruturas/arvore_expressao.py construir,avaliar_recursivo,avaliar_iterativo -->
```python
def construir(posfixa):
    tokens = posfixa.split()
    if not tokens:
        raise ExpressaoInvalida("expressão vazia")
    pilha = Stack(len(tokens))
    alturas = Stack(len(tokens))
    for posicao, token in enumerate(tokens, 1):
        if token in OPERADORES:
            if len(pilha) < 2:
                raise ExpressaoInvalida(f"operador {token!r} na posição {posicao} precisa de 2 operandos, "
                                        f"mas a pilha tem {len(pilha)}")
            direita, esquerda = pilha.pop(), pilha.pop()
            pilha.push(NoExpressao(token, esquerda, direita))
            alturas.push(max(alturas.pop(), alturas.pop()) + 1)
        else:
            pilha.push(NoExpressao(_numero(token, posicao)))
            alturas.push(0)
    if len(pilha) != 1:
        sobras = " ".join(_infixa_curta(no) for no in pilha)
        raise ExpressaoInvalida(f"sobram {len(pilha)} subárvores sem operador que as una: {sobras}")
    return ArvoreExpressao(pilha.pop(), len(tokens), alturas.pop())

def avaliar_recursivo(no, metricas=None, nivel=1):
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if not no.is_operador():                # caso base: folha
        return no.token
    esquerda = avaliar_recursivo(no.left, metricas, nivel + 1)
    direita = avaliar_recursivo(no.right, metricas, nivel + 1)
    return _aplicar(no.token, esquerda, direita)

def avaliar_iterativo(arvore, metricas=None):
    metricas = metricas or Metricas()
    pendentes, valores = Stack(2 * arvore.tamanho), Stack(arvore.tamanho)
    pendentes.push((arvore.raiz, False))
    while not pendentes.is_empty():
        no, filhos_prontos = pendentes.pop()
        metricas.saltos += 1
        if not no.is_operador():
            valores.push(no.token)
        elif filhos_prontos:
            direita, esquerda = valores.pop(), valores.pop()
            valores.push(_aplicar(no.token, esquerda, direita))
        else:
            pendentes.push((no, True))
            pendentes.push((no.right, False))
            pendentes.push((no.left, False))
    metricas.profundidade = pendentes.maior_ocupacao
    return valores.pop()
```
<!-- /codigo -->

![Figura 5.2. Exercício 5, Tarefa 2: a árvore de '3 4 + 2 * 7 /' e as entradas inválidas](../evidencias/telas/05-2-pilha-fila-expressao.png)

A montagem empilha cada operando como folha e, a cada operador, desempilha a direita e a esquerda e
empilha o nó que as une: O(n). A entrada inválida para no primeiro problema e diz onde ele está:
operador sem dois operandos (com a posição), subárvores que sobram no fim, token desconhecido ou
expressão vazia. A divisão por zero é detectada na avaliação, com os operandos na mensagem.

![Figura 5.3. Exercício 5, Tarefa 3: avaliação recursiva contra iterativa, em árvores equilibradas e degeneradas](../evidencias/telas/05-3-pilha-fila-expressao.png)

As duas fazem pós-ordem em O(n) tempo. A memória é O(altura): quadros de chamada na recursiva, itens
na Stack na iterativa. Na árvore degenerada (altura n − 1) a recursiva estoura o limite de 1.000
quadros do Python em altura 4.999 e 49.999, enquanto a iterativa termina com o mesmo valor, porque só
depende da memória disponível.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-6"></a>

## Exercício 6: Simulador de checkout com filas, log e BST

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-simula%C3%A7%C3%A3o-1BAF7A?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%281%29%20%C2%B7%20O%28h%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/simulador.py SimuladorCheckout.evento,SimuladorCheckout._chegada,SimuladorCheckout._saida -->
```python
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
    self._registrar(t, caractere, "chegada", nome, f"{cliente.id} entrou em {nome} ({len(fila)}/{fila.capacidade})")

def _saida(self, t, caractere, nome):
    fila = self.filas[nome]
    try:
        cliente = fila.dequeue()
    except QueueUnderflowError:
        return self._registrar(t, caractere, "underflow", nome, f"saída de {nome} sem cliente: fila vazia")
    self.atendidos += 1
    atendimento = Atendimento(cliente.id, nome, self.atendidos, cliente.chegada, t)
    self.indice.insert(cliente.id, atendimento)
    self._registrar(t, caractere, "saida", nome, f"{cliente.id} atendido em {nome}, esperou {atendimento.espera} "
                    f"evento(s), {atendimento.ordem}º atendimento")
```
<!-- /codigo -->

![Figura 6.1. Exercício 6, Tarefa 1: o log completo dos 28 eventos, com timestamp lógico](../evidencias/telas/06-1-simulador.png)

Quatro filas `Queue(4)`. Minúscula é chegada, maiúscula é saída e um caractere não alfabético é um
snapshot. O timestamp é a posição do evento na string. Cada cliente recebe um identificador
sequencial por fila (A1, A2...) só quando entra: uma chegada recusada não consome identificador, e
assim os ids de uma fila nunca têm buraco.

![Figura 6.2. Exercício 6, Tarefa 2: os erros registrados e a consistência por fila](../evidencias/telas/06-2-simulador.png)

Overflow, underflow e fila inexistente viram registros de erro com contexto (a fila cheia mostra quem
está nela) e a simulação continua: são 28 registros para 28 eventos. A conferência final vale por
fila: entraram = atendidos + na fila, os ids na fila são sequenciais e a BST é válida.

![Figura 6.3. Exercício 6, Tarefa 3: os atendidos indexados numa BST, buscas e custo em escala](../evidencias/telas/06-3-simulador.png)

A BST usa como chave o identificador em ordem natural, `("B", 2) < ("B", 10)` (como texto, "B10"
viria antes de "B2"). O in-order lista os atendidos em ordem e a busca devolve os metadados em O(h).
Em escala aparece um gargalo real: os ids de uma fila chegam crescentes, a árvore cresce como 4
espinhas e h ≈ n/4 (1.235 para 4.718 atendidos), então inserir e buscar ficam O(n). Chegada e saída
continuam O(1). A correção seria uma árvore balanceada (AVL, O(log n)) ou, se a ordem não importasse,
a hash table, O(1).

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-7"></a>

## Exercício 7: Árvore de diretórios em memória

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-recurs%C3%A3o-2A78D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28N%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: estruturas/arvore_diretorios.py walk,DirectoryTree.insert,DirectoryTree.delete -->
```python
def walk(raiz, prefixo="", metricas=None, nivel=1):
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    caminho = "/" if raiz.pai is None and not prefixo else juntar(prefixo, raiz.nome)
    caminhos = [caminho]
    for filho in raiz.filhos:
        subarvore = walk(filho, caminho, metricas, nivel + 1)
        caminhos.extend(subarvore)
        metricas.copias += len(subarvore)
    return caminhos

def insert(self, path, node_type):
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
```
<!-- /codigo -->

![Figura 7.1. Exercício 7, Tarefa 1: a árvore em memória, o walk em pré-ordem e o custo em escala](../evidencias/telas/07-1-diretorios.png)

Cada nó tem nome, tipo e, se for diretório, os filhos ordenados por nome. O `walk(root)` é recursivo:
o caso base é o arquivo ou o diretório vazio, que devolve só o próprio caminho; a composição devolve o
caminho do nó seguido das listas de cada filho. São 21 chamadas para 21 nós, uma por nó: **O(N)**
chamadas, com pilha de altura h + 1. As cópias crescem como O(N · h), porque cada caminho é recopiado
uma vez por ancestral na composição das listas (8,17 por nó com 8 níveis).

![Figura 7.2. Exercício 7, Tarefa 2: insert, search e delete com validação de caminho](../evidencias/telas/07-2-diretorios.png)

O caminho precisa ser absoluto e sem componentes vazios, `.` ou `..`. O insert recusa caminho
existente, pai inexistente e pai que é arquivo, cada um com uma exceção própria. Política de delete:
arquivo e diretório vazio saem direto; diretório com filhos exige `recursivo=True` e remove a
subárvore inteira, como `rm -r` (8 nós em `/src`); a raiz não pode ser removida. Depois de cada
operação, pai e filho apontam um para o outro, os nomes são únicos e o tamanho bate com o walk.

<!-- codigo: estruturas/arvore_diretorios.py PathStackEncadeada,walk_com_pilha -->
```python
class PathStackEncadeada:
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
        nomes, no = [], self._topo
        while no:
            nomes.append(no.nome)
            no = no.abaixo
            self.metricas.saltos += 1
        nomes.reverse()
        self.metricas.copias += len(nomes)
        return "/" + "/".join(nomes)

def walk_com_pilha(raiz, pilha):
    caminhos = [pilha.caminho()]
    for filho in raiz.filhos:
        pilha.push(filho.nome)
        caminhos.extend(walk_com_pilha(filho, pilha))
        pilha.pop()
    return caminhos
```
<!-- /codigo -->

![Figura 7.3. Exercício 7, Tarefa 3: o caminho atual numa pilha encadeada contra a list do Python](../evidencias/telas/07-3-diretorios.png)

As duas pilhas produzem os mesmos caminhos do walk. Push e pop são O(1) nas duas; montar o caminho
atual é O(d) nas duas, mas a encadeada segue d ponteiros do topo para a base e inverte (20.231
saltos), enquanto a list lê as posições direto. Cada nível custa 48 bytes no nó encadeado contra 8
na list, que às vezes realoca tudo (O(1) amortizado). A encadeada nunca realoca e permitiria
compartilhar o prefixo entre ramos; para empilhar e montar caminhos, a list basta.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-8"></a>

## Exercício 8: Programação dinâmica com memo na hash table e árvore de subproblemas

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-programa%C3%A7%C3%A3o%20din%C3%A2mica-EB6834?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-%CE%98%28%CF%86%E2%81%BF%29%20%E2%86%92%20O%28n%C2%B7k%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/dinamica.py min_coins,min_coins_memo -->
```python
def min_coins(amount, coins, metricas=None, ao_visitar=None, nivel=1):
    if nivel == 1:
        _exigir_moedas(amount, coins)
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if ao_visitar:
        ao_visitar(amount)
    if amount == 0:                         # caso base: nada a pagar
        return 0
    melhor = INFINITO
    for moeda in coins:
        if moeda <= amount:
            melhor = min(melhor, 1 + min_coins(amount - moeda, coins, metricas, ao_visitar, nivel + 1))
    return melhor

def min_coins_memo(amount, coins, metricas=None, memo=None, nivel=1):
    if nivel == 1:
        _exigir_moedas(amount, coins)
    metricas = metricas or Metricas()
    memo = memo if memo is not None else HashTableChained()
    metricas.entrar(nivel)
    if amount == 0:
        return 0
    guardado = memo.get(amount, None)
    if guardado is not None:
        return guardado
    melhor = INFINITO
    for moeda in coins:
        if moeda <= amount:
            melhor = min(melhor, 1 + min_coins_memo(amount - moeda, coins, metricas, memo, nivel + 1))
    memo.put(amount, melhor)
    return melhor
```
<!-- /codigo -->

![Figura 8.1. Exercício 8, Tarefa 1: min_coins por recursão pura, chamadas e subproblemas distintos](../evidencias/telas/08-1-programacao-dinamica.png)

`min_coins(v) = 1 + min(min_coins(v − c))` para cada moeda c ≤ v, com caso base `min_coins(0) = 0`.
Com as moedas (1, 3, 4) a recursão pura faz 2.550.408 chamadas para amount = 30, mas só existem 31
subproblemas distintos: cada um é resolvido 82.271 vezes em média. As chamadas seguem C(v) = 1 + C(v
− 1) + C(v − 3) + C(v − 4), cuja equação característica x⁴ = x³ + x + 1 tem raiz φ ≈ 1,618:
**Θ(φⁿ)**. A profundidade é amount + 1. O guloso não serve: erra em 6 com (1, 3, 4) e em 30 com (1,
15, 25), e a PD confere com a força bruta em todos os casos.

![Figura 8.2. Exercício 8, Tarefa 2: memoização na HashTableChained e a chave do memo](../evidencias/telas/08-2-programacao-dinamica.png)

Com o memo, cada valor de 0 a amount é resolvido uma vez e abre até |coins| ramos: chamadas ≤ 1 +
amount · |coins|. Em amount = 30 são 86 chamadas contra 2.550.408; em 800, 2.396. A complexidade cai
de exponencial para **O(amount · |coins|)** em tempo e O(amount) em memória. A chave mínima suficiente
é o valor que falta, porque as moedas não mudam dentro de uma execução. A tela mostra o limite dessa
escolha: reaproveitar a tabela de outras moedas devolve 1 para min_coins(10, (1, 3, 4)), quando o
certo é 3. Por isso cada execução usa um memo novo; entre execuções, a chave teria de ser
(amount, coins).

<!-- codigo: algoritmos/dinamica.py arvore_de_subproblemas,buscar_estado -->
```python
def arvore_de_subproblemas(amount, coins, memoizar=True):
    _exigir_moedas(amount, coins)
    memo = HashTableChained()

    def resolver(valor):
        if memoizar and valor in memo:
            no = NoEstado(valor, memo=True)
            no.resultado = memo.get(valor)
            return no
        no = NoEstado(valor)
        melhor = 0 if valor == 0 else INFINITO
        for moeda in coins:
            if moeda <= valor:
                filho = resolver(valor - moeda)
                no.filhos.append(filho)
                melhor = min(melhor, 1 + filho.resultado)
        no.resultado = melhor
        if memoizar:
            memo.put(valor, melhor)
        return no

    return resolver(amount)

def buscar_estado(raiz, estado, metricas=None):
    metricas = metricas or Metricas()
    pendentes = [(raiz, [raiz.estado])]
    while pendentes:
        no, caminho = pendentes.pop()
        metricas.comparacoes += 1
        if no.estado == estado:
            return no, caminho
        for filho in reversed(no.filhos):
            pendentes.append((filho, caminho + [filho.estado]))
            metricas.saltos += 1
    return None, []
```
<!-- /codigo -->

![Figura 8.3. Exercício 8, Tarefa 3: a árvore de subproblemas de min_coins(6) e a busca por um estado](../evidencias/telas/08-3-programacao-dinamica.png)

Cada nó da árvore é um estado (o valor que falta) com o resultado, e cada filho é uma transição
(pagar 1, 3 ou 4). Com memo, um estado já resolvido vira folha marcada: 14 nós contra 24 sem memo,
para 7 estados. A busca por um estado é uma DFS, porque a árvore não está ordenada pelo estado: no
pior caso (estado ausente) visita todos os nós, O(nós), que é Θ(φⁿ) sem memo (229.970 visitas em
amount 25) e O(amount · |coins|) com memo. Um índice estado → nó na hash table custa O(nós) para
montar e O(1) esperado por busca, e compensa quando há muitas buscas.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-9"></a>

## Exercício 9: QuickSort e QuickSelect com instrumentação e lista encadeada

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-ordena%C3%A7%C3%A3o%20e%20sele%C3%A7%C3%A3o-6250D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28n%20log%20n%29%20%C2%B7%20O%28n%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: algoritmos/ordenacao.py _mediana_de_tres,particionar,_quicksort -->
```python
def _mediana_de_tres(lista, inicio, fim, metricas):
    meio = (inicio + fim) // 2
    for i, j in ((inicio, meio), (inicio, fim), (meio, fim)):
        metricas.comparacoes += 1
        if lista[j] < lista[i]:
            trocar(lista, i, j, metricas)
    trocar(lista, meio, fim, metricas)

def particionar(lista, inicio, fim, metricas, pivo="ultimo"):
    if pivo == "mediana3" and fim - inicio >= 2:
        _mediana_de_tres(lista, inicio, fim, metricas)
    valor = lista[fim]
    esquerda, direita = inicio, fim - 1
    while True:
        while esquerda < fim:
            metricas.comparacoes += 1
            if lista[esquerda] >= valor:
                break
            esquerda += 1
        while direita > inicio:
            metricas.comparacoes += 1
            if lista[direita] <= valor:
                break
            direita -= 1
        if esquerda >= direita:
            break
        trocar(lista, esquerda, direita, metricas)
        esquerda += 1
        direita -= 1
    trocar(lista, esquerda, fim, metricas)
    return esquerda

def _quicksort(lista, inicio, fim, short, pivo, metricas, nivel, ao_particionar):
    metricas.entrar(nivel)
    if fim - inicio + 1 <= max(1, short):   # subarray curto: Insertion Sort (com short ≤ 1, só o caso base)
        insertion_sort_trecho(lista, inicio, fim, metricas)
        return
    p = particionar(lista, inicio, fim, metricas, pivo)
    if ao_particionar:
        ao_particionar(lista, inicio, fim, p, nivel)
    _quicksort(lista, inicio, p - 1, short, pivo, metricas, nivel + 1, ao_particionar)
    _quicksort(lista, p + 1, fim, short, pivo, metricas, nivel + 1, ao_particionar)
```
<!-- /codigo -->

![Figura 9.1. Exercício 9, Tarefa 1: quicksort(arr, short) em quatro padrões, quatro valores de short e dois pivôs](../evidencias/telas/09-1-quicksort-quickselect.png)

Subarrays com até `short` elementos vão para o Insertion Sort. Com o pivô no fim, ordenado, reverso e
quase ordenado caem no pior caso: ≈ n²/2 = 2.000.000 comparações e profundidade ≈ n (2.000 quadros).
A mediana de três divide ao meio nos quatro padrões: 22.379 comparações e profundidade 11 no
ordenado. Uma primeira versão que só escolhia a mediana degenerava no reverso (505 mil comparações):
ordenar as três posições entre si, como está no código, corrigiu. Quanto ao short: nos padrões quase
em ordem o trecho curto já está quase ordenado e o Insertion é linear nele, então 32 vence; no
aleatório o trecho é desordenado e o ganho para em 8. As 32 saídas conferem com `sorted()`.

<!-- codigo: algoritmos/ordenacao.py selecionar_no_lugar -->
```python
def selecionar_no_lugar(lista, goal_index, metricas, pivo="ultimo", ao_particionar=None):
    if isinstance(goal_index, bool) or not isinstance(goal_index, int) or not 0 <= goal_index < len(lista):
        raise IndexError(f"goal_index deve estar entre 0 e {len(lista) - 1}, não {goal_index!r}")
    inicio, fim, nivel = 0, len(lista) - 1, 1
    while True:
        metricas.entrar(nivel)
        if inicio == fim:
            return lista[inicio]
        p = particionar(lista, inicio, fim, metricas, pivo)
        if ao_particionar:
            ao_particionar(lista, inicio, fim, p, nivel)
        if p == goal_index:
            return lista[p]
        inicio, fim = (inicio, p - 1) if goal_index < p else (p + 1, fim)
        nivel += 1
```
<!-- /codigo -->

![Figura 9.2. Exercício 9, Tarefa 2: quickselect contra ordenar tudo, e o pior caso](../evidencias/telas/09-2-quicksort-quickselect.png)

O QuickSelect usa a mesma partição e continua só no lado que contém `goal_index`: n + n/2 + n/4 + ... ≈
2n a 3n comparações, **O(n)** médio. Para a mediana de 100.000 elementos foram 268.093 comparações
contra 1.876.250 do QuickSort, 7,6 vezes menos somando cópias. O valor confere com `sorted()` em todos
os casos. O pior caso é O(n²): vetor ordenado, pivô no fim e goal_index = 0 fazem n(n − 1)/2
comparações; a mediana de três resolve com 4.019.

<!-- codigo: algoritmos/ordenacao.py particionar_lista,quicksort_lista -->
```python
def particionar_lista(lista, pivo, metricas=None):
    metricas = metricas or Metricas()
    partes = tuple(SinglyLinkedList(metricas=metricas) for _ in range(3))
    no = lista.head
    lista.head, lista._tail, lista._tamanho = None, None, 0
    while no:
        seguinte = no.next
        metricas.saltos += 1
        metricas.comparacoes += 1
        if no.value < pivo:
            destino = partes[0]
        else:
            metricas.comparacoes += 1
            destino = partes[1] if no.value == pivo else partes[2]
        destino.anexar_no(no)
        no = seguinte
    return partes

def quicksort_lista(lista, metricas=None, nivel=1):
    metricas = metricas or Metricas()
    metricas.entrar(nivel)
    if len(lista) <= 1:
        return lista
    menores, iguais, maiores = particionar_lista(lista, lista._tail.value, metricas)
    resultado = quicksort_lista(menores, metricas, nivel + 1)
    resultado.concatenar(iguais)
    resultado.concatenar(quicksort_lista(maiores, metricas, nivel + 1))
    return resultado
```
<!-- /codigo -->

![Figura 9.3. Exercício 9, Tarefa 3: partição estável na SinglyLinkedList e QuickSort na lista contra o array](../evidencias/telas/09-3-quicksort-quickselect.png)

A partição percorre a lista uma vez e religa cada nó no fim de uma de três listas (menores, iguais,
maiores), na ordem em que aparecem: é estável (3a antes de 3b; 5a, 5b, 5c) e copia zero valores, só
muda ponteiros next. Sem acesso por índice o custo muda: escolher o elemento do meio para a mediana
de três custa n/2 saltos (2.500 em 5.000), e a partição de Hoare precisa de um ponteiro andando para
trás, que a lista simples não tem. Por isso uso o pivô da cauda, O(1), e uma passada para a frente:
O(n) por partição, O(n log n) médio e O(n²) no pior, como no array, com constante maior (um ponteiro
por nó e nós espalhados na memória). Com muitos repetidos, a parte "iguais" sai da recursão inteira e
a lista faz menos comparações que o array (45.561 contra 62.423).

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-10"></a>

## Exercício 10: Lista encadeada com operações completas

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-lista%20encadeada-2A78D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%281%29%20%C2%B7%20O%28n%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: estruturas/lista_encadeada.py SinglyLinkedList.insert_first,SinglyLinkedList.insert_last,SinglyLinkedList.search,SinglyLinkedList.delete,SinglyLinkedList._desligar -->
```python
def insert_first(self, value):
    self.head = No(value, self.head)
    self.metricas.ligacoes += 2                 # novo.next e head
    if self._tamanho == 0:
        self._tail = self.head
    self._tamanho += 1

def insert_last(self, value):
    novo = No(value)
    if self.head is None:
        self.head = self._tail = novo
    else:
        self._ultimo().next = novo
        self._tail = novo
    self.metricas.ligacoes += 2
    self._tamanho += 1

def search(self, value):
    no, indice = self.head, 0
    while no:
        self.metricas.comparacoes += 1
        if no.value == value:
            return indice
        no, indice = no.next, indice + 1
        self.metricas.saltos += 1
    return -1

def delete(self, value):
    anterior, no = None, self.head
    while no:
        self.metricas.comparacoes += 1
        if no.value == value:
            self._desligar(anterior, no)
            return True
        anterior, no = no, no.next
        self.metricas.saltos += 1
    return False

def _desligar(self, anterior, no):
    if anterior is None:
        self.head = no.next
    else:
        anterior.next = no.next
    if no is self._tail:
        self._tail = anterior
    no.next = None
    self.metricas.ligacoes += 1
    self._tamanho -= 1
```
<!-- /codigo -->

![Figura 10.1. Exercício 10, Tarefa 1: insert_first, insert_last, search, delete, len e str](../evidencias/telas/10-1-lista-encadeada.png)

A tela parte da lista vazia (`[]`, len 0, search -1, delete False). `search` devolve o índice da
primeira ocorrência ou -1, e `delete` remove só a primeira ocorrência e devolve True ou False. Os
casos de borda que costumam quebrar uma lista com cauda estão na sequência: remover a cabeça,
remover a cauda (`delete(7)`) e esvaziar a lista (`delete(9)`), seguidos de `insert_last`, que só fica
certo se o ponteiro de cauda foi atualizado. A invariante (nós alcançáveis = len, sem ciclo, cauda =
último nó) vale em todos os passos.

<!-- codigo: estruturas/lista_encadeada.py SinglyLinkedList.insert_at,SinglyLinkedList.delete_at,SinglyLinkedList._no_em -->
```python
def insert_at(self, index, value):
    _exigir_indice(index)
    if not 0 <= index <= self._tamanho:
        raise IndexError(f"insert_at({index}): o índice deve estar entre 0 e {self._tamanho} "
                         f"(a lista tem {self._tamanho} elemento(s))")
    if index == 0:
        return self.insert_first(value)
    if index == self._tamanho:
        return self.insert_last(value)
    anterior = self._no_em(index - 1, "insert_at")
    anterior.next = No(value, anterior.next)
    self.metricas.ligacoes += 2
    self._tamanho += 1

def delete_at(self, index):
    _exigir_indice(index)
    if self._tamanho == 0:
        raise IndexError(f"delete_at({index}): a lista está vazia")
    if not 0 <= index < self._tamanho:
        raise IndexError(f"delete_at({index}): o índice deve estar entre 0 e {self._tamanho - 1}")
    anterior = None if index == 0 else self._no_em(index - 1, "delete_at")
    no = self.head if anterior is None else anterior.next
    self._desligar(anterior, no)
    return no.value

def _no_em(self, index, operacao):
    _exigir_indice(index)
    if not 0 <= index < self._tamanho:
        raise IndexError(f"{operacao}({index}): o índice deve estar entre 0 e {self._tamanho - 1}")
    no = self.head
    for _ in range(index):
        no = no.next
        self.metricas.saltos += 1
    return no
```
<!-- /codigo -->

![Figura 10.2. Exercício 10, Tarefa 2: insert_at e delete_at com validações e mensagens de erro](../evidencias/telas/10-2-lista-encadeada.png)

`insert_at` aceita 0..len (len insere no fim) e `delete_at` aceita 0..len − 1. Índice fora da faixa
levanta `IndexError` dizendo a operação, o índice, a faixa válida e o tamanho; índice que não é
inteiro (inclusive `True`, que o Python aceitaria como 1) levanta `TypeError`; a lista vazia tem
mensagem própria. A validação acontece antes de andar pela lista, então uma operação recusada não
muda nada.

![Figura 10.3. Exercício 10, Tarefa 3: Big O por operação, o custo da busca linear e o ponteiro de cauda](../evidencias/telas/10-3-lista-encadeada.png)

O experimento da busca linear mostra comparações = posição + 1 (n se ausente), tempo 10 vezes maior
quando n cresce 10 vezes e custo por comparação estável, entre 110 e 190 ns: **O(n)**. A decisão de
projeto foi manter o ponteiro de cauda. Sem ele, a k-ésima inserção no fim anda k − 1 nós e montar
a lista custa (n − 1)(n − 2)/2 saltos: 7.994.001 para 4.000 nós. Dobrar n quadruplica os saltos (o
tempo cresceu de 2,5 a 4 vezes): O(n²). Com a cauda, cada `insert_last` é O(1), zero saltos. O preço é um ponteiro a mais, que precisa
ser mantido certo em `delete`, `delete_at` e `concatenar` (e os testes conferem isso). Mantive porque
`insert_last` é a operação mais usada no trabalho: montar listas, as ocorrências do índice invertido e
a partição do Exercício 9. A cauda não ajuda a remover o último, que continua O(n) sem `prev`; isso
é o que a lista dupla do Exercício 11 resolve.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-11"></a>

## Exercício 11: Lista duplamente encadeada e Deque

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-lista%20dupla-2A78D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%281%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

<!-- codigo: estruturas/lista_dupla.py DoublyLinkedList._inserir_entre,DoublyLinkedList._remover,DoublyLinkedList.verificar -->
```python
def _inserir_entre(self, value, anterior, seguinte):
    novo = NoDuplo(value)
    novo.prev, novo.next = anterior, seguinte
    anterior.next = seguinte.prev = novo
    self.metricas.ligacoes += 4
    self._tamanho += 1

def _remover(self, no, operacao):
    if self._tamanho == 0:
        raise EstruturaVaziaError(f"{operacao}(): a estrutura está vazia")
    no.prev.next, no.next.prev = no.next, no.prev
    no.prev = no.next = None
    self.metricas.ligacoes += 2
    self._tamanho -= 1
    return no.value

def verificar(self):
    ida, no = 0, self._cabeca
    while no is not self._cauda and ida <= self._tamanho + 1:
        if no.next is None or no.next.prev is not no:
            return False
        no, ida = no.next, ida + 1
    volta, no = 0, self._cauda
    while no is not self._cabeca and volta <= self._tamanho + 1:
        if no.prev is None or no.prev.next is not no:
            return False
        no, volta = no.prev, volta + 1
    return (ida - 1 == volta - 1 == self._tamanho and self._cabeca.prev is None and self._cauda.next is None)
```
<!-- /codigo -->

![Figura 11.1. Exercício 11, Tarefa 1: DoublyLinkedList com sentinelas](../evidencias/telas/11-1-deque.png)

Usei duas sentinelas fixas, cabeça e cauda, que nunca guardam valor. Assim todo nó real tem `prev` e
`next` preenchidos e inserir ou remover nas pontas é sempre o mesmo código, sem caso especial para a
lista vazia ou com um elemento. Inserir escreve 4 ponteiros e remover escreve 2, com qualquer
tamanho. O nó removido tem `prev` e `next` zerados, para que uma referência antiga não alcance mais
a lista.

<!-- codigo: estruturas/lista_dupla.py Deque.remove_left,Deque.peek_right,Deque._renomear -->
```python
def remove_left(self):
    return self._renomear(self._lista.delete_first, "remove_left")

def peek_right(self):
    return self._renomear(self._lista.last, "peek_right")

@staticmethod
def _renomear(operacao, nome):
    try:
        return operacao()
    except EstruturaVaziaError:
        raise EstruturaVaziaError(f"{nome}(): o deque está vazio") from None
```
<!-- /codigo -->

![Figura 11.2. Exercício 11, Tarefa 2: o Deque sobre a lista dupla e o uso das duas pontas](../evidencias/telas/11-2-deque.png)

Cada método do Deque é uma chamada O(1) às pontas da lista. Deque vazio: `remove_*` e `peek_*`
levantam `EstruturaVaziaError` (subclasse de `IndexError`) com o nome do método do Deque, não o da
lista por baixo. Escolhi não devolver None porque None pode ser um valor guardado. O teste de
palíndromo remove um caractere de cada ponta até sobrar um.

![Figura 11.3. Exercício 11, Tarefa 3: a bateria de sequências contra collections.deque e a evidência de O(1)](../evidencias/telas/11-3-deque.png)

A bateria roda cinco padrões que alternam inserções e remoções nas duas pontas (alternado, pilha,
fila, enche e esvazia, aleatório), com 1.000 e 100.000 operações. Cada resposta é comparada com a do
`collections.deque`; as operações em deque vazio têm de levantar o erro com o oráculo também vazio; e
as invariantes (para todo nó, `next.prev` é ele mesmo e `prev.next` também, ida e volta contam o
tamanho) são conferidas a cada 1.000 operações e no fim de cada sequência. Tudo confere. Para a
complexidade, rodei 100.000 operações sobre deques que já tinham de 1.000 a 1.000.000 elementos: 3
ponteiros por operação e de 318 a 364 ns, sem crescer com N. **O(1)** em todas as operações das pontas.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="exercicio-12"></a>

## Exercício 12: Motor de indexação e consulta

<!-- so-github -->
<img src="https://img.shields.io/badge/tema-sistema%20integrado-6250D6?style=flat-square" /> <img src="https://img.shields.io/badge/Big%20O-O%28T%29%20%C2%B7%20O%28r%20log%20r%29-1E3A8A?style=flat-square" />
<!-- /so-github -->

O motor junta as estruturas do trabalho: `HashTableChained` (índice invertido, memo da distância de
edição e tabelas auxiliares), `SinglyLinkedList` (ocorrências de cada termo), `BinarySearchTree`
(termos em ordem), `Stack` (conversão e avaliação da consulta), `Queue` (diagnóstico por largura),
QuickSort instrumentado (ranqueamento) e recursão com programação dinâmica (sugestão de termo).

<!-- codigo: algoritmos/indexador.py tokenizar,MotorDeBusca._indexar -->
```python
def tokenizar(texto):
    palavras = re.findall(r"[a-z0-9]+", normalizar(texto))
    return [(posicao, termo) for posicao, termo in enumerate(palavras) if termo not in STOPWORDS]

def _indexar(self, doc_id, texto):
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
```
<!-- /codigo -->

![Figura 12.1. Exercício 12, Tarefa 1: tokenização, índice invertido com listas de ocorrências e BST de termos](../evidencias/telas/12-1-motor-busca.png)

Os 14 documentos estão em `src/dados.py`. A tokenização deixa tudo minúsculo, tira acento e pontuação
e descarta stopwords, guardando a posição original de cada termo. No índice, cada termo aponta para
uma lista encadeada de `(doc_id, posições)`; como os documentos são indexados em ordem e a lista tem
cauda, as ocorrências entram no fim em O(1) e já ficam em ordem de doc_id, que é o que a consulta
precisa. A BST guarda os mesmos 101 termos: o in-order é igual às chaves da hash table ordenadas, e
a busca por termo custa até h + 1 comparações.

<!-- codigo: algoritmos/indexador.py para_posfixa,interseccao -->
```python
def interseccao(a, b, metricas, adaptativa=True):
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

def para_posfixa(tokens):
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
```
<!-- /codigo -->

![Figura 12.2. Exercício 12, Tarefa 2: consultas booleanas com a Stack, entradas inválidas e o diagnóstico da BST com a Queue](../evidencias/telas/12-2-motor-busca.png)

A consulta passa por shunting-yard com a Stack (NOT > AND > OR, AND implícito entre dois termos) e a
pós-fixa é avaliada com outra Stack sobre listas crescentes de doc_ids: AND e OR por intercalação,
O(|a| + |b|), e NOT por complemento, O(N). As 8 respostas conferem com uma avaliação por conjuntos
feita à parte (e 400 consultas aleatórias nos testes). Consultas inválidas são recusadas com a causa.
Operador só em maiúsculas: "and" minúsculo é termo, e um documento que fala dos próprios operadores
continua encontrável. O diagnóstico percorre a BST em largura com a Queue: altura 11 contra a mínima
6, níveis 0 a 2 cheios e 71,3% dos nós com diferença de altura entre filhos de no máximo 1.

<!-- codigo: algoritmos/indexador.py MotorDeBusca.pontuar,MotorDeBusca.sugerir -->
```python
def pontuar(self, doc_ids, termos):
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

def sugerir(self, termo, limite=2, podar=True, metricas=None):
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
```
<!-- /codigo -->

![Figura 12.3. Exercício 12, Tarefa 3: ranqueamento com QuickSort, sugestão por distância de edição e custo assintótico](../evidencias/telas/12-3-motor-busca.png)

O score soma tf · idf de cada termo da consulta com um bônus 1/(1 + primeira posição), e a ordenação
usa o QuickSort do Exercício 9 (mediana de três, short 8): em 4.000 documentos sintéticos, ≈ 1,1 · r ·
log₂ r comparações, o caso médio. Para termos ausentes, a sugestão calcula a distância de edição
recursiva com memo na `HashTableChained`, chave (i, j), o tamanho dos dois prefixos: "hahs" vira
"hash" com 49 chamadas, contra 481 sem memo, e "ordenacao" × "ordenada" cai de 897.625 para 217
chamadas, de exponencial para O(m · n). Essa é a justificativa da PD no módulo: a mesma recursão,
com os subproblemas (i, j) resolvidos uma vez. A tabela de custos fecha a análise de indexação,
consulta, ranqueamento e sugestão.

![Figura 12.4. Exercício 12, Tarefa 3 (cont.): as duas otimizações medidas e a indexação em escala](../evidencias/telas/12-4-motor-busca.png)

Otimização 1, poda na sugestão: a distância de edição nunca é menor que a diferença de comprimento,
então um termo com |len(a) − len(b)| maior que a melhor distância já achada não pode vencer e nem é
calculado. A resposta é a mesma e as chamadas caem de 40% a 75%. O pior caso continua O(V · m · n),
mas o fator V passa a contar só os termos de comprimento parecido. Otimização 2, AND adaptativo:
quando uma lista é muito menor (|a| · log₂ |b| < |a| + |b|), cada elemento dela é procurado na maior
por busca binária, O(|a| · log |b|). Com termos Zipf em 8.000 documentos, termo frequente com termo
raro fica 19 a 27 vezes mais barato, e dois termos frequentes mantêm a intercalação. A indexação em
escala mostra µs por token estável, O(T). Ficam dois gargalos documentados: a BST não se ajusta
sozinha (altura acima da mínima) e, numa cadeia de AND, intersectar primeiro os termos de menor df
seria o próximo passo.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="testes"></a>

## Testes automatizados

![Figura 13.1. Os módulos do projeto e os testes agrupados por classe, com o que cada grupo confere](../evidencias/telas/13-1-testes.png)

![Figura 13.2. A suíte completa pelo unittest: 68 testes passando no Ubuntu](../evidencias/telas/13-2-testes.png)

Os testes usam só `unittest` e conferem o núcleo contra referências independentes: `sorted`, `set`,
`dict`, `collections.deque`, `eval` e força bruta. Cobrem os casos de borda de cada estrutura
(vazia, um elemento, cheia, índice inválido, chave ausente, entrada inválida, árvore degenerada) e as
equivalências que o enunciado pede: dedup lenta igual à rápida, recursão pura igual à memoizada,
poda que não muda a resposta, deque igual ao oráculo depois de sequências longas.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="referencias"></a>

## Referências

- BELLMAN, R. *Dynamic programming*. Princeton: Princeton University Press, 1957.
- BHARGAVA, A. Y. *Entendendo algoritmos*: um guia ilustrado para programadores e outros curiosos. 2. ed. São Paulo: Novatec, 2024.
- CANNING, J.; BRODER, A.; LAFORE, R. *Data structures & algorithms in Python*. Boston: Addison-Wesley, 2022.
- CORMEN, T. H. et al. *Algoritmos: teoria e prática*. 3. ed. Rio de Janeiro: Elsevier, 2012.
- DIJKSTRA, E. W. *Algol 60 translation*: an Algol 60 translator for the X1. Amsterdam: Mathematisch Centrum, 1961.
- HOARE, C. A. R. Algorithm 65: Find. *Communications of the ACM*, v. 4, n. 7, p. 321-322, 1961.
- HOARE, C. A. R. Quicksort. *The Computer Journal*, v. 5, n. 1, p. 10-16, 1962.
- KNUTH, D. E. *The art of computer programming*: volume 3, sorting and searching. 2. ed. Reading: Addison-Wesley, 1998.
- LEVENSHTEIN, V. I. Binary codes capable of correcting deletions, insertions, and reversals. *Soviet Physics Doklady*, v. 10, n. 8, p. 707-710, 1966.
- MANNING, C. D.; RAGHAVAN, P.; SCHÜTZE, H. *Introduction to information retrieval*. Cambridge: Cambridge University Press, 2008.
- WENGROW, J. *A common-sense guide to data structures and algorithms in Python*: volume 1. Raleigh: The Pragmatic Bookshelf, 2023.

<!-- so-github -->
<p align="right"><a href="#sumario">⬆ voltar ao sumário</a></p>
<!-- /so-github -->

<a id="video"></a>

## Vídeo de defesa

Vídeo de 5 a 8 minutos, no Google Drive institucional, com permissão de visualização para qualquer
pessoa com o link. Ele cobre um exemplo de instrumentação e como ele sustenta a análise, um caso de
borda tratado e a justificativa de uma otimização.

<!-- video: -->
**Link do vídeo:** a inserir.
<!-- /video -->
