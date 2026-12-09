"""Hash table com encadeamento: cada bucket é uma lista encadeada de pares (key, value) (Exercícios 3, 4, 8 e 12).

Decisões de projeto:
- Hash determinístico (hash_chave): o hash() do Python sorteia uma semente para strings a cada
  execução, e as contagens mudariam de uma execução para outra.
- Capacidade sempre potência de 2 e índice pelo hashing de Fibonacci (multiplica pela constante
  ⌊2⁶⁴/φ⌋ e fica com os bits altos). A alternativa "modulo" (h mod m) usa só os bits baixos da chave,
  e o Exercício 4 mostra o ataque que isso permite.
- Limiar de carga padrão 0,75: passou dele, a capacidade dobra e todos os pares são redistribuídos
  (rehash). A tabela não encolhe ao remover: o espaço já reservado é reaproveitado nas próximas inserções.
- Inserção na cabeça do bucket, depois de confirmar que a chave não existe: chave repetida atualiza
  o valor, sem duplicata.
- get e delete de chave ausente levantam KeyError, como o dict; get aceita um valor padrão.
"""
from estruturas.metricas import Metricas

FIBONACCI = 11400714819323198485            # ⌊2⁶⁴ / φ⌋, a constante de Knuth
MASCARA_64 = (1 << 64) - 1
_SEM_PADRAO = object()


def hash_chave(chave):
    """Hash de 64 bits estável entre execuções: o próprio inteiro, FNV-1a para strings, combinação para tuplas."""
    if isinstance(chave, bool):
        return int(chave)
    if isinstance(chave, int):
        return chave & MASCARA_64
    if isinstance(chave, str):
        h = 14695981039346656037
        for byte in chave.encode("utf-8"):
            h = ((h ^ byte) * 1099511628211) & MASCARA_64
        return h
    if isinstance(chave, tuple):
        h = 3141592653589793
        for item in chave:
            h = ((h * 1000003) ^ hash_chave(item)) & MASCARA_64
        return h
    raise TypeError(f"chave sem hash definido: {type(chave).__name__}")


class _Par:
    __slots__ = ("key", "value", "next")

    def __init__(self, key, value, next):
        self.key, self.value, self.next = key, value, next


class HashTableChained:
    def __init__(self, capacidade=8, carga_maxima=0.75, espalhamento="fibonacci", metricas=None):
        if espalhamento not in ("fibonacci", "modulo"):
            raise ValueError("espalhamento deve ser 'fibonacci' ou 'modulo'")
        if carga_maxima <= 0:
            raise ValueError("carga_maxima deve ser positiva")
        self._bits = max(1, (max(1, capacidade) - 1).bit_length())
        self._buckets = [None] * (1 << self._bits)
        self._tamanho = 0
        self.carga_maxima = carga_maxima
        self.espalhamento = espalhamento
        self.metricas = metricas or Metricas()
        self.rehashes = 0
        self.pares_movidos = 0

    # ------------------------------------------------------------ hashing
    @property
    def capacidade(self):
        return len(self._buckets)

    @property
    def fator_de_carga(self):
        return self._tamanho / self.capacidade

    def indice(self, key):
        h = hash_chave(key)
        if self.espalhamento == "modulo":
            return h % self.capacidade
        return ((h * FIBONACCI) & MASCARA_64) >> (64 - self._bits)

    def _procurar(self, key):
        """(índice, anterior, par) da chave no bucket, contando uma comparação por par visitado."""
        i = self.indice(key)
        anterior, par = None, self._buckets[i]
        while par:
            self.metricas.comparacoes += 1
            if par.key == key:
                return i, anterior, par
            anterior, par = par, par.next
            self.metricas.saltos += 1
        return i, anterior, None

    # ------------------------------------------------------------ operações
    def __len__(self):
        return self._tamanho

    def __contains__(self, key):
        return self._procurar(key)[2] is not None

    def put(self, key, value):
        """Insere ou atualiza. Devolve True se a chave é nova. O(1 + α) esperado."""
        i, _, par = self._procurar(key)
        if par:
            par.value = value
            return False
        self._buckets[i] = _Par(key, value, self._buckets[i])
        self.metricas.ligacoes += 2
        self._tamanho += 1
        if self.fator_de_carga > self.carga_maxima:
            self._rehash(self.capacidade * 2)
        return True

    def get(self, key, padrao=_SEM_PADRAO):
        """Valor da chave. Ausente: padrao, se foi dado; senão KeyError. O(1 + α) esperado."""
        par = self._procurar(key)[2]
        if par:
            return par.value
        if padrao is _SEM_PADRAO:
            raise KeyError(key)
        return padrao

    def delete(self, key):
        """Remove a chave e devolve o valor. Ausente: KeyError. O(1 + α) esperado."""
        i, anterior, par = self._procurar(key)
        if par is None:
            raise KeyError(key)
        if anterior is None:
            self._buckets[i] = par.next
        else:
            anterior.next = par.next
        self.metricas.ligacoes += 1
        self._tamanho -= 1
        return par.value

    def _rehash(self, nova_capacidade):
        """Cada par é religado no bucket novo, sem comparar chaves: elas já são distintas. O(n)."""
        antigos = self._buckets
        self._bits = (nova_capacidade - 1).bit_length()
        self._buckets = [None] * (1 << self._bits)
        for par in antigos:
            while par:
                seguinte = par.next
                i = self.indice(par.key)
                par.next = self._buckets[i]
                self._buckets[i] = par
                self.pares_movidos += 1
                par = seguinte
        self.rehashes += 1

    # ------------------------------------------------------------ leitura e diagnóstico
    def items(self):
        for par in self._buckets:
            while par:
                yield par.key, par.value
                par = par.next

    def keys(self):
        return (key for key, _ in self.items())

    def comprimentos(self):
        """Quantos pares há em cada bucket."""
        tamanhos = []
        for par in self._buckets:
            n = 0
            while par:
                n, par = n + 1, par.next
            tamanhos.append(n)
        return tamanhos

    def verificar(self):
        """Invariantes: cada par está no bucket do próprio hash, sem chave repetida, e a soma é o tamanho."""
        vistas, total = set(), 0
        for i, par in enumerate(self._buckets):
            while par:
                if self.indice(par.key) != i or par.key in vistas:
                    return False
                vistas.add(par.key)
                total, par = total + 1, par.next
        return total == self._tamanho
