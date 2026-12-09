"""Testes da lista simplesmente encadeada, da lista dupla e do Deque (Exercícios 10 e 11).

    cd src && python -m unittest discover -s tests -t . -v
"""
import random
import unittest
from collections import deque

from estruturas.lista_dupla import Deque, DoublyLinkedList, EstruturaVaziaError
from estruturas.lista_encadeada import SinglyLinkedList


class TestSinglyLinkedList(unittest.TestCase):
    """operações, cauda após remoções, posição contra list e mensagens de erro."""

    def test_operacoes_basicas(self):
        lista = SinglyLinkedList()
        self.assertEqual((str(lista), len(lista), lista.search(1), lista.delete(1)), ("[]", 0, -1, False))
        lista.insert_first(2)
        lista.insert_first(1)
        lista.insert_last(3)
        lista.insert_last(2)
        self.assertEqual((str(lista), len(lista)), ("[1 → 2 → 3 → 2]", 4))
        self.assertEqual((lista.search(2), lista.search(9)), (1, -1))
        self.assertTrue(lista.delete(2))
        self.assertEqual(list(lista), [1, 3, 2])

    def test_remover_a_cauda_atualiza_o_ponteiro(self):
        lista = SinglyLinkedList([1, 2, 3])
        lista.delete(3)
        lista.insert_last(4)
        lista.delete_at(2)
        lista.insert_last(5)
        self.assertEqual(list(lista), [1, 2, 5])
        for valor in (1, 2, 5):
            lista.delete(valor)
        lista.insert_last(6)
        self.assertTrue(list(lista) == [6] and lista.verificar())

    def test_por_posicao_contra_list(self):
        gerador, lista, referencia = random.Random(11), SinglyLinkedList(), []
        for valor in range(5_000):
            if gerador.random() < 0.6 or not referencia:
                indice = gerador.randint(0, len(referencia))
                lista.insert_at(indice, valor)
                referencia.insert(indice, valor)
            else:
                indice = gerador.randrange(len(referencia))
                self.assertEqual(lista.delete_at(indice), referencia.pop(indice))
        self.assertEqual(list(lista), referencia)
        self.assertTrue(lista.verificar())

    def test_validacoes_de_indice(self):
        lista = SinglyLinkedList([10, 20])
        for indice in (3, -1):
            with self.assertRaisesRegex(IndexError, "entre 0 e 2"):
                lista.insert_at(indice, 0)
        for indice in ("1", 1.0, True):
            with self.assertRaises(TypeError):
                lista.insert_at(indice, 0)
        with self.assertRaisesRegex(IndexError, "entre 0 e 1"):
            lista.delete_at(2)
        with self.assertRaisesRegex(IndexError, "vazia"):
            SinglyLinkedList().delete_at(0)
        self.assertEqual(list(lista), [10, 20])

    def test_sem_cauda_mesmo_resultado_com_saltos(self):
        com, sem = SinglyLinkedList(range(200)), SinglyLinkedList(range(200), com_cauda=False)
        self.assertEqual(list(com), list(sem))
        self.assertEqual((com.metricas.saltos, sem.metricas.saltos), (0, 199 * 198 // 2))


class TestDoublyLinkedListEDeque(unittest.TestCase):
    """pontas, erros, 12 sequências de 3.000 operações contra collections.deque."""

    def test_lista_dupla_pontas(self):
        lista = DoublyLinkedList()
        self.assertTrue(lista.is_empty())
        lista.insert_first(2)
        lista.insert_first(1)
        lista.insert_last(3)
        self.assertEqual((list(lista), list(reversed(lista))), ([1, 2, 3], [3, 2, 1]))
        self.assertEqual((lista.delete_first(), lista.delete_last(), lista.delete_last()), (1, 3, 2))
        for operacao in (lista.delete_first, lista.delete_last, lista.first, lista.last):
            with self.assertRaises(EstruturaVaziaError):
                operacao()
        self.assertTrue(lista.verificar())

    def test_erro_do_deque_cita_o_metodo(self):
        fila_dupla = Deque()
        for nome in ("remove_left", "remove_right", "peek_left", "peek_right"):
            with self.assertRaisesRegex(EstruturaVaziaError, nome):
                getattr(fila_dupla, nome)()
        self.assertTrue(issubclass(EstruturaVaziaError, IndexError))

    def test_sequencias_longas_contra_collections_deque(self):
        # inserções e remoções alternando as pontas; invariantes depois de cada sequência
        for semente in range(12):
            gerador, meu, oraculo = random.Random(semente), Deque(), deque()
            for valor in range(3_000):
                operacao = gerador.choice(("insert_left", "insert_right", "remove_left", "remove_right", "peek_left",
                                           "peek_right"))
                if operacao == "insert_left":
                    meu.insert_left(valor)
                    oraculo.appendleft(valor)
                elif operacao == "insert_right":
                    meu.insert_right(valor)
                    oraculo.append(valor)
                elif not oraculo:
                    with self.assertRaises(EstruturaVaziaError):
                        getattr(meu, operacao)()
                elif operacao == "remove_left":
                    self.assertEqual(meu.remove_left(), oraculo.popleft())
                elif operacao == "remove_right":
                    self.assertEqual(meu.remove_right(), oraculo.pop())
                else:
                    self.assertEqual(getattr(meu, operacao)(), oraculo[0] if operacao == "peek_left" else oraculo[-1])
            self.assertEqual(list(meu), list(oraculo))
            self.assertEqual(len(meu), len(oraculo))
            self.assertTrue(meu.verificar())

    def test_esvaziar_e_reencher(self):
        meu = Deque()
        for rodada in range(50):
            for valor in range(rodada):
                meu.insert_right(valor) if valor % 2 else meu.insert_left(valor)
            while not meu.is_empty():
                meu.remove_left() if rodada % 2 else meu.remove_right()
            self.assertTrue(len(meu) == 0 and meu.verificar())

    def test_custo_constante_por_operacao(self):
        for tamanho in (10, 10_000):
            meu = Deque(range(tamanho))
            meu.metricas.zerar()
            meu.insert_left(0)
            meu.remove_right()
            self.assertEqual(meu.metricas.ligacoes, 6)


if __name__ == "__main__":
    unittest.main()
