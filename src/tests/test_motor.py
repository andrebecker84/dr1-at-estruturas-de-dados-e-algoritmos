"""Testes do motor de indexação e consulta (Exercício 12).

    cd src && python -m unittest discover -s tests -t . -v
"""
import random
import unittest

from algoritmos.indexador import (ConsultaInvalida, MotorDeBusca, complemento, interseccao, para_posfixa, tokenizar,
                                  tokens_da_consulta, uniao)
from dados import CONSULTAS, CONSULTAS_INVALIDAS, DOCUMENTOS, corpus_sintetico
from estruturas.metricas import Metricas
from verificacao import consulta_referencia, levenshtein_iterativo


class TestTokenizacaoEIndice(unittest.TestCase):
    """tokens normalizados, ocorrências batem com o texto, BST = chaves da hashtable."""

    def setUp(self):
        self.motor = MotorDeBusca(DOCUMENTOS)

    def test_tokenizar_normaliza_e_guarda_posicoes(self):
        self.assertEqual(tokenizar("A Árvore e a FILA!"), [(1, "arvore"), (4, "fila")])

    def test_ocorrencias_batem_com_os_textos(self):
        for termo in self.motor.vocabulario():
            for ocorrencia in self.motor.ocorrencias(termo):
                tokens = dict(tokenizar(DOCUMENTOS[ocorrencia.doc_id]))
                self.assertTrue(all(tokens[posicao] == termo for posicao in ocorrencia.posicoes))
            doc_ids = self.motor.doc_ids(termo)
            self.assertEqual(doc_ids, sorted(set(doc_ids)))

    def test_bst_e_hashtable_com_os_mesmos_termos(self):
        self.assertEqual(self.motor.vocabulario(), sorted(self.motor.indice.keys()))
        self.assertTrue(self.motor.termos.verificar() and self.motor.indice.verificar())
        self.assertIsNotNone(self.motor.termos.search("quicksort"))
        self.assertIsNone(self.motor.termos.search("heap"))


class TestConsultas(unittest.TestCase):
    """400 consultas aleatórias contra set, precedência, inválidas e AND adaptativo."""

    def setUp(self):
        self.motor = MotorDeBusca(DOCUMENTOS)
        self.termos_por_doc = [{termo for _, termo in tokenizar(texto)} for texto in DOCUMENTOS]

    def esperado(self, consulta):
        return consulta_referencia(DOCUMENTOS, self.termos_por_doc, para_posfixa(tokens_da_consulta(consulta)))

    def test_consultas_do_exercicio(self):
        for consulta in CONSULTAS:
            self.assertEqual(self.motor.consultar(consulta)[0], self.esperado(consulta))

    def test_consultas_aleatorias_contra_set(self):
        gerador, vocabulario = random.Random(13), self.motor.vocabulario()      # inclui "and", "or" e "not" do doc 11

        def expressao(profundidade):
            if profundidade == 0 or gerador.random() < 0.3:
                return gerador.choice(vocabulario + ["zebra"])
            if gerador.random() < 0.2:
                return f"NOT {expressao(profundidade - 1)}"
            operador = gerador.choice(("AND", "OR", ""))
            return f"({expressao(profundidade - 1)} {operador} {expressao(profundidade - 1)})"

        for _ in range(400):
            consulta = expressao(4)
            self.assertEqual(self.motor.consultar(consulta)[0], self.esperado(consulta), consulta)

    def test_precedencia_e_and_implicito(self):
        self.assertEqual(para_posfixa(tokens_da_consulta("a OR b AND NOT c")), ["a", "b", "c", "NOT", "AND", "OR"])
        self.assertEqual(tokens_da_consulta("a (b) NOT c"), ["a", "AND", "(", "b", ")", "AND", "NOT", "c"])
        self.assertEqual(tokens_da_consulta("busca and NOT or"), ["busca", "AND", "and", "AND", "NOT", "or"])
        self.assertEqual(self.motor.consultar("and")[0], [11])

    def test_consultas_invalidas(self):
        for consulta in CONSULTAS_INVALIDAS + ("", "   ", "NOT", "hash AND ###"):
            with self.assertRaises(ConsultaInvalida):
                self.motor.consultar(consulta)

    def test_operacoes_em_listas_ordenadas(self):
        gerador = random.Random(17)
        for _ in range(300):
            a = sorted(gerador.sample(range(200), gerador.randint(0, 60)))
            b = sorted(gerador.sample(range(200), gerador.randint(0, 60)))
            for adaptativa in (False, True):
                self.assertEqual(interseccao(a, b, Metricas(), adaptativa), sorted(set(a) & set(b)))
            self.assertEqual(uniao(a, b, Metricas()), sorted(set(a) | set(b)))
            self.assertEqual(complemento(a, 200, Metricas()), sorted(set(range(200)) - set(a)))

    def test_and_adaptativo_compara_menos_com_termo_raro(self):
        motor = MotorDeBusca(corpus_sintetico(2_000, 30))
        resultados = {}
        for adaptativa in (False, True):
            motor.adaptativa = adaptativa
            resultados[adaptativa] = motor.consultar("t0 AND t1500")
        self.assertEqual(resultados[True][0], resultados[False][0])
        self.assertLess(resultados[True][2].comparacoes * 5, resultados[False][2].comparacoes)


class TestRanqueamentoESugestao(unittest.TestCase):
    """ranking em ordem, sugestões e poda que não muda a resposta."""

    def setUp(self):
        self.motor = MotorDeBusca(DOCUMENTOS)

    def test_ranking_em_ordem_e_com_os_mesmos_documentos(self):
        for consulta in CONSULTAS:
            resultado = self.motor.buscar(consulta)
            scores = [score for _, score in resultado.ranking]
            self.assertEqual(scores, sorted(scores, reverse=True))
            self.assertEqual(sorted(doc for doc, _ in resultado.ranking), self.motor.consultar(consulta)[0])

    def test_sugestoes(self):
        self.assertEqual(self.motor.sugerir("hahs"), ("hash", 2))
        self.assertEqual(self.motor.sugerir("arvroe"), ("arvore", 2))
        self.assertIsNone(self.motor.sugerir("xyzw"))
        self.assertEqual(self.motor.buscar("tabela hahs").sugestoes, {"hahs": ("hash", 2)})

    def test_poda_nao_muda_a_resposta(self):
        for termo in ("hahs", "quicksrot", "deqeu", "lsita", "memorizacao", "x", "binaira"):
            com, sem = Metricas(), Metricas()
            self.assertEqual(self.motor.sugerir(termo, metricas=com),
                             self.motor.sugerir(termo, podar=False, metricas=sem))
            self.assertLessEqual(com.chamadas, sem.chamadas)
            sugestao = self.motor.sugerir(termo)
            if sugestao:
                self.assertEqual(sugestao[1], levenshtein_iterativo(termo, sugestao[0]))


if __name__ == "__main__":
    unittest.main()
