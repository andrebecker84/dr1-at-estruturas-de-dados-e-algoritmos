"""Exercício 4: HashTableChained com buckets encadeados, rehash pelo fator de carga e o custo medido."""
import random

from apresentacao.terminal import cor, decimal, executar_partes, milhar, ok, tabela, titulo
from dados import SEMENTE, chaves_que_colidem
from estruturas.hashtable import HashTableChained

FRUTAS = (("uva", 3), ("pera", 5), ("kiwi", 2), ("caju", 7), ("figo", 1), ("lima", 4))


def mostrar_buckets(tabela_hash):
    for i in range(tabela_hash.capacidade):
        par, elos = tabela_hash._buckets[i], []
        while par:
            elos.append(f"({par.key!r}, {par.value})")
            par = par.next
        print(f"  {cor('36', f'bucket {i}')}: " + (" → ".join(elos) if elos else cor("2", "vazio")))


def tarefa_1():
    titulo("Exercício 4 · Tarefa 1: put, get, delete e len numa tabela de 8 buckets (sem rehash: limiar 1,0)")
    frutas = HashTableChained(capacidade=8, carga_maxima=1.0)
    for chave, valor in FRUTAS:
        frutas.put(chave, valor)
    mostrar_buckets(frutas)
    print(f"len = {len(frutas)} · get('kiwi') = {frutas.get('kiwi')} · fator de carga α = "
          f"{decimal(frutas.fator_de_carga, 2)}")
    nova = frutas.put("kiwi", 20)
    print(f"put('kiwi', 20) → chave nova? {nova} · get('kiwi') = {frutas.get('kiwi')} · len = {len(frutas)} "
          "(atualizou, sem duplicar)")
    removido = frutas.delete("pera")
    print(f"delete('pera') → {removido} · len = {len(frutas)} · 'pera' in tabela: {'pera' in frutas} · "
          f"get('pera', 0) = {frutas.get('pera', 0)}")
    for nome, operacao in (("get", frutas.get), ("delete", frutas.delete)):
        try:
            operacao("manga")
        except KeyError as erro:
            print(f"{nome}('manga') → KeyError({erro}): chave ausente não é confundida com um valor guardado")
    ok(frutas.verificar() and len(frutas) == 5, "invariantes: cada par no bucket do próprio hash, sem chave repetida, "
                                                  "e len igual à soma dos buckets")


def tarefa_2():
    titulo("Exercício 4 · Tarefa 2: rehash ao passar do limiar α > 0,75 (capacidade inicial 8, chaves 'k0', 'k1', ...)")
    tabela_hash, linhas, todas = HashTableChained(capacidade=8), [], True
    rehashes, movidos = 0, 0
    for i in range(3_000):
        capacidade = tabela_hash.capacidade
        tabela_hash.put(f"k{i}", i)
        if tabela_hash.rehashes > rehashes:
            rehashes = tabela_hash.rehashes
            acessiveis = all(tabela_hash.get(f"k{j}") == j for j in range(i + 1))
            todas = todas and acessiveis and tabela_hash.verificar()
            linhas.append([rehashes, milhar(i + 1), f"{milhar(capacidade)} → {milhar(tabela_hash.capacidade)}",
                           decimal((i + 1) / capacidade, 3), decimal(tabela_hash.fator_de_carga, 3),
                           milhar(tabela_hash.pares_movidos - movidos), "sim" if acessiveis else "não"])
            movidos = tabela_hash.pares_movidos
    tabela(["rehash", "na inserção nº", "capacidade", "α antes", "α depois", "pares movidos", "todas acessíveis"],
           linhas, ">>>>>>>")
    n = len(tabela_hash)
    ok(todas, f"depois de cada um dos {rehashes} rehashes, as chaves já inseridas continuam acessíveis com o valor "
              "certo")
    print(f"{milhar(tabela_hash.pares_movidos)} pares movidos para {milhar(n)} inserções: "
          f"{decimal(tabela_hash.pares_movidos / n, 2)} por inserção, menos que 2 (dobrar a capacidade deixa o "
          "rehash O(1) amortizado)")


def custo_de_busca(limiar, n=25_000):
    gerador = random.Random(SEMENTE)
    chaves = [f"chave-{gerador.getrandbits(40)}" for _ in range(n)]
    tabela_hash = HashTableChained(carga_maxima=limiar)
    for chave in chaves:
        tabela_hash.put(chave, True)
    tabela_hash.metricas.zerar()
    for chave in chaves:
        tabela_hash.get(chave)
    sucesso = tabela_hash.metricas.comparacoes / n
    tabela_hash.metricas.zerar()
    for i in range(n):
        tabela_hash.get(f"ausente-{i}", None)
    fracasso = tabela_hash.metricas.comparacoes / n
    return tabela_hash, sucesso, fracasso


def adversarial(espalhamento, n=2_000):
    tabela_hash = HashTableChained(espalhamento=espalhamento)
    chaves = chaves_que_colidem(n)
    for chave in chaves:
        tabela_hash.put(chave, True)
    insercao = tabela_hash.metricas.comparacoes
    tabela_hash.metricas.zerar()
    for chave in chaves:
        tabela_hash.get(chave)
    return tabela_hash, insercao, tabela_hash.metricas.comparacoes / n


def tarefa_3():
    titulo("Exercício 4 · Tarefa 3: comparações por busca × fator de carga (25.000 chaves aleatórias)")
    linhas = []
    for limiar in (0.25, 0.75, 1.5, 3.0, 6.0):
        tabela_hash, sucesso, fracasso = custo_de_busca(limiar)
        alfa = tabela_hash.fator_de_carga
        linhas.append([decimal(limiar, 2), milhar(tabela_hash.capacidade), decimal(alfa, 2), decimal(sucesso, 2),
                       decimal(1 + alfa / 2, 2), decimal(fracasso, 2), decimal(alfa, 2),
                       max(tabela_hash.comprimentos())])
    tabela(["limiar", "capacidade", "α final", "comp. achou", "teoria 1 + α/2", "comp. não achou", "teoria α",
            "maior bucket"],
           linhas, ">>>>>>>>")
    print("o custo acompanha α, não n: com o limiar fixo, a tabela cresce junto com os dados e a busca fica O(1 + α)")
    print()
    n = 2_000
    titulo(f"Cenário adversarial: {milhar(n)} chaves múltiplas de 2²⁰ (i · 1.048.576)")
    linhas = []
    for espalhamento, descricao in (("modulo", "h mod m (bits baixos)"), ("fibonacci", "Fibonacci (bits altos)")):
        tabela_hash, insercao, busca = adversarial(espalhamento, n)
        comprimentos = tabela_hash.comprimentos()
        usados = sum(1 for c in comprimentos if c)
        linhas.append([descricao, milhar(tabela_hash.capacidade), milhar(usados), milhar(max(comprimentos)),
                       milhar(insercao), decimal(busca, 1)])
    tabela(["índice", "capacidade", "buckets usados", "maior bucket", "comp. nas inserções", "comp. por busca"],
           linhas, "<>>>>>")
    print("com h mod m, toda chave cai no bucket 0 em qualquer capacidade até 2²⁰: o rehash não resolve, a busca vira")
    print("linear, O(n), e inserir n chaves custa n(n−1)/2, O(n²)")
    print("o hashing de Fibonacci multiplica pela constante ⌊2⁶⁴/φ⌋ e usa os bits altos: as mesmas chaves se espalham "
          "e o custo volta a O(1)")
    ok(linhas[0][3] == milhar(n) and int(linhas[1][3]) <= 8, "o ataque concentra as 2.000 chaves num só bucket com "
                                                            "h mod m; com Fibonacci, nenhum bucket passa de 8")


if __name__ == "__main__":
    executar_partes(tarefa_1, tarefa_2, tarefa_3)
