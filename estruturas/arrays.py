class PilhaArray:
    """Exemplo: Histórico Web"""
    def __init__(self, capacidade=2):
        self.capacidade = capacidade
        self.array = [None] * self.capacidade
        self.tamanho = 0

    def _redimensionar(self, nova_capacidade):
        novo_array = [None] * nova_capacidade
        for i in range(self.tamanho):
            novo_array[i] = self.array[i]
        self.array = novo_array
        self.capacidade = nova_capacidade

    def push(self, url):
        houve_resize = False
        if self.tamanho == self.capacidade:
            self._redimensionar(self.capacidade * 2)
            houve_resize = "Aumentar"
        self.array[self.tamanho] = url
        self.tamanho += 1
        return houve_resize

    def pop(self):
        if self.tamanho == 0:
            return None, False
        
        url = self.array[self.tamanho - 1]
        self.array[self.tamanho - 1] = None
        self.tamanho -= 1
        
        houve_resize = False
        if 0 < self.tamanho <= self.capacidade // 4:
            self._redimensionar(self.capacidade // 2)
            houve_resize = "Diminuir"
            
        return url, houve_resize

class FilaArray:
    """Exemplo: Fila de Pedidos"""
    def __init__(self, capacidade=2):
        self.capacidade = capacidade
        self.array = [None] * self.capacidade
        self.tamanho = 0
        self.inicio = 0
        self.fim = 0

    def _redimensionar(self, nova_capacidade):
        novo_array = [None] * nova_capacidade
        for i in range(self.tamanho):
            novo_array[i] = self.array[(self.inicio + i) % self.capacidade]
        self.array = novo_array
        self.capacidade = nova_capacidade
        self.inicio = 0
        self.fim = self.tamanho

    def enqueue(self, pedido):
        houve_resize = False
        if self.tamanho == self.capacidade:
            self._redimensionar(self.capacidade * 2)
            houve_resize = "Aumentar"
        self.array[self.fim] = pedido
        self.fim = (self.fim + 1) % self.capacidade
        self.tamanho += 1
        return houve_resize

    def dequeue(self):
        if self.tamanho == 0:
            return None, False
        pedido = self.array[self.inicio]
        self.array[self.inicio] = None
        self.inicio = (self.inicio + 1) % self.capacidade
        self.tamanho -= 1
        
        houve_resize = False
        if 0 < self.tamanho <= self.capacidade // 4:
            self._redimensionar(self.capacidade // 2)
            houve_resize = "Diminuir"
        return pedido, houve_resize

class ListaArray:
    """Exemplo: Carrinho de Compras"""
    def __init__(self, capacidade=2):
        self.capacidade = capacidade
        self.array = [None] * self.capacidade
        self.tamanho = 0

    def _redimensionar(self, nova_capacidade):
        novo_array = [None] * nova_capacidade
        for i in range(self.tamanho):
            novo_array[i] = self.array[i]
        self.array = novo_array
        self.capacidade = nova_capacidade

    def insert(self, indice, produto):
        houve_resize = False
        if self.tamanho == self.capacidade:
            self._redimensionar(self.capacidade * 2)
            houve_resize = "Aumentar"
        
        # Deslocar elementos para a direita
        for i in range(self.tamanho, indice, -1):
            self.array[i] = self.array[i-1]
            
        self.array[indice] = produto
        self.tamanho += 1
        return houve_resize

    def remove(self, indice):
        if self.tamanho == 0 or indice >= self.tamanho:
            return None, False
            
        produto = self.array[indice]
        # Deslocar elementos para a esquerda
        for i in range(indice, self.tamanho - 1):
            self.array[i] = self.array[i+1]
            
        self.array[self.tamanho - 1] = None
        self.tamanho -= 1
        
        houve_resize = False
        if 0 < self.tamanho <= self.capacidade // 4:
            self._redimensionar(self.capacidade // 2)
            houve_resize = "Diminuir"
        return produto, houve_resize