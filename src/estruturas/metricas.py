"""Contadores das operações que dominam o custo: medimos passos, não tempo."""
from dataclasses import dataclass, fields


@dataclass
class Metricas:
    comparacoes: int = 0        # comparações de chaves
    copias: int = 0             # elementos copiados; uma troca vale 3 (temp = a; a = b; b = temp)
    chamadas: int = 0           # chamadas de uma função recursiva, a inicial incluída
    profundidade: int = 0       # maior número de chamadas empilhadas ao mesmo tempo
    saltos: int = 0             # ponteiros seguidos numa estrutura encadeada (no = no.next)
    ligacoes: int = 0           # ponteiros escritos (next, prev, cabeça, cauda, filhos)

    def entrar(self, nivel):
        """Registra uma chamada no nível nivel da pilha de recursão (a chamada inicial é o nível 1)."""
        self.chamadas += 1
        self.profundidade = max(self.profundidade, nivel)

    def zerar(self):
        for campo in fields(self):
            setattr(self, campo.name, 0)

    def foto(self):
        """Cópia dos contadores neste instante, para medir o custo de um trecho pela diferença."""
        return Metricas(**vars(self))

    def menos(self, anterior):
        return Metricas(**{nome: valor - getattr(anterior, nome) for nome, valor in vars(self).items()})


def medir(algoritmo, *args, **kwargs):
    """Executa o algoritmo com contadores zerados e devolve (resultado, metricas)."""
    metricas = Metricas()
    return algoritmo(*args, metricas=metricas, **kwargs), metricas
