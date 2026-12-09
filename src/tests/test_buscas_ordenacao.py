"""Testes das buscas, ordenações, seleção, QuickSort e QuickSelect (Exercícios 1, 2, 3 e 9).

    cd src && python -m unittest discover -s tests -t . -v
"""
import random
import sys
import unittest
from math import floor, log2

from algoritmos.busca import (PreCondicaoViolada, binary_search, linear_search, linear_search_linked, verificar_amostral,
                              verificar_completa)
from algoritmos.ordenacao import (bubble_sort, insertion_sort, ordenar_por_bst, particionar_lista, quickselect, quicksort,
                                  quicksort_lista, selection_sort)
from algoritmos.selecao import (deduplicate_fast, deduplicate_slow, k_smallest, k_smallest_bst, k_smallest_select,
                                 k_smallest_sort)
from dados import Cenario, vetor
from estruturas.arvore_busca import BinarySearchTree
from estruturas.lista_encadeada import SinglyLinkedList
from estruturas.metricas import Metricas
from verificacao import dedup_referencia, ordenacao_correta

sys.setrecursionlimit(10_000)


def listas_aleatorias(quantidade, semente=7):
    """Listas de 0 a 60 elementos, com poucos ou muitos valores repetidos."""
    gerador = random.Random(semente)
    return [[gerador.randint(0, gerador.choice((1, 3, 20, 1_000))) for _ in range(gerador.randint(0, 60))]
            for _ in range(quantidade)]


class TestBuscas(unittest.TestCase):
    """linear e binária: posição, -1, limite 2⌊log₂n⌋+2 e pré-condição."""

    def test_linear_posicao_e_comparacoes(self):
        self.assertEqual(linear_search([4, 8, 15, 16], 15), (2, 3))
        self.assertEqual(linear_search([4, 8, 15, 16], 9), (-1, 4))
        self.assertEqual(linear_search([], 1), (-1, 0))

    def test_linear_na_lista_encadeada_igual_ao_array(self):
        for lista in listas_aleatorias(300):
            for alvo in (lista[:1] or [0]) + [-1]:
                pos, comparacoes = linear_search(lista, alvo)
                self.assertEqual(linear_search_linked(SinglyLinkedList(lista), alvo)[:2], (pos, comparacoes))

    def test_binaria_acha_todos_e_respeita_o_limite(self):
        for n in (1, 2, 3, 10, 1_000, 4_097):
            arr = vetor(n, Cenario.ORDENADO)
            limite = 2 * floor(log2(n)) + 2
            for i, valor in enumerate(arr):
                pos, comparacoes = binary_search(arr, valor, verificacao=None)
                self.assertEqual(pos, i)
                self.assertLessEqual(comparacoes, limite)
            self.assertEqual(binary_search(arr, 1, verificacao=None)[0], -1)

    def test_binaria_vazia(self):
        self.assertEqual(binary_search([], 5)[0], -1)

    def test_precondicao(self):
        with self.assertRaises(PreCondicaoViolada):
            binary_search([5, 3, 1], 3)
        with self.assertRaises(PreCondicaoViolada):
            binary_search([1, 2, 4, 3], 3, verificacao="completa")
        self.assertTrue(verificar_completa(vetor(500, Cenario.ORDENADO))[0])
        self.assertTrue(verificar_amostral(vetor(500, Cenario.ORDENADO))[0])
        self.assertFalse(verificar_amostral(vetor(500, Cenario.REVERSO))[0])


class TestOrdenacoesQuadraticas(unittest.TestCase):
    """bubble, selection, insertion e BST iguais ao sorted(); contagens do pior caso."""

    def test_igual_ao_sorted(self):
        for lista in listas_aleatorias(400):
            for ordenar in (bubble_sort, selection_sort, insertion_sort):
                saida, _ = ordenar(lista)
                self.assertEqual(saida, sorted(lista))
            self.assertEqual(ordenar_por_bst(lista)[0], sorted(lista))

    def test_entrada_intacta(self):
        lista = [3, 1, 2]
        for ordenar in (bubble_sort, selection_sort, insertion_sort, quicksort):
            ordenar(lista)
            self.assertEqual(lista, [3, 1, 2])

    def test_contagens_do_pior_caso(self):
        n = 50
        reverso = vetor(n, Cenario.REVERSO)
        self.assertEqual(bubble_sort(reverso)[1].comparacoes, n * (n - 1) // 2)
        self.assertEqual(selection_sort(reverso)[1].copias, 3 * (n // 2))
        self.assertEqual(insertion_sort(reverso)[1].copias, n * (n - 1) // 2 + 2 * (n - 1))
        self.assertEqual(insertion_sort(vetor(n, Cenario.ORDENADO))[1].comparacoes, n - 1)


class TestSelecao(unittest.TestCase):
    """dedup lenta = rápida = dict.fromkeys; k menores nas três versões; k inválido."""

    def test_dedup_lenta_e_rapida_iguais(self):
        for lista in listas_aleatorias(400) + [[], ["b", "a", "b"], [(1, 2), (1, 2), (2, 1)]]:
            self.assertEqual(deduplicate_slow(lista)[0], dedup_referencia(lista))
            self.assertEqual(deduplicate_fast(lista)[0], dedup_referencia(lista))

    def test_k_menores_tres_versoes(self):
        for lista in listas_aleatorias(200):
            for k in {0, len(lista) // 2, len(lista)}:
                esperado = sorted(lista)[:k]
                self.assertEqual(k_smallest_sort(lista, k)[0], esperado)
                self.assertEqual(sorted(k_smallest_select(lista, k)[0]), esperado)     # sem ordem entre si
                self.assertEqual(k_smallest(lista, k, "A")[0], esperado)
                self.assertEqual(sorted(k_smallest(lista, k)[0]), esperado)
                arvore = BinarySearchTree(lista)
                self.assertEqual(k_smallest_bst(arvore.root, k)[0], esperado)

    def test_k_invalido(self):
        for k in (-1, 4, 1.5):
            with self.assertRaises(ValueError):
                k_smallest_select([1, 2, 3], k)
        with self.assertRaises(ValueError):
            k_smallest([1, 2, 3], 1, "C")


class TestQuickSortQuickSelect(unittest.TestCase):
    """quicksort com 4 shorts e 2 pivôs, quickselect = sorted()[k], partição estável."""

    def test_quicksort_todas_as_variantes(self):
        for lista in listas_aleatorias(500):
            for short in (1, 8, 16, 32):
                for pivo in ("ultimo", "mediana3"):
                    self.assertEqual(quicksort(lista, short, pivo)[0], sorted(lista))

    def test_mediana_de_tres_evita_o_pior_caso(self):
        n = 2_000
        for cenario in Cenario:
            _, metricas = quicksort(vetor(n, cenario), pivo="mediana3")
            self.assertLess(metricas.profundidade, 4 * log2(n))
        self.assertEqual(quicksort(vetor(n, Cenario.ORDENADO))[1].profundidade, n)

    def test_quickselect_igual_ao_indice_ordenado(self):
        for lista in listas_aleatorias(400):
            if lista:
                ordenada = sorted(lista)
                for goal_index in {0, len(lista) // 2, len(lista) - 1}:
                    for pivo in ("ultimo", "mediana3"):
                        self.assertEqual(quickselect(lista, goal_index, pivo)[0], ordenada[goal_index])

    def test_quickselect_indice_invalido(self):
        for goal_index in (-1, 3, True, "0"):
            with self.assertRaises(IndexError):
                quickselect([1, 2, 3], goal_index)

    def test_particao_da_lista_estavel_e_sem_copias(self):
        pares = [(v, i) for i, v in enumerate([5, 3, 8, 5, 1, 5, 9, 3])]
        lista = SinglyLinkedList(Rotulado(v, i) for v, i in pares)
        metricas = Metricas()
        menores, iguais, maiores = particionar_lista(lista, 5, metricas)
        self.assertEqual([x.i for x in menores], [1, 4, 7])
        self.assertEqual([x.i for x in iguais], [0, 3, 5])
        self.assertEqual([x.i for x in maiores], [2, 6])
        self.assertEqual((metricas.copias, len(lista)), (0, 0))
        self.assertTrue(all(parte.verificar() for parte in (menores, iguais, maiores)))

    def test_quicksort_lista(self):
        for lista in listas_aleatorias(300):
            ordenada = quicksort_lista(SinglyLinkedList(lista))
            self.assertTrue(ordenacao_correta(lista, list(ordenada)) and ordenada.verificar())


class Rotulado:
    """Valor que compara só pelo número, para conferir a estabilidade pela posição original i."""
    __slots__ = ("v", "i")

    def __init__(self, v, i):
        self.v, self.i = v, i

    def __lt__(self, outro):
        return self.v < (outro.v if isinstance(outro, Rotulado) else outro)

    def __eq__(self, outro):
        return self.v == (outro.v if isinstance(outro, Rotulado) else outro)


if __name__ == "__main__":
    unittest.main()
