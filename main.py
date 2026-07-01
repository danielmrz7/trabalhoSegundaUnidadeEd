import os
from estruturas.arrays import PilhaArray, FilaArray, ListaArray
from estruturas.linked_lists import PilhaLinkedList, FilaLinkedList, ListaLinkedList
from util.cronometro import medir_execucao, salvar_tempo
from util.graficos import gerar_graficos

def testar_estrutura(estrutura, nome_estrutura, num_elementos):
    print(f"Testando {nome_estrutura} com {num_elementos} elementos...")
    
    # Adicionar elementos
    for i in range(num_elementos):
        if 'Pilha' in nome_estrutura:
            resultado, tempo = medir_execucao(estrutura.push, f"Dado {i}")
            salvar_tempo(nome_estrutura, 'Adicionar', i, tempo)
            if resultado == "Aumentar":
                salvar_tempo(nome_estrutura, 'Aumentar_Tamanho', i, tempo)
                
        elif 'Fila' in nome_estrutura:
            resultado, tempo = medir_execucao(estrutura.enqueue, f"Dado {i}")
            salvar_tempo(nome_estrutura, 'Adicionar', i, tempo)
            if resultado == "Aumentar":
                salvar_tempo(nome_estrutura, 'Aumentar_Tamanho', i, tempo)
                
        elif 'Lista' in nome_estrutura:
            # Inserindo no início para forçar o deslocamento em arrays (pior caso)
            resultado, tempo = medir_execucao(estrutura.insert, 0, f"Dado {i}")
            salvar_tempo(nome_estrutura, 'Adicionar', i, tempo)
            if resultado == "Aumentar":
                salvar_tempo(nome_estrutura, 'Aumentar_Tamanho', i, tempo)

    # Remover elementos
    for i in range(num_elementos, 0, -1):
        if 'Pilha' in nome_estrutura:
            (_, resultado), tempo = medir_execucao(estrutura.pop)
            salvar_tempo(nome_estrutura, 'Remover', i, tempo)
            if resultado == "Diminuir":
                salvar_tempo(nome_estrutura, 'Diminuir_Tamanho', i, tempo)
                
        elif 'Fila' in nome_estrutura:
            (_, resultado), tempo = medir_execucao(estrutura.dequeue)
            salvar_tempo(nome_estrutura, 'Remover', i, tempo)
            if resultado == "Diminuir":
                salvar_tempo(nome_estrutura, 'Diminuir_Tamanho', i, tempo)
                
        elif 'Lista' in nome_estrutura:
            # Removendo do início para forçar deslocamento no array
            (_, resultado), tempo = medir_execucao(estrutura.remove, 0)
            salvar_tempo(nome_estrutura, 'Remover', i, tempo)
            if resultado == "Diminuir":
                salvar_tempo(nome_estrutura, 'Diminuir_Tamanho', i, tempo)

def main():
    # Limpa log antigo se existir
    if os.path.exists('resultados/tempos.csv'):
        os.remove('resultados/tempos.csv')

    N_MAX = 5000  # Ajuste este valor. Comece com 5000 para não demorar muito na execução
    
    estruturas = [
        (PilhaArray(), 'Pilha_Array'),
        (PilhaLinkedList(), 'Pilha_LinkedList'),
        (FilaArray(), 'Fila_Array'),
        (FilaLinkedList(), 'Fila_LinkedList'),
        (ListaArray(), 'Lista_Array'),
        (ListaLinkedList(), 'Lista_LinkedList')
    ]
    
    for obj, nome in estruturas:
        testar_estrutura(obj, nome, N_MAX)
        
    print("\nGerando gráficos...")
    gerar_graficos()
    print("Processo concluído! Verifique a pasta 'resultados/plots'.")

if __name__ == '__main__':
    main()