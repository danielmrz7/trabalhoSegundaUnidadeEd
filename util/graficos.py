import csv
import matplotlib.pyplot as plt
import os
from collections import defaultdict

def gerar_graficos():
    caminho_csv = 'resultados/tempos.csv'
    pasta_plots = 'resultados/plots/'
    
    os.makedirs(pasta_plots, exist_ok=True)
    
    if not os.path.exists(caminho_csv):
        print("Arquivo CSV não encontrado. Rode os testes primeiro.")
        return

    dados = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    
    with open(caminho_csv, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for linha in reader:
            est = linha['Estrutura']
            op = linha['Operacao']
            n = int(linha['N'])
            tempo = float(linha['Tempo_Segundos'])
            
            dados[op][est][n].append(tempo)

    cores = {
        'Pilha_Array': '#1f77b4',       # Azul
        'Pilha_LinkedList': '#aec7e8',  # Azul claro
        'Fila_Array': '#ff7f0e',        # Laranja
        'Fila_LinkedList': '#ffbb78',   # Laranja claro
        'Lista_Array': '#2ca02c',       # Verde
        'Lista_LinkedList': '#98df8a'   # Verde claro
    }
            
    for op, estruturas in dados.items():
        
        plt.figure(figsize=(10, 6))
        
        for est, valores_n in estruturas.items():
            lista_n = sorted(valores_n.keys())
            lista_tempos_medios = [sum(valores_n[n]) / len(valores_n[n]) for n in lista_n]
            
            cor = cores.get(est, 'black')
            plt.plot(lista_n, lista_tempos_medios, label=est, color=cor, linewidth=1.5)
            
        plt.title(f'Comparativo de Desempenho ao Longo do Tempo: {op}')
        plt.xlabel('Quantidade de Elementos (N)')
        plt.ylabel('Tempo (Segundos)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.6)
        
        caminho_linha = os.path.join(pasta_plots, f'comparativo_linha_{op}.png')
        plt.savefig(caminho_linha, bbox_inches='tight')
        plt.close()
        
        plt.figure(figsize=(10, 6))
        
        nomes_estruturas = []
        tempos_maximos = []
        cores_barras = []
        
        maior_n_global = 0
        
        for est, valores_n in estruturas.items():
            max_n = max(valores_n.keys())
            if max_n > maior_n_global:
                maior_n_global = max_n
                
            tempo_medio_max_n = sum(valores_n[max_n]) / len(valores_n[max_n])
            
            nomes_estruturas.append(est)
            tempos_maximos.append(tempo_medio_max_n)
            cores_barras.append(cores.get(est, 'gray'))
            
        plt.bar(nomes_estruturas, tempos_maximos, color=cores_barras)
        
        plt.title(f'Tempo de Execução na Maior Entrada (N={maior_n_global}) - {op}')
        plt.xlabel('Estruturas de Dados')
        plt.ylabel('Tempo (Segundos)')
        plt.xticks(rotation=45, ha='right') # Inclina os nomes para caberem bem
        plt.grid(axis='y', linestyle='--', alpha=0.6)
        
        caminho_barra = os.path.join(pasta_plots, f'maior_entrada_barras_{op}.png')
        plt.savefig(caminho_barra, bbox_inches='tight')
        plt.close()

    print(f"Gráficos gerados com sucesso na pasta '{pasta_plots}'!")