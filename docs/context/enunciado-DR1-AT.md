<sub>[⬅ README](../../README.md) · [Notebook](../../andre_becker_DR1_AT.ipynb) · [Relatório](../RELATORIO_AT.md) · [Rubrica](rubrica-DR1-AT.md)</sub>

# 📄 Enunciado · DR1-AT (Assessment)

| | |
|---|---|
| **Disciplina** | Velocidade e Qualidade com Estruturas de Dados e Algoritmos |
| **Trimestre** | 26E4 |
| **Professor** | Ian Monteiro Nunes |
| **Bloco** | Ciência da Computação |
| **Turma** | GRLENGR2C2-N2-L1 |
| **Instituição** | Instituto Infnet |

> Texto do enunciado, na íntegra, como foi entregue pela disciplina. Onde cada exercício é atendido:
> [notebook](../../andre_becker_DR1_AT.ipynb) e [relatório](../RELATORIO_AT.md).

---

## Exercício 1 · Busca em estruturas lineares e impacto de organização

**Introdução**

Em sistemas reais, a diferença entre uma busca linear e uma busca logarítmica costuma determinar se uma funcionalidade é utilizável ou não sob carga. Desenvolvedores avançados precisam traduzir requisitos de produto em decisões de engenharia, escolhendo estruturas e algoritmos que entreguem previsibilidade de tempo. Neste exercício, você implementará buscas clássicas e conectará o desempenho à organização dos dados, medindo custos e descrevendo a complexidade em Big O com base em contagens observáveis. Além disso, você fará a ponte entre arrays e estruturas baseadas em nós, evidenciando como a mesma operação pode ter custos radicalmente distintos em listas encadeadas. O objetivo é que você demonstre domínio de implementação, instrumentação e análise, evitando explicações genéricas e fundamentando conclusões em evidências produzidas no notebook.

**Tarefa**

1. Implemente `linear_search(arr, target)` e `binary_search(sorted_arr, target)` retornando a posição encontrada ou -1.
   1. Instrumente ambas para contar comparações de chaves e retorne também esse contador;
   2. Crie um gerador de vetores de tamanho n em três cenários: ordenado, reverso, aleatório;
   3. Execute para n em pelo menos 5 escalas (por exemplo, 10^2 a 10^6) e registre as contagens.
2. Para o caso de `binary_search`, implemente uma etapa explícita de verificação de pré-condição (array ordenado) e defina o comportamento quando a pré-condição falhar.
   1. Proponha uma estratégia de "falha rápida" com custo menor do que ordenar todo o vetor;
   2. Justifique a estratégia em termos de Big O e em termos de risco de falso positivo.
3. Implemente uma `SinglyLinkedList` mínima (nó com value e next) e reescreva a busca linear para operar sobre essa lista.
   1. Compare as contagens com a busca linear em array para os mesmos dados e explique a diferença prática.

## Exercício 2 · Ordenações quadráticas com instrumentação e diagnóstico

**Introdução**

Ordenar dados é uma operação central em engenharia de software, porém o ponto crítico não é "saber ordenar", e sim reconhecer quando uma implementação é inadequada para o volume e o padrão de entrada. Algoritmos como Bubble Sort, Selection Sort e Insertion Sort têm complexidades conhecidas, mas um engenheiro precisa conseguir demonstrar esse custo com medições internas do algoritmo, como número de cópias e comparações. Neste exercício, você implementará essas ordenações com instrumentação rigorosa, testará em diferentes distribuições e produzirá uma análise que conecte comportamento observado e Big O. Ao final, você integrará a ordenação com uma estrutura em árvore para validar invariantes de ordenação por meio de travessias, reforçando o vínculo entre arrays e estruturas dinâmicas.

**Tarefa**

1. Implemente `bubble_sort`, `selection_sort` e `insertion_sort` sobre listas Python, retornando também:
   1. número de comparações de chaves;
   2. número de cópias (considere uma troca como 3 cópias).
2. Projete um experimento reprodutível com pelo menos quatro padrões de entrada: ordenado, reverso, quase ordenado, aleatório.
   1. Para cada padrão, execute com ao menos 4 tamanhos crescentes e registre comparações e cópias;
   2. Identifique qual algoritmo se beneficia mais do caso "quase ordenado" e explique por que isso ocorre.
3. Construa uma `BinarySearchTree` (BST) de inteiros e use-a para validar ordenação.
   1. Insira todos os elementos do array original na BST, faça uma travessia in-order e verifique que o resultado é ordenado;
   2. Compare o custo total de ordenação por BST (inserções + in-order) com Insertion Sort, usando Big O e evidências do seu experimento.

## Exercício 3 · Otimização orientada a Big O com requisitos de desempenho

**Introdução**

Otimizar não é "tornar mais rápido" de forma vaga, é reduzir o custo assintótico e os fatores dominantes sob restrições explícitas. Em ambientes profissionais, você receberá um código funcional que falha em escala, e sua responsabilidade será redesenhá-lo com base em análise e instrumentação. Neste exercício, você partirá de uma solução deliberadamente ineficiente para deduplicação e seleção de estatísticas, reescrevendo-a para reduzir complexidade e justificar tecnicamente cada decisão. O exercício exige que você demonstre capacidade de reconhecer gargalos, propor estruturas adequadas e validar corretude com testes. Para consolidar a integração com estruturas dinâmicas, você deverá suportar uma variante em árvore, comparando a eficiência de operações e evidenciando trade-offs de implementação.

**Tarefa**

1. Implemente `deduplicate_slow(arr)` com abordagem ingênua O(n^2) e depois implemente `deduplicate_fast(arr)` com O(n).
   1. Em `deduplicate_fast`, você deve preservar ordem relativa dos primeiros aparecimentos;
   2. Instrumente ambas para contar comparações e escreva testes que provem equivalência de saída.
2. Implemente `k_smallest(arr, k)` de duas formas:
   1. versão A: ordena todo o array e pega os k primeiros;
   2. versão B: usa QuickSelect para encontrar o k-ésimo e particionar sem ordenar totalmente;
   3. Compare as duas em termos de Big O e em contagens de operações para diferentes tamanhos e valores de k.
3. Integre uma variante em árvore:
   1. Insira os valores em uma BST e implemente `k_smallest_bst(root, k)` por travessia controlada;
   2. Meça a eficiência esperada e discuta o pior caso, incluindo quando a BST degrada para lista encadeada.

## Exercício 4 · Hashtable com colisões e encadeamento por lista

**Introdução**

Hashtables são a base de índices, caches, memoization e inúmeras estruturas de alto desempenho. O ponto de maturidade técnica é entender que "O(1)" é uma promessa condicional, e que colisões, fator de carga e estratégia de resolução determinam o desempenho real. Neste exercício, você implementará uma hashtable do zero, com hashing, redimensionamento e tratamento explícito de colisões. A exigência é que a colisão seja resolvida por encadeamento, usando uma lista encadeada por bucket, o que conecta diretamente estruturas baseadas em nós com acesso eficiente. Você também deverá fornecer uma análise de complexidade dependente do fator de carga e demonstrar, com testes, que a estrutura mantém corretude após rehash. A qualidade da entrega será avaliada pela precisão da implementação e pela clareza das evidências.

**Tarefa**

1. Implemente `HashTableChained` com métodos `put(key, value)`, `get(key)`, `delete(key)` e `__len__()`.
   1. Cada bucket deve ser uma lista encadeada de pares (key, value);
   2. Implemente atualização de valor para chave existente sem inserir duplicata.
2. Implemente redimensionamento automático baseado em fator de carga.
   1. Defina um limiar e faça rehash para uma capacidade maior;
   2. Demonstre por teste que todas as chaves permanecem acessíveis após o rehash.
3. Instrumente e avalie desempenho.
   1. Conte comparações dentro dos buckets e relacione o custo esperado com o fator de carga;
   2. Construa um cenário adversarial com chaves que colidem e discuta o impacto em Big O.

## Exercício 5 · Pilha e fila com invariantes e integração com árvore de expressão

**Introdução**

Pilhas e filas aparecem em parsing, execução de tarefas, sistemas de mensagens e avaliação de expressões. O domínio esperado aqui vai além de "usar list como stack": você deve construir estruturas com invariantes claros, tratamento de underflow e overflow e testes que evidenciem comportamento. Neste exercício, você implementará Stack e Queue com capacidade configurável e erros explícitos, e em seguida aplicará as estruturas em um problema clássico de engenharia: construir e avaliar uma árvore binária de expressão a partir de uma entrada em notação pós-fixa. Essa etapa força a integração entre estruturas lineares e árvores, e exige que você trate casos inválidos de forma robusta. A análise final deve indicar custos de tempo e espaço, incluindo custo de travessias na árvore.

**Tarefa**

1. Implemente Stack e Queue baseadas em array com capacidade fixa.
   1. Levante exceções específicas ao tentar push em stack cheia ou pop em stack vazia;
   2. Repita para enqueue e dequeue na fila, suportando wraparound.
2. Construa uma árvore binária de expressão a partir de uma string em pós-fixa.
   1. Use uma Stack para montar a árvore, onde operandos geram nós e operadores combinam subárvores;
   2. Detecte e trate entradas inválidas (operadores sem operandos suficientes ou sobras ao final).
3. Avalie a expressão e compare abordagens.
   1. Implemente avaliação por travessia pós-ordem recursiva e por avaliação iterativa com stack.
   2. Discuta complexidade e riscos (profundidade de recursão, custo de memória).

## Exercício 6 · Simulador de eventos com múltiplas filas e índice em árvore

**Introdução**

Sistemas orientados a eventos exigem estruturas que mantenham ordem temporal, suportem inserções e remoções eficientes e preservem rastreabilidade. Filas são essenciais para simular fluxo de atendimento, mas, quando há múltiplas filas e necessidade de auditoria, você precisa também de um índice eficiente para buscar eventos e extrair estatísticas. Neste exercício, você construirá um simulador de checkout baseado em uma string de eventos, com quatro filas independentes, tratamento de overflow e underflow, e logging detalhado. Em seguida, você indexará eventos por identificador em uma BST para permitir buscas rápidas e extração ordenada por chave. A entrega deve demonstrar precisão na simulação e qualidade na modelagem das estruturas, além de análise de custo por operação sob diferentes padrões de entrada.

**Tarefa**

1. Implemente o simulador com quatro filas A, B, C e D.
   1. Eventos minúsculos indicam chegada em uma fila, eventos maiúsculos indicam saída dessa fila;
   2. Qualquer caractere não alfabético deve disparar um snapshot do estado atual de todas as filas.
2. Modele cada cliente com um identificador sequencial por fila e registre logs de operações.
   1. Em overflow e underflow, registre erro com contexto, mas mantenha a simulação.
3. Indexe os clientes atendidos em uma BST.
   1. Use a chave como o identificador completo (por exemplo, "B17") e armazene metadados (ordem de atendimento, fila, timestamp lógico);
   2. Implemente busca e listagem ordenada (in-order) e explique o custo de cada operação em Big O.

## Exercício 7 · Recursão para navegação e representação em árvore de diretórios

**Introdução**

Recursão é uma técnica inevitável ao lidar com estruturas hierárquicas, como diretórios, ASTs e árvores de decisão. O desafio prático é escrever código correto, evitar explosão de custo, tratar casos extremos e conseguir analisar a complexidade em função da estrutura do problema. Neste exercício, você implementará uma navegação recursiva sobre uma representação de diretórios em memória, sem depender do sistema de arquivos real, para manter reprodutibilidade do notebook. Você também criará uma árvore explícita de diretórios e arquivos, com operações de busca, inserção e deleção, além de uma listagem em profundidade. Para consolidar integração com estruturas lineares, você deverá manter o caminho atual em uma lista encadeada, evidenciando como escolhas estruturais impactam o custo total.

**Tarefa**

1. Defina uma estrutura de dados em memória que represente diretórios e arquivos (nós com nome, tipo, filhos).
   1. Implemente `walk(root)` recursivo que retorna uma lista de caminhos completos em pré-ordem.
2. Construa uma `DirectoryTree` com operações:
   1. `insert(path, node_type)`, `search(path)`, `delete(path)` com validações de consistência;
   2. Garanta que delete trate corretamente nós internos com filhos, definindo e documentando a política adotada.
3. Mantenha o caminho atual durante a travessia usando lista encadeada.
   1. Implemente push e pop do "path stack" como lista encadeada e compare com uso de lista Python em termos de operações fundamentais.

## Exercício 8 · Programação dinâmica e memoization com hashtable e árvore de subproblemas

**Introdução**

Programação dinâmica é uma resposta de engenharia para recursos que repetem subproblemas e explodem em tempo. Em projetos reais, você frequentemente começa com uma solução recursiva correta e, ao identificar repetição, aplica memoization para reduzir complexidade. Neste exercício, você implementará um problema clássico com forte sobreposição de subproblemas, instrumentará chamadas recursivas, e em seguida aplicará memoization usando uma hashtable implementada por você. O objetivo é demonstrar redução quantitativa de custo e a capacidade de justificar a complexidade resultante. Para integrar estruturas hierárquicas, você também construirá uma árvore explícita de dependência de subproblemas em uma execução, permitindo visualizar e validar a estrutura recursiva. A entrega deve ser técnica, baseada em evidências, e robusta para diferentes entradas.

**Tarefa**

1. Implemente uma solução recursiva para um problema de otimização, como `knapsack(weights, capacity)` ou `min_coins(amount, coins)`.
   1. Conte o número de chamadas recursivas e o número de subproblemas distintos.
2. Aplique memoization usando sua estrutura `HashTableChained` ou equivalente.
   1. Mostre a redução de chamadas recursivas e discuta a mudança de complexidade em Big O;
   2. Garanta que a chave do memo seja bem definida (estado mínimo suficiente).
3. Construa uma árvore de subproblemas visitados em uma execução.
   1. Cada nó deve representar um estado, com filhos representando transições recursivas;
   2. Implemente uma busca na árvore por um estado específico e discuta o custo dessa operação.

## Exercício 9 · QuickSort e QuickSelect com contagem de operações e variante em lista encadeada

**Introdução**

QuickSort e QuickSelect são algoritmos que aparecem em bibliotecas e sistemas de alto desempenho, mas o domínio esperado aqui é entender como decisões de partição e casos de entrada impactam o custo real. Um engenheiro deve ser capaz de quantificar cópias e comparações, reconhecer piores casos e aplicar estratégias para reduzir custo médio. Neste exercício, você implementará QuickSort com instrumentação e uma estratégia de "subarray curto" que troca para Insertion Sort, além de QuickSelect para seleção sem ordenação total. Você também implementará uma variante de partição que opera sobre lista encadeada, para expor as consequências de trabalhar sem acesso aleatório. Ao final, você deve produzir uma análise comparativa consistente, conectando resultados de instrumentação e complexidade assintótica.

**Tarefa**

1. Implemente `quicksort(arr, short)` com contagem de cópias e comparações.
   1. Use Insertion Sort para subarrays com tamanho menor ou igual a short;
   2. Execute em quatro padrões de entrada e compare resultados para pelo menos três valores de short.
2. Implemente `quickselect(arr, goal_index)` retornando o elemento que ocuparia goal_index se o array fosse ordenado.
   1. Retorne também cópias e comparações e compare com ordenar todo o array.
3. Variante em lista encadeada:
   1. Implemente uma partição em `SinglyLinkedList` que separe nós menores, iguais e maiores que um pivô, preservando estabilidade quando possível;
   2. Discuta por que o custo de partição muda sem acesso por índice e relacione com Big O.

## Exercício 10 · Lista encadeada com operações completas e análise de eficiência

**Introdução**

Listas encadeadas não são apenas "uma lista alternativa", elas são uma escolha de engenharia quando inserções e remoções locais precisam ser eficientes, ou quando a estrutura deve crescer dinamicamente sem realocações. Entretanto, o preço é pago em busca, acesso por índice e overhead de memória. Neste exercício, você implementará uma lista encadeada do zero com um conjunto completo de operações, incluindo inserção e remoção em diferentes posições, busca e travessia segura. A exigência de qualidade inclui tratamento de casos de borda, testes consistentes e uma análise de custo por operação em termos de Big O. Você também deverá justificar uma decisão de design, como manter ponteiro para cauda ou não, e demonstrar o impacto dessa decisão com medições simples.

**Tarefa**

1. Implemente `SinglyLinkedList` com:
   1. `insert_first`, `insert_last`, `search(value)`, `delete(value)`, `__len__`, `__str__`
2. Adicione suporte a operações por posição:
   1. `insert_at(index, value)` e `delete_at(index)` com validações e mensagens de erro claras.
3. Análise e evidências:
   1. Para cada operação, registre o custo esperado em Big O e demonstre ao menos um experimento que evidencie o custo de busca linear;
   2. Justifique tecnicamente a presença ou ausência de ponteiro para cauda e o impacto em `insert_last`.

## Exercício 11 · Lista duplamente encadeada e Deque com especificação rigorosa

**Introdução**

Deques são fundamentais em arquiteturas de processamento, buffers e algoritmos que exigem inserção e remoção em ambas as extremidades. A implementação eficiente de um deque geralmente exige uma lista duplamente encadeada, com manutenção cuidadosa de ponteiros e invariantes, pois pequenos erros levam a corrupção estrutural difícil de diagnosticar. Neste exercício, você implementará uma lista duplamente encadeada e construirá um Deque sobre ela, garantindo operações O(1) em ambas as pontas. A entrega deve incluir testes que validem invariantes após sequências longas de operações, além de uma análise objetiva de eficiência. Como requisito de qualidade, você deve documentar decisões de projeto, como tratamento de deque vazio e gerenciamento de nós, e demonstrar por evidências que sua implementação é robusta.

**Tarefa**

1. Implemente `DoublyLinkedList` com nós que tenham prev e next.
   1. Inclua `insert_first`, `insert_last`, `delete_first`, `delete_last`, `is_empty`.
2. Implemente `Deque` sobre a lista duplamente encadeada.
   1. Métodos obrigatórios: `insert_left`, `insert_right`, `remove_left`, `remove_right`, `peek_left`, `peek_right`.
3. Testes e invariantes:
   1. Escreva uma bateria de testes com sequências que alternem inserções e remoções nas duas pontas;
   2. Verifique invariantes estruturais (ponteiros consistentes, tamanho correto) após cada sequência e descreva a complexidade por operação.

## Exercício 12 · Motor de indexação e consulta com estruturas combinadas e otimização

**Introdução**

Este exercício consolida competências de engenharia de algoritmos e estruturas de dados em um cenário realista: construir um motor de indexação e consulta para documentos textuais. Em sistemas profissionais, mecanismos desse tipo fundamentam busca interna, observabilidade, auditoria e análise de logs.

O desafio não é apenas "funcionar", mas entregar desempenho consistente, operar com estruturas adequadas e justificar tecnicamente as escolhas. Você deverá implementar uma cadeia completa: tokenização, indexação invertida, execução de consultas com operadores e ranqueamento, além de instrumentação e análise de complexidade.

O exercício exige integração obrigatória de hashtable, pilha, fila, recursão, programação dinâmica, ordenação eficiente, lista encadeada e árvore. A avaliação considerará corretude, qualidade de testes, documentação técnica e rigor na análise de custos, incluindo identificação de gargalos e otimizações.

**Tarefa**

1. Indexação invertida com estruturas obrigatórias:
   1. Receba uma lista de documentos (strings) definida no notebook e tokenize em termos normalizados;
   2. Construa um índice invertido em uma `HashTableChained` onde cada termo aponta para uma lista encadeada de ocorrências (doc_id, posições);
   3. Mantenha uma BST de termos para permitir listagem ordenada e busca binária em árvore por termo.
2. Consultas booleanas e execução:
   1. Implemente parsing de consultas com parênteses e operadores AND, OR, NOT usando uma Stack para conversão infixa para pós-fixa e avaliação;
   2. Execute a consulta retornando o conjunto de doc_ids correspondentes, usando operações eficientes sobre listas ordenadas quando aplicável;
   3. Use uma Queue para percorrer em largura a BST e gerar um relatório de diagnóstico (níveis, balanceamento aproximado, termos por nível).
3. Ranqueamento, otimização e programação dinâmica:
   1. Para os doc_ids retornados, compute uma pontuação simples baseada em frequência e posição, e ordene os resultados usando QuickSort instrumentado;
   2. Implemente um componente de sugestão de termo para consultas com termos ausentes, usando programação dinâmica (por exemplo, distância de edição com memoization em hashtable);
   3. Produza uma análise completa: identifique o custo assintótico de indexação, de consulta, de ranqueamento e do módulo de sugestão, e proponha duas otimizações concretas com justificativa baseada em Big O e em evidências do seu notebook.

---

## Evidências e formato de entrega

**Evidências**

1. Os screenshots devem ser tratados como evidência objetiva de execução, mas não como o produto principal do TP. O foco da avaliação deve estar:
   1. Nos arquivos de código e textos produzidos;
   2. Na organização das informações apresentadas;
   3. Na coerência entre implementação, resultados e análise em Big O;
   4. Na capacidade demonstrada pelo aluno ao explicar sua própria execução no vídeo.
2. O PDF final deve permitir ao professor verificar rapidamente:
   1. Que os algoritmos foram implementados conforme solicitado;
   2. Que as execuções correspondem às tarefas propostas;
   3. Que os resultados registrados são coerentes;
   4. Que o fluxo lógico do TP foi seguido corretamente.
3. O vídeo deve complementar esse material, permitindo confirmar o domínio prático real do aluno sobre a competência avaliada neste TP, funcionando como elemento de validação técnica adicional.

**Entrega**

Ao finalizar todos os exercícios, entregue dois itens:

* PDF de evidências
  * Reúna, em um único PDF, os screenshots das execuções e os trechos necessários para demonstrar resultados.
  * O PDF deve estar organizado por exercício (1 a 12), com títulos visíveis e uma sequência que reflita o fluxo lógico do notebook.
  * Em cada exercício, inclua evidências mínimas que permitam verificar: implementação, execução, saída e registros usados na análise.
* Vídeo de validação técnica
  * Grave um vídeo curto (5 a 8 minutos) apresentando sua solução;
  * O vídeo deve mostrar, de forma objetiva, que você domina o que foi implementado e consegue explicar o porquê das escolhas.

**Regras de formatação**

1. Nomeie os arquivos exatamente assim: `nome_sobrenome_DR1_AT.pdf` e `nome_sobrenome_DR1_AT.mp4` (ou link, se a plataforma exigir hospedagem externa).
2. O vídeo deve cobrir obrigatoriamente um exemplo de instrumentação (comparações/cópias/chamadas) e como isso sustenta sua análise;
3. Um caso de borda tratado (erro, overflow/underflow, input inválido, degradação de BST, colisões etc.);
4. Uma justificativa técnica de otimização (o que você mudou e por quê).

**Orientações para a defesa em vídeo**

1. Utilize uma ferramenta adequada: é preciso que apareça a tela com o trabalho e a imagem da webcam (Loom, OBS ou outra).
2. Escolha um local calmo, sem ruídos ou distrações.
3. Webcam ligada, com boa iluminação e enquadramento centralizado.
4. Revise o vídeo: assista à gravação para verificar vídeo e áudio.
5. Salve o vídeo no Google Drive de aluno Infnet.
6. Altere as permissões de acesso para "qualquer pessoa com o link" e envie o link conforme as instruções da atividade.

**Checklist de verificação rápida**

* Cada exercício tem código, execução e saída coerentes
* As contagens/medições batem com a análise Big O declarada
* Estruturas exigidas (hashtable, pilha, fila, lista encadeada, árvore) foram realmente implementadas e usadas
* O PDF está navegável e organizado por exercício
* O vídeo prova domínio prático e não apenas "mostra telas"

Assim que terminar, salve o trabalho em PDF nomeando o arquivo conforme a regra `nome_sobrenome_DR1_AT.PDF` e poste como resposta a este AT.
