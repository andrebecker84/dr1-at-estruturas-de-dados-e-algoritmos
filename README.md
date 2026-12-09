<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:03070c,55:0b2a40,100:0a84c6&height=210&section=header&text=Estruturas%20de%20Dados%20%26%20Algoritmos&fontSize=46&fontColor=2ec8ff&fontAlignY=36&desc=Velocidade%20e%20Qualidade%20com%20Estruturas%20de%20Dados%20e%20Algoritmos%20%C2%B7%20DR1-AT&descAlignY=58&descSize=17&descColor=d4e8f5" width="100%" />

# 🧮 Estruturas de Dados e Algoritmos em Python: o Assessment

**Buscas, ordenações, hash table, pilha, fila, árvores, listas encadeadas, recursão e programação dinâmica, implementadas do zero, instrumentadas e integradas num motor de indexação e consulta**

<sub>DR1-AT · Bloco Ciência da Computação · Trabalho individual</sub>

<br/>

[![Página](https://img.shields.io/badge/P%C3%A1gina-notebook%20online-2EC8FF?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=03070c)](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/)
[![Notebook](https://img.shields.io/badge/Notebook-an%C3%A1lise%20completa-F37626?style=for-the-badge&logo=jupyter&logoColor=white&labelColor=03070c)](andre_becker_DR1_AT.ipynb)
[![nbviewer](https://img.shields.io/badge/nbviewer-vers%C3%A3o%20renderizada-0A84C6?style=for-the-badge&logo=jupyter&logoColor=white&labelColor=03070c)](https://nbviewer.org/github/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos/blob/main/andre_becker_DR1_AT.ipynb)
[![Relatório](https://img.shields.io/badge/Relat%C3%B3rio-12%20exerc%C3%ADcios%20%C2%B7%2039%20telas-6B54D6?style=for-the-badge&logo=markdown&logoColor=white&labelColor=03070c)](docs/RELATORIO_AT.md)

<br/>

[![Python](https://img.shields.io/badge/Python-3.15.2-3776AB?style=flat-square&labelColor=0b1826&logo=python&logoColor=white)](#stack)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04%20(WSL2)-E95420?style=flat-square&logo=ubuntu&logoColor=white)](#stack)
[![Biblioteca padrão](https://img.shields.io/badge/depend%C3%AAncias-s%C3%B3%20biblioteca%20padr%C3%A3o-3776AB?style=flat-square&labelColor=0b1826&logo=python&logoColor=white)](#stack)
[![Testes](https://img.shields.io/badge/unittest-68%20passando-119E74?style=flat-square&labelColor=0b1826)](#testes)
[![Estruturas](https://img.shields.io/badge/estruturas-9%20do%20zero-6B54D6?style=flat-square&labelColor=0b1826)](#exercicios)
[![License](https://img.shields.io/badge/license-source%20available-8957e5?style=flat-square&labelColor=0b1826)](LICENSE)
[![Status](https://img.shields.io/badge/status-entregue-2DA44E?style=flat-square&labelColor=0b1826)](#estado)

<br/>

<img src="evidencias/graficos/ex09_pivo.png" alt="Gráfico: comparações do QuickSort com pivô no fim e com mediana de três, em quatro padrões de entrada" width="820" />

<sub>QuickSort com 2.000 elementos: o pivô no fim cai em ≈ n²/2 comparações em três dos quatro padrões; a mediana de três mantém todos perto de n·log₂ n (Exercício 9).</sub>

</div>

---

<a id="indice"></a>

## 📚 Índice

| | O trabalho | | Qualidade e entrega |
|:---:|---|:---:|---|
| 01 | [Visão geral](#visao-geral) | 07 | [Testes automatizados](#testes) |
| 02 | [Os 12 exercícios](#exercicios) | 08 | [Atendimento à rubrica](#atendimento) |
| 03 | [Gráficos](#graficos) | 09 | [Estrutura do projeto](#estrutura) |
| 04 | [Arquitetura](#arquitetura) | 10 | [Estado do projeto](#estado) |
| 05 | [Stack](#stack) | 11 | [Referências](#referencias) |
| 06 | [Como executar](#como-executar) | 12 | [Licença](#licenca) |

---

<a id="visao-geral"></a>

## 💡 Visão geral

Assessment da disciplina, com 12 exercícios que cobrem as quatro competências da rubrica. Implementei
as estruturas do zero e meço o custo **contando passos**: comparações de chaves, cópias (uma troca
vale 3), chamadas, profundidade da pilha, saltos de ponteiro e ponteiros escritos. A notação Big O
explica como esses números crescem, e o tempo aparece só como apoio.

| Competência | Ex. | O que o trabalho mostra |
|:---:|:---:|---|
| ![Big O](https://img.shields.io/badge/compet%C3%AAncia-Big%20O-0A84C6?style=flat-square&labelColor=0b1826) | 1 a 3 | buscas, ordenações quadráticas e otimizações medidas, com melhor, médio e pior caso |
| ![hash, pilha e fila](https://img.shields.io/badge/compet%C3%AAncia-hash%2C%20pilha%20e%20fila-119E74?style=flat-square&labelColor=0b1826) | 4 a 6 | hash table com encadeamento, pilha e fila com overflow e underflow, parser de expressão e simulador |
| ![recursão e PD](https://img.shields.io/badge/compet%C3%AAncia-recurs%C3%A3o%20e%20PD-D2622A?style=flat-square&labelColor=0b1826) | 7 a 9 | travessia recursiva, memoização na própria hash table, QuickSort e QuickSelect instrumentados |
| ![listas e árvores](https://img.shields.io/badge/compet%C3%AAncia-listas%20e%20%C3%A1rvores-6B54D6?style=flat-square&labelColor=0b1826) | 10 a 12 | lista encadeada, lista dupla e Deque O(1), e o motor de busca que integra tudo |

As telas são da execução real no meu terminal, o **WezTerm** com o Ubuntu do WSL2 e o shell fish,
capturadas direto da janela, uma por Tarefa. Cada script confere o próprio resultado com `[OK]` ou
`[FALHA]` contra uma referência independente.

> **Bloco:** Ciência da Computação  
> **Disciplina:** Velocidade e Qualidade com Estruturas de Dados e Algoritmos  
> **Trimestre:** 26E4  
> **Professor:** Ian Monteiro Nunes  
> **Aluno:** André Luis Becker  
> **Sala:** GRLENGR2C2-N2-L1  
> **Modalidade:** Individual

> [!IMPORTANT]
> **Decisões declaradas**
> - Os nomes pedidos no enunciado foram mantidos (`linear_search`, `binary_search`, `SinglyLinkedList`,
>   `HashTableChained`, `min_coins`, `quicksort(arr, short)`, `quickselect(arr, goal_index)`, `Deque`...);
>   os contadores entram como parâmetro opcional `metricas`.
> - A pré-condição da busca binária é verificada por amostragem, em O(log n), e a falha levanta
>   `PreCondicaoViolada`; a verificação completa continua disponível.
> - `get` e `delete` de chave ausente levantam `KeyError`, e remover de deque vazio levanta
>   `EstruturaVaziaError`: None nunca é usado como sinal de ausência, porque pode ser um valor guardado.
> - O hash é determinístico (FNV-1a e índice de Fibonacci), para as contagens serem reproduzíveis.
> - A mediana de três ordena as três posições entre si; uma versão que só escolhia a mediana
>   degenerava no vetor reverso, e a correção está documentada no Exercício 9.
> - No motor de busca, operadores só em maiúsculas: "and" minúsculo é termo.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="exercicios"></a>

## 🧭 Os 12 exercícios

#### 📏 Big O · Ex. 1 a 3

| Ex. | Problema | Resultado principal | Big O | Notebook |
|:---:|---|---|---|:---:|
| 1 | Busca linear e binária | 10⁶ elementos: 1.000.000 contra 40 comparações; pré-condição em 40 leituras | O(n) · O(log n) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex01) |
| 2 | Ordenações e BST | quase ordenado: insertion faz 0,2% das comparações do aleatório | O(n²) · O(n + I) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex02) |
| 3 | Dedup e k menores | 31.996.000 → 2.348 comparações; QuickSelect até 7,3× mais barato | O(n²) → O(n) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex03) |

#### 🗂️ Hash, pilha e fila · Ex. 4 a 6

| Ex. | Problema | Resultado principal | Big O | Notebook |
|:---:|---|---|---|:---:|
| 4 | Hash table com encadeamento | 1 + α/2 comparações medidas = teoria; ataque h mod m: 2.000 chaves num bucket | O(1 + α) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex04) |
| 5 | Pilha, fila e expressão | overflow e underflow explícitos; a recursiva estoura em altura 4.999, a iterativa não | O(1) · O(n) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex05) |
| 6 | Simulador de checkout | 28 eventos, 5 erros registrados sem parar; a BST degrada para h ≈ n/4 | O(1) · O(h) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex06) |

#### 🔁 Recursão e programação dinâmica · Ex. 7 a 9

| Ex. | Problema | Resultado principal | Big O | Notebook |
|:---:|---|---|---|:---:|
| 7 | Árvore de diretórios | 1 chamada por nó; delete de diretório com filhos exige `recursivo=True` | O(N) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex07) |
| 8 | Troco mínimo | 2.550.408 → 86 chamadas (amount 30) com memo na `HashTableChained` | Θ(φⁿ) → O(n·k) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex08) |
| 9 | QuickSort e QuickSelect | mediana de 3: 2.000.998 → 22.379 comparações no ordenado | O(n log n) · O(n) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex09) |

#### 🔗 Listas e árvores · Ex. 10 a 12

| Ex. | Problema | Resultado principal | Big O | Notebook |
|:---:|---|---|---|:---:|
| 10 | Lista encadeada | sem cauda, montar 4.000 nós custa 7.994.001 saltos; com cauda, 0 | O(1) · O(n) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex10) |
| 11 | Lista dupla e Deque | 10 sequências, até 100.000 operações, idênticas ao `collections.deque` | O(1) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex11) |
| 12 | Motor de indexação e consulta | AND adaptativo 19 a 27× mais barato; poda corta 40 a 75% da sugestão | O(T) · O(r log r) | [ver](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#ex12) |

O [notebook](andre_becker_DR1_AT.ipynb) segue o mesmo roteiro em todos os exercícios: selos e
indicadores, 📐 fundamentação e decisões, 🧩 implementação, 🖥️ cada Tarefa no terminal e 📊 análise.
O [relatório](docs/RELATORIO_AT.md) reúne o código, as 39 telas e a análise de cada Tarefa, e é a
base do PDF de entrega. O texto completo do [enunciado](docs/context/enunciado-DR1-AT.md) e da
[rubrica](docs/context/rubrica-DR1-AT.md) está em `docs/context/`.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="graficos"></a>

## 📈 Gráficos

<table>
<tr>
<td width="50%"><img src="evidencias/graficos/ex01_buscas.png" alt="Exercício 1: comparações da busca linear e da binária"><br/><sub><b>Ex. 1</b> · a linear cresce com n; a binária encosta em 2·⌊log₂ n⌋ + 2</sub></td>
<td width="50%"><img src="evidencias/graficos/ex04_carga.png" alt="Exercício 4: comparações por busca conforme o fator de carga"><br/><sub><b>Ex. 4</b> · os pontos medidos caem sobre 1 + α/2 e α</sub></td>
</tr>
<tr>
<td width="50%"><img src="evidencias/graficos/ex08_memo.png" alt="Exercício 8: chamadas de min_coins com e sem memoização"><br/><sub><b>Ex. 8</b> · exponencial sem memo; sob o limite linear com memo</sub></td>
<td width="50%"><img src="evidencias/graficos/ex10_cauda.png" alt="Exercício 10: saltos para montar a lista com e sem ponteiro de cauda"><br/><sub><b>Ex. 10</b> · sem cauda, montar a lista é quadrático</sub></td>
</tr>
<tr>
<td width="50%"><img src="evidencias/graficos/ex02_insertion.png" alt="Exercício 2: comparações do Insertion Sort por padrão de entrada"><br/><sub><b>Ex. 2</b> · o Insertion Sort é linear nos padrões quase em ordem</sub></td>
<td width="50%"><img src="evidencias/graficos/ex12_and_adaptativo.png" alt="Exercício 12: comparações do AND por intercalação e adaptativo"><br/><sub><b>Ex. 12</b> · com um termo raro, o AND adaptativo corta as comparações</sub></td>
</tr>
</table>

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="arquitetura"></a>

## 🏗️ Arquitetura

```mermaid
flowchart LR
    ex["exNN_*.py<br/>um por exercício"] --> alg["algoritmos/<br/>buscas, ordenação, PD, motor"]
    ex --> est["estruturas/<br/>listas, pilha, fila, hash, árvores"]
    alg --> est
    ex --> dados["dados.py<br/>entradas com semente fixa"]
    ex --> ver["verificacao.py<br/>referências independentes"]
    ex --> saida["apresentacao/<br/>tabelas do terminal"]
    nb["notebook<br/>apoio_notebook.py"] --> alg
    testes["tests/"] --> alg
    testes --> est
```

| Camada | Pasta | Papel |
|---|---|---|
| Estruturas | `src/estruturas/` | `SinglyLinkedList`, `DoublyLinkedList` e `Deque`, `Stack` e `Queue`, `HashTableChained`, `BinarySearchTree`, árvores de expressão e de diretórios, e `Metricas` |
| Algoritmos | `src/algoritmos/` | buscas, ordenações, seleção, programação dinâmica, simulador e motor de busca; sem `print`, somam os passos num `Metricas` |
| Visão | `src/apresentacao/`, `src/apoio_notebook.py` | tabelas e `[OK]`/`[FALHA]` no terminal; cartões, figuras e gráficos no notebook |
| Controle | `src/exNN_*.py`, `src/demo.py` | uma parte por Tarefa (`python ex04_hashtable.py 2`) e o menu de demonstração |
| Testes | `src/tests/` | 68 testes, com resumo por classe em `python -m tests` |

### 🧩 Princípios aplicados

- **Reúso entre exercícios:** a lista encadeada do Ex. 10 é o bucket da hash table do Ex. 4, que é o
  memo do Ex. 8 e o índice do Ex. 12; a `Stack` do Ex. 5 faz o in-order da BST e a conversão de
  consultas; o QuickSort do Ex. 9 ordena o ranking.
- **Responsabilidade única:** estrutura, algoritmo, contagem, dados, verificação e saída ficam em
  módulos separados.
- **Invariantes verificáveis:** toda estrutura tem `verificar()`, usada nos scripts e nos testes.
- **Verificação independente:** `verificacao.py` e os testes comparam com `sorted`, `set`, `dict`,
  `collections.deque` e força bruta, nunca usados dentro dos algoritmos.
- **YAGNI:** sem dependências externas; o notebook é a única parte que usa `matplotlib`.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="stack"></a>

## 🛠️ Stack

| Item | Uso |
|---|---|
| **Python 3.15.2** | Versão do projeto, fixada no `.python-version` com o `uv`. Usada no Windows 11 e no Ubuntu 24.04 (WSL2), onde rodaram os prints. O código funciona a partir do Python 3.11 (`enum.StrEnum`). |
| **Biblioteca padrão** | `random`, `math`, `re`, `time`, `sys`, `operator`, `unicodedata`, `dataclasses`, `enum`, `unittest`; o `collections.deque` só como oráculo, no Ex. 11 e nos testes. |
| **WezTerm + fish** | Terminal das evidências, com o Ubuntu do WSL2; as telas são capturadas direto da janela, sem recorte nem edição. |
| **Jupyter + matplotlib** | Só no notebook. Ele é executado no Python 3.12, porque o `matplotlib` ainda não tem pacote para o 3.15. |

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="como-executar"></a>

## ▶️ Como executar

### Pré-requisitos

- Python 3.11 ou superior. Nada para instalar além dele.
- O projeto fixa o **3.15.2** no `.python-version`. Com o [uv](https://docs.astral.sh/uv/), ele é
  instalado com `uv python install 3.15.2`.

### Exercícios

Cada exercício é um script independente, executado de dentro de `src/`. Sem argumento ele roda todas
as Tarefas; com um número, só aquela:

```bash
cd src
python ex01_buscas.py
python ex12_motor_busca.py 3
```

### Menu de demonstração

O `demo.py` reúne tudo num menu: cada opção mostra o comando, roda o exercício e exibe a saída uma
seção por tela (Enter passa para a próxima), sem precisar rolar o terminal.

```bash
cd src
python demo.py
```

### Notebook

O notebook executado também está publicado como [página do GitHub Pages](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/), com o tema escuro,
o menu lateral dos 12 exercícios e as telas embutidas; ela não depende da cota do nbviewer. O arquivo
[`andre_becker_DR1_AT.ipynb`](andre_becker_DR1_AT.ipynb) abre aqui no GitHub, no
[nbviewer](https://nbviewer.org/github/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos/blob/main/andre_becker_DR1_AT.ipynb) ou no Jupyter.
Para executar de novo, os gráficos precisam do `matplotlib`.

> [!TIP]
> No Linux e no WSL, use `python3` no lugar de `python`. As contagens são as mesmas em qualquer
> sistema, por causa da semente fixa; só as colunas de tempo mudam de uma máquina para outra.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="testes"></a>

## ✅ Testes automatizados

| Arquivo | Testes | O que confere |
|---|:---:|---|
| `src/tests/test_buscas_ordenacao.py` | 17 | buscas e o limite 2⌊log₂ n⌋ + 2; as quatro ordenações iguais ao `sorted()`; dedup lenta = rápida = `dict.fromkeys` em 400 listas; k menores nas três versões; QuickSort com 4 shorts e 2 pivôs; QuickSelect em todos os índices; partição estável |
| `src/tests/test_hash_pilha_fila.py` | 16 | hash table contra `dict`, rehash e colisões adversárias; pilha e fila com overflow, underflow e fila circular contra `deque`; árvore de expressão contra `eval` e entradas inválidas; simulador com 3.000 eventos |
| `src/tests/test_arvores_dinamica.py` | 13 | BST contra lista ordenada e degeneração; walk, validações e delete da árvore de diretórios; `min_coins` memo = pura = força bruta; árvore de estados; Levenshtein |
| `src/tests/test_listas.py` | 10 | lista encadeada contra `list`, cauda após remoções e mensagens de erro; lista dupla e Deque contra `collections.deque` em sequências longas |
| `src/tests/test_motor.py` | 12 | tokenização e índice; 400 consultas aleatórias contra `set`; consultas inválidas; AND adaptativo; ranking, sugestões e poda que não muda a resposta |

```bash
cd src
python -m tests                                   # resumo por classe de teste
python -m unittest discover -s tests -t . -v      # a saída padrão do unittest
```

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="atendimento"></a>

## 🎯 Atendimento à rubrica

| Competência | Critério | Onde está |
|---|---|---|
| 1. Big O | buscas com retorno correto e não encontrado | Ex. 1 e Ex. 10 |
| 1. Big O | instrumentação de comparações e cópias | Ex. 1, 2, 3 e 9 |
| 1. Big O | melhor, médio e pior caso | Ex. 1, 2, 3 e 9 |
| 1. Big O | otimizar mantendo corretude por testes | Ex. 3 e Ex. 12, com os testes de equivalência |
| 1. Big O | justificar com trade-offs e evidências | Ex. 1 (pré-condição), 3, 10 (cauda) e 12 (otimizações) |
| 2. Hash, filas e pilhas | hash table com encadeamento e put/get/delete | Ex. 4 |
| 2. Hash, filas e pilhas | pilha e fila com invariantes, overflow e underflow | Ex. 5 |
| 2. Hash, filas e pilhas | parsing e avaliação com entradas inválidas | Ex. 5 e Ex. 12 |
| 2. Hash, filas e pilhas | simulador com filas, rastreável e consistente | Ex. 6 |
| 2. Hash, filas e pilhas | documentação e testes de casos de borda | docstrings de `src/estruturas/` e [testes](#testes) |
| 3. Recursão e PD | travessia recursiva com caso base e composição | Ex. 7 e Ex. 5 |
| 3. Recursão e PD | sobreposição de subproblemas e memoização | Ex. 8 e Ex. 12 |
| 3. Recursão e PD | QuickSort e QuickSelect instrumentados | Ex. 9 e Ex. 3 |
| 3. Recursão e PD | Big O da recursão, profundidade e memória | Ex. 5, 8 e 9 |
| 3. Recursão e PD | PD num módulo aplicado com ganho medido | Ex. 12 (sugestão de termo) |
| 4. Listas e árvores | lista encadeada com casos de borda | Ex. 10 |
| 4. Listas e árvores | eficiência da lista contra array | Ex. 1, 9 e 10 |
| 4. Listas e árvores | lista dupla e deque O(1) | Ex. 11 |
| 4. Listas e árvores | BST com inserção, busca e deleção | Ex. 2, 6 e 12 |
| 4. Listas e árvores | árvores e listas num sistema maior | Ex. 12 |

A tabela com a figura de cada evidência está no [relatório](docs/RELATORIO_AT.md#rubrica) e no
[notebook](https://andrebecker84.github.io/dr1-at-estruturas-de-dados-e-algoritmos/#rubrica).

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="estrutura"></a>

## 📁 Estrutura do projeto

```
DR1_AT/
├── andre_becker_DR1_AT.ipynb    notebook com a análise completa
├── LICENSE                      licença de código visível, com o aviso LGPD
├── src/
│   ├── estruturas/              listas, pilha, fila, hash table, BST, árvores de expressão e diretórios, métricas
│   ├── algoritmos/              buscas, ordenações, seleção, PD, simulador e motor de busca (sem entrada e saída)
│   ├── apresentacao/            tabelas do terminal
│   ├── tests/                   68 testes e o resumo por classe (python -m tests)
│   ├── apoio_notebook.py        cartões, tabelas, figuras e gráficos do notebook
│   ├── dados.py                 entradas dos experimentos, documentos e corpus sintético
│   ├── verificacao.py           conferências independentes
│   ├── demo.py                  menu de demonstração
│   └── ex01 ... ex12            um script por exercício, uma parte por Tarefa
├── docs/
│   ├── RELATORIO_AT.md          código, telas e análise de cada Tarefa (base do PDF)
│   ├── index.html               o notebook publicado no GitHub Pages
│   └── context/                 enunciado e rubrica
└── evidencias/
    ├── telas/                   prints do WezTerm, NN-P = Exercício N, Tarefa P
    ├── graficos/                gráficos do notebook
    └── saidas/                  texto de cada tela
```

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="estado"></a>

## 📌 Estado do projeto

Os 12 exercícios estão implementados, executados e documentados, e os 68 testes passam. O documento
de entrega (`andre_becker_DR1_AT.pdf`, organizado por exercício e navegável, com o link do vídeo no
fim) vai pela plataforma do Infnet e não é versionado aqui.

🎥 **Vídeo de defesa:** link no fim do PDF de entrega.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="referencias"></a>

## 📖 Referências

- WENGROW, J. *A Common-Sense Guide to Data Structures and Algorithms in Python*, vol. 1. Pragmatic Bookshelf, 2023.
- CANNING, J.; BRODER, A.; LAFORE, R. *Data Structures & Algorithms in Python*. Addison-Wesley, 2022.
- BHARGAVA, A. Y. *Entendendo algoritmos*. 2. ed. Novatec, 2024.
- CORMEN, T. H. et al. *Algoritmos: teoria e prática*. 3. ed. Elsevier, 2012. Caps. 7, 9, 11, 12 e 15.
- KNUTH, D. E. *The Art of Computer Programming*, vol. 3. 2. ed. Addison-Wesley, 1998.
- HOARE, C. A. R. Quicksort. *The Computer Journal*, v. 5, n. 1, 1962; e Algorithm 65: Find. *Communications of the ACM*, v. 4, n. 7, 1961.
- BELLMAN, R. *Dynamic Programming*. Princeton University Press, 1957.
- LEVENSHTEIN, V. I. Binary codes capable of correcting deletions, insertions, and reversals. *Soviet Physics Doklady*, v. 10, n. 8, 1966.
- MANNING, C. D.; RAGHAVAN, P.; SCHÜTZE, H. *Introduction to Information Retrieval*. Cambridge University Press, 2008.

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>

---

<a id="licenca"></a>

## 📜 Licença

Copyright © 2026 André Luis Becker. Todos os direitos reservados, sobre a contribuição original
deste trabalho.

Este repositório é **de código visível (source-available), não de código aberto**. É público para
ser lido, estudado e avaliado, e o corpo docente da instituição avaliadora pode executá-lo
livremente para conferir a entrega. Qualquer outro uso, incluindo clonar, executar, modificar ou
redistribuir, depende de autorização escrita.

O enunciado, a rubrica e as definições fornecidas pelo professor não são alcançados por esta
licença e seguem os termos de seus autores.

Os termos completos, com o anexo de proteção de dados (LGPD), estão na [LICENSE](LICENSE). Pedidos
de autorização são gratuitos: abra uma [issue](https://github.com/andrebecker84/dr1-at-estruturas-de-dados-e-algoritmos/issues).

<p align="right"><a href="#indice">⬆ voltar ao índice</a></p>
