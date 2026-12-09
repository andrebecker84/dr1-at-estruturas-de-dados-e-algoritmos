"""Resumo da suíte por classe de teste: o que cada grupo confere, a que exercícios serve e o resultado.

    cd src && python -m tests          (a saída padrão continua em: python -m unittest discover -s tests -t .)
"""
import time
import unittest

from apresentacao.terminal import cor, decimal, ok, tabela, titulo

MODULOS = ("test_buscas_ordenacao", "test_hash_pilha_fila", "test_arvores_dinamica", "test_listas", "test_motor")
EXERCICIOS = {
    "TestBuscas": "1", "TestOrdenacoesQuadraticas": "2", "TestBST": "2, 3, 6, 12", "TestSelecao": "3",
    "TestHashTable": "4, 8, 12", "TestPilhaFila": "5", "TestArvoreExpressao": "5", "TestSimulador": "6",
    "TestDiretorios": "7", "TestProgramacaoDinamica": "8, 12", "TestQuickSortQuickSelect": "3, 9",
    "TestSinglyLinkedList": "1, 10", "TestDoublyLinkedListEDeque": "11", "TestTokenizacaoEIndice": "12",
    "TestConsultas": "12", "TestRanqueamentoESugestao": "12",
}


def classes(suite):
    """Agrupa os testes da suíte pela classe que os define."""
    grupos = {}
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            for classe, testes in classes(item).items():
                grupos.setdefault(classe, []).extend(testes)
        else:
            grupos.setdefault(type(item), []).append(item)
    return grupos


def primeiro_exercicio(linha):
    return int(linha[1].split(",")[0])


def main():
    titulo("Testes automatizados (unittest): uma linha por classe de teste, na ordem dos exercícios")
    linhas, total, falhas, inicio = [], 0, 0, time.perf_counter()
    for modulo in MODULOS:
        suite = unittest.defaultTestLoader.loadTestsFromName(f"tests.{modulo}")
        for classe, testes in classes(suite).items():
            resultado = unittest.TestResult()
            unittest.TestSuite(testes).run(resultado)
            problemas = len(resultado.failures) + len(resultado.errors)
            total, falhas = total + len(testes), falhas + problemas
            descricao = (classe.__doc__ or "").strip().rstrip(".")
            linhas.append([classe.__name__, EXERCICIOS.get(classe.__name__, "0"), len(testes),
                           "ok" if not problemas else cor("1;31", f"{problemas} falha(s)"), descricao])
    linhas.sort(key=primeiro_exercicio)
    tabela(["classe de teste", "exercícios", "testes", "resultado", "o que confere"], linhas, "<<>><")
    print(f"{total} testes em {decimal(time.perf_counter() - inicio, 1)} s")
    ok(falhas == 0, f"os {total} testes passam")


if __name__ == "__main__":
    main()
