import os
import csv
import time

def salvar_tempo(estrutura, operacao, n, tempo):
    """Salva os resultados no arquivo CSV."""
    caminho_arquivo = 'resultados/tempos.csv'
    
    os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)
    
    arquivo_existe = os.path.isfile(caminho_arquivo)
    
    with open(caminho_arquivo, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not arquivo_existe:
            writer.writerow(['Estrutura', 'Operacao', 'N', 'Tempo_Segundos'])
        writer.writerow([estrutura, operacao, n, tempo])

def medir_execucao(func, *args):
    inicio = time.perf_counter()
    resultado = func(*args)
    fim = time.perf_counter()
    return resultado, (fim - inicio)