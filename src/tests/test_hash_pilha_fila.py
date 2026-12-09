"""Testes da hash table, da pilha, da fila, da árvore de expressão e do simulador (Exercícios 4, 5 e 6).

    cd src && python -m unittest discover -s tests -t . -v
"""
import random
import unittest
from collections import deque

from algoritmos.simulador import SimuladorCheckout, chave_cliente
from dados import CAPACIDADE_EXEMPLO, EVENTOS_EXEMPLO, chaves_que_colidem, eventos_aleatorios
from estruturas.arvore_expressao import ExpressaoInvalida, avaliar_iterativo, avaliar_recursivo, construir, infixa
from estruturas.hashtable import HashTableChained, hash_chave
from estruturas.pilha_fila import (Queue, QueueOverflowError, QueueUnderflowError, Stack, StackOverflowError,
                                   StackUnderflowError)


class TestHashTable(unittest.TestCase):
    """put/get/delete contra dict, rehash, chave ausente e colisões adversárias."""

    def test_put_get_delete_contra_dict(self):
        gerador, tabela, referencia = random.Random(1), HashTableChained(capacidade=2), {}
        for _ in range(20_000):
            chave = gerador.choice((gerador.randrange(500), f"k{gerador.randrange(500)}", (gerador.randrange(9), "x")))
            if gerador.random() < 0.7:
                self.assertEqual(tabela.put(chave, len(referencia)), chave not in referencia)
                referencia[chave] = len(referencia)
            elif chave in referencia:
                self.assertEqual(tabela.delete(chave), referencia.pop(chave))
            else:
                with self.assertRaises(KeyError):
                    tabela.delete(chave)
        self.assertEqual(dict(tabela.items()), referencia)
        self.assertTrue(tabela.verificar())

    def test_chave_repetida_atualiza(self):
        tabela = HashTableChained()
        self.assertTrue(tabela.put("a", 1))
        self.assertFalse(tabela.put("a", 2))
        self.assertEqual((tabela.get("a"), len(tabela)), (2, 1))

    def test_get_ausente(self):
        tabela = HashTableChained()
        with self.assertRaises(KeyError):
            tabela.get("x")
        self.assertIsNone(tabela.get("x", None))

    def test_tudo_acessivel_apos_rehash(self):
        tabela = HashTableChained(capacidade=1)
        for i in range(3_000):
            tabela.put(i, i * i)
        self.assertGreater(tabela.rehashes, 5)
        self.assertLessEqual(tabela.fator_de_carga, 0.75)
        self.assertTrue(all(tabela.get(i) == i * i for i in range(3_000)) and tabela.verificar())

    def test_hash_estavel_e_chave_sem_hash(self):
        self.assertEqual(hash_chave("arvore"), hash_chave("arvore"))
        with self.assertRaises(TypeError):
            hash_chave([1, 2])

    def test_colisoes_adversarias(self):
        chaves = chaves_que_colidem(512)
        modulo, fibonacci = HashTableChained(1024, espalhamento="modulo"), HashTableChained(1024)
        for chave in chaves:
            modulo.put(chave, 0)
            fibonacci.put(chave, 0)
        self.assertEqual(max(modulo.comprimentos()), 512)
        self.assertLessEqual(max(fibonacci.comprimentos()), 4)


class TestPilhaFila(unittest.TestCase):
    """LIFO/FIFO, overflow, underflow, capacidade inválida e fila circular contra deque."""

    def test_pilha_lifo_overflow_underflow(self):
        pilha = Stack(3)
        for valor in "abc":
            pilha.push(valor)
        with self.assertRaises(StackOverflowError):
            pilha.push("d")
        self.assertEqual([pilha.pop(), pilha.peek(), len(pilha)], ["c", "b", 2])
        pilha.pop(), pilha.pop()
        for operacao in (pilha.pop, pilha.peek):
            with self.assertRaises(StackUnderflowError):
                operacao()
        self.assertTrue(pilha.verificar())

    def test_capacidade_invalida(self):
        for capacidade in (0, -1, 2.5):
            with self.assertRaises(ValueError):
                Stack(capacidade)
            with self.assertRaises(ValueError):
                Queue(capacidade)

    def test_fila_circular_contra_deque(self):
        gerador, fila, referencia = random.Random(2), Queue(5), deque()
        for valor in range(5_000):
            if gerador.random() < 0.55:
                if len(referencia) == 5:
                    with self.assertRaises(QueueOverflowError):
                        fila.enqueue(valor)
                else:
                    fila.enqueue(valor)
                    referencia.append(valor)
            elif referencia:
                self.assertEqual(fila.dequeue(), referencia.popleft())
            else:
                with self.assertRaises(QueueUnderflowError):
                    fila.dequeue()
            self.assertEqual(list(fila), list(referencia))
        self.assertGreater(fila.voltas, 100)
        self.assertTrue(fila.verificar())


class TestArvoreExpressao(unittest.TestCase):
    """montagem, recursiva = iterativa = eval, entradas inválidas e árvore profunda."""

    def test_exemplo(self):
        arvore = construir("3 4 + 2 * 7 /")
        self.assertEqual(infixa(arvore.raiz), "(((3 + 4) * 2) / 7)")
        self.assertEqual(avaliar_recursivo(arvore.raiz), 2.0)
        self.assertEqual(avaliar_iterativo(arvore), 2.0)

    def test_aleatorias_recursiva_igual_iterativa(self):
        gerador = random.Random(5)
        for _ in range(300):
            tokens, operandos = [str(gerador.randint(1, 9))], 1
            while len(tokens) < 25 or operandos > 1:
                if operandos > 1 and (len(tokens) >= 25 or gerador.random() < 0.45):
                    tokens.append(gerador.choice("+-*"))
                    operandos -= 1
                else:
                    tokens.append(str(gerador.randint(1, 9)))
                    operandos += 1
            arvore = construir(" ".join(tokens))
            self.assertEqual(avaliar_recursivo(arvore.raiz), avaliar_iterativo(arvore))
            self.assertEqual(avaliar_iterativo(arvore), eval(infixa(arvore.raiz)))

    def test_entradas_invalidas(self):
        for posfixa in ("", "+", "3 +", "3 4", "3 x +", "3 4 + +"):
            with self.assertRaises(ExpressaoInvalida):
                construir(posfixa)
        with self.assertRaises(ZeroDivisionError):
            avaliar_iterativo(construir("4 2 2 - /"))

    def test_degenerada_profunda_so_no_iterativo(self):
        arvore = construir("1 " + "1 + " * 20_000)
        self.assertEqual(avaliar_iterativo(arvore), 20_001)
        with self.assertRaises(RecursionError):
            avaliar_recursivo(arvore.raiz)


class TestSimulador(unittest.TestCase):
    """contagens do exemplo, consistência com 3.000 eventos e índice em ordem."""

    def test_exemplo_contagens(self):
        simulador = SimuladorCheckout(CAPACIDADE_EXEMPLO).processar(EVENTOS_EXEMPLO)
        contagem = simulador.contagem()
        self.assertEqual((contagem["overflow"], contagem["underflow"], contagem["invalido"]), (3, 1, 1))
        self.assertTrue(simulador.verificar())

    def test_aleatorio_consistente_e_indice_ordenado(self):
        simulador = SimuladorCheckout(5).processar(eventos_aleatorios(3_000))
        self.assertTrue(simulador.verificar())
        ids = [atendimento.id for atendimento in simulador.listar_atendidos()]
        self.assertEqual(ids, sorted(ids, key=chave_cliente))
        self.assertEqual(len(ids), simulador.atendidos)
        primeiro = simulador.buscar(ids[0])
        self.assertTrue(primeiro.saida >= primeiro.chegada and simulador.buscar("Z1") is None)

    def test_ordem_natural_do_identificador(self):
        self.assertLess(chave_cliente("B9"), chave_cliente("B10"))


if __name__ == "__main__":
    unittest.main()
