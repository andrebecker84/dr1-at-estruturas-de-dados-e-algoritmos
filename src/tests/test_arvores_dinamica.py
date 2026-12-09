"""Testes da BST, da árvore de diretórios e da programação dinâmica (Exercícios 2, 3, 7 e 8).

    cd src && python -m unittest discover -s tests -t . -v
"""
import random
import unittest

from algoritmos.dinamica import (INFINITO, arvore_de_subproblemas, buscar_estado, contar_nos, edicao_memo, edicao_pura,
                                 guloso, indexar_estados, min_coins, min_coins_memo, moedas_usadas)
from dados import ESTRUTURA_DIRETORIOS, MOEDAS, arvore_sintetica
from estruturas.arvore_busca import BinarySearchTree
from estruturas.arvore_diretorios import (ARQUIVO, DIRETORIO, CaminhoInexistente, CaminhoInvalido, CaminhoJaExiste,
                                          DiretorioNaoVazio, NaoEDiretorio, PathStackEncadeada, PathStackLista, montar,
                                          walk, walk_com_pilha)
from estruturas.metricas import Metricas
from verificacao import levenshtein_iterativo, troco_forca_bruta


class TestBST(unittest.TestCase):
    """insert/delete contra lista ordenada, altura, degeneração e chave customizada."""

    def test_insere_remove_contra_lista_ordenada(self):
        gerador, arvore, referencia = random.Random(4), BinarySearchTree(), []
        for _ in range(4_000):
            valor = gerador.randrange(300)
            if gerador.random() < 0.6:
                arvore.insert(valor)
                referencia.append(valor)
            else:
                self.assertEqual(arvore.delete(valor), valor in referencia)
                if valor in referencia:
                    referencia.remove(valor)
        self.assertEqual(arvore.keys(), sorted(referencia))
        self.assertEqual(len(arvore), len(referencia))
        self.assertTrue(arvore.verificar())

    def test_busca_e_altura(self):
        arvore = BinarySearchTree([50, 30, 70, 20, 40, 60, 80])
        self.assertEqual(arvore.height(), 2)
        self.assertIsNone(arvore.search(65))
        self.assertEqual(arvore.search(60).key, 60)
        degenerada = BinarySearchTree(range(500))
        self.assertEqual(degenerada.height(), 499)
        self.assertEqual([len(nivel) for nivel in degenerada.por_nivel()][:3], [1, 1, 1])

    def test_estrategia_de_chave(self):
        arvore = BinarySearchTree(["B10", "B9", "A2"], chave=lambda c: (c[0], int(c[1:])))
        self.assertEqual(arvore.keys(), ["A2", "B9", "B10"])


class TestDiretorios(unittest.TestCase):
    """walk em pré-ordem, validações de caminho, política de delete e path stacks."""

    def test_walk_pre_ordem_um_caminho_por_no(self):
        arvore = montar(ESTRUTURA_DIRETORIOS)
        caminhos = walk(arvore.raiz)
        self.assertEqual(caminhos[0], "/")
        self.assertEqual(len(caminhos), len(arvore))
        self.assertEqual(len(set(caminhos)), len(caminhos))
        indice = {caminho: i for i, caminho in enumerate(caminhos)}
        self.assertTrue(all(indice[c.rsplit("/", 1)[0] or "/"] < indice[c] for c in caminhos[1:]))

    def test_validacoes(self):
        arvore = montar(ESTRUTURA_DIRETORIOS)
        casos = [(CaminhoInvalido, "docs/x"), (CaminhoInvalido, "/a//b"), (CaminhoInvalido, "/a/../b"),
                 (CaminhoJaExiste, "/docs"), (NaoEDiretorio, "/README.md/x"), (CaminhoInexistente, "/nada/x")]
        for erro, caminho in casos:
            with self.assertRaises(erro):
                arvore.insert(caminho, ARQUIVO)
        with self.assertRaises(ValueError):
            arvore.insert("/novo", "link")
        self.assertTrue(arvore.verificar())

    def test_politica_de_remocao(self):
        arvore = montar(ESTRUTURA_DIRETORIOS)
        total = len(arvore)
        with self.assertRaises(DiretorioNaoVazio):
            arvore.delete("/src")
        removidos = arvore.delete("/src", recursivo=True)
        self.assertEqual(len(arvore), total - removidos)
        self.assertIsNone(arvore.search("/src/main.py"))
        with self.assertRaises(CaminhoInvalido):
            arvore.delete("/")
        arvore.insert("/vazio", DIRETORIO)
        self.assertEqual(arvore.delete("/vazio"), 1)
        self.assertTrue(arvore.verificar())

    def test_pilhas_de_caminho_iguais_ao_walk(self):
        raiz = montar(arvore_sintetica(4, 3)).raiz
        esperado = walk(raiz)
        for classe in (PathStackEncadeada, PathStackLista):
            self.assertEqual(walk_com_pilha(raiz, classe()), esperado)


class TestProgramacaoDinamica(unittest.TestCase):
    """memo = pura = força bruta, chamadas lineares, árvore de estados e Levenshtein."""

    def test_memo_igual_a_pura_e_a_forca_bruta(self):
        for coins in (MOEDAS, (2, 5), (3, 7, 11), (1,), (5, 10)):
            for amount in range(0, 23):
                esperado = troco_forca_bruta(amount, coins)
                self.assertEqual(min_coins(amount, coins), esperado)
                self.assertEqual(min_coins_memo(amount, coins), esperado)
                solucao = moedas_usadas(amount, coins)
                self.assertEqual(INFINITO if solucao is None else len(solucao), esperado)

    def test_chamadas_com_memo_lineares(self):
        for amount in (10, 100, 500):
            metricas = Metricas()
            min_coins_memo(amount, MOEDAS, metricas)
            self.assertLessEqual(metricas.chamadas, 1 + amount * len(MOEDAS))

    def test_subproblemas_distintos_e_guloso(self):
        vistos = set()
        min_coins(15, MOEDAS, ao_visitar=vistos.add)
        self.assertEqual(vistos, set(range(16)))
        self.assertEqual((len(guloso(6, MOEDAS)), min_coins(6, MOEDAS)), (3, 2))

    def test_entradas_invalidas(self):
        for amount, coins in ((-1, MOEDAS), (2.5, MOEDAS), (5, ()), (5, (0, 1)), (5, (1, -2))):
            with self.assertRaises(ValueError):
                min_coins_memo(amount, coins)

    def test_arvore_de_subproblemas_e_busca(self):
        raiz = arvore_de_subproblemas(6, MOEDAS)
        self.assertEqual((raiz.resultado, contar_nos(raiz)), (2, 14))
        self.assertEqual(contar_nos(arvore_de_subproblemas(6, MOEDAS, memoizar=False)), 24)
        no, caminho = buscar_estado(raiz, 2)
        self.assertEqual((no.estado, caminho[0], caminho[-1]), (2, 6, 2))
        metricas = Metricas()
        self.assertEqual(buscar_estado(raiz, 99, metricas), (None, []))
        self.assertEqual(metricas.comparacoes, 14)
        self.assertIs(indexar_estados(raiz).get(2), no)

    def test_distancia_de_edicao(self):
        gerador = random.Random(9)
        for _ in range(200):
            a = "".join(gerador.choice("abc") for _ in range(gerador.randint(0, 7)))
            b = "".join(gerador.choice("abc") for _ in range(gerador.randint(0, 7)))
            esperado = levenshtein_iterativo(a, b)
            self.assertEqual(edicao_memo(a, b), esperado)
            if len(a) + len(b) <= 9:
                self.assertEqual(edicao_pura(a, b), esperado)


if __name__ == "__main__":
    unittest.main()
