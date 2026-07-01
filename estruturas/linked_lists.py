class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class PilhaLinkedList:
    def __init__(self):
        self.topo = None
        self.tamanho = 0

    def push(self, url):
        novo_no = Node(url)
        novo_no.next = self.topo
        self.topo = novo_no
        self.tamanho += 1
        return False

    def pop(self):
        if self.topo is None:
            return None, False
        url = self.topo.data
        self.topo = self.topo.next
        self.tamanho -= 1
        return url, False

class FilaLinkedList:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def enqueue(self, pedido):
        novo_no = Node(pedido)
        if self.fim is None:
            self.inicio = self.fim = novo_no
        else:
            self.fim.next = novo_no
            self.fim = novo_no
        self.tamanho += 1
        return False

    def dequeue(self):
        if self.inicio is None:
            return None, False
        pedido = self.inicio.data
        self.inicio = self.inicio.next
        if self.inicio is None:
            self.fim = None
        self.tamanho -= 1
        return pedido, False

class ListaLinkedList:
    def __init__(self):
        self.head = None
        self.tamanho = 0

    def insert(self, indice, produto):
        novo_no = Node(produto)
        if indice == 0:
            novo_no.next = self.head
            self.head = novo_no
        else:
            atual = self.head
            for _ in range(indice - 1):
                if atual.next is None:
                    break
                atual = atual.next
            novo_no.next = atual.next
            atual.next = novo_no
        self.tamanho += 1
        return False

    def remove(self, indice):
        if self.head is None:
            return None, False
        
        if indice == 0:
            produto = self.head.data
            self.head = self.head.next
            self.tamanho -= 1
            return produto, False
            
        atual = self.head
        for _ in range(indice - 1):
            if atual.next is None:
                return None, False
            atual = atual.next
            
        if atual.next is None:
            return None, False
            
        produto = atual.next.data
        atual.next = atual.next.next
        self.tamanho -= 1
        return produto, False