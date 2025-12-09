import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_graphs(csv_path: str):
    """
    Lê os resultados do CSV e gera gráficos de desempenho.
    """
    # 1. Carregar os dados
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Erro: Arquivo CSV não encontrado em {csv_path}")
        return

    # 2. Preparar os dados para plotagem
    # Agrupar por tipo de dado e ordem
    grouped = df.groupby(['data_type', 'order'])

    # 3. Gerar o gráfico principal: Tempo de Execução vs. Tamanho da Entrada
    plt.figure(figsize=(12, 8))
    
    # Mapeamento de cores e marcadores para clareza
    color_map = {
        ('numbers', 'crescente'): 'b',
        ('numbers', 'decrescente'): 'b',
        ('strings', 'crescente'): 'g',
        ('strings', 'decrescente'): 'g',
        ('objects', 'crescente'): 'r',
        ('objects', 'decrescente'): 'r',
    }
    
    marker_map = {
        'crescente': 'o',
        'decrescente': 'x',
    }
    
    # Dicionário para armazenar as legendas únicas
    legend_handles = {}

    for name, group in grouped:
        data_type, order = name
        
        # Ajustar a legenda para ser mais descritiva
        label = f"{data_type.capitalize()} ({order.capitalize()})"
        
        # Plotar a linha
        line, = plt.plot(
            group['size'], 
            group['time_ms'], 
            label=label, 
            color=color_map[name], 
            marker=marker_map[order],
            linestyle='--' if order == 'decrescente' else '-'
        )
        
        # Armazenar o handle para a legenda
        legend_handles[label] = line

    # Configurações do Gráfico
    plt.title('Selection Sort: Tempo de Execução vs. Tamanho da Entrada', fontsize=16)
    plt.xlabel('Tamanho da Entrada (N)', fontsize=14)
    plt.ylabel('Tempo de Execução (ms)', fontsize=14)
    
    # Usar escala logarítmica no eixo X para melhor visualização dos tamanhos
    plt.xscale('log')
    
    # Adicionar grade
    plt.grid(True, which="both", ls="--", alpha=0.6)
    
    # Adicionar a legenda
    plt.legend(handles=legend_handles.values(), labels=legend_handles.keys(), loc='upper left')
    
    # Salvar o gráfico
    output_path = 'selection_sort_performance.png'
    plt.savefig(output_path)
    plt.close()
    print(f"Gráfico principal salvo em {output_path}")
    
    # 4. Gerar gráficos separados por tipo de dado para maior clareza
    data_types = df['data_type'].unique()
    
    for data_type in data_types:
        df_type = df[df['data_type'] == data_type]
        
        plt.figure(figsize=(10, 6))
        
        for order in ['crescente', 'decrescente']:
            df_order = df_type[df_type['order'] == order]
            
            plt.plot(
                df_order['size'], 
                df_order['time_ms'], 
                label=f"Ordem {order.capitalize()}", 
                marker=marker_map[order],
                linestyle='--' if order == 'decrescente' else '-',
                color=color_map[(data_type, order)]
            )
            
        plt.title(f'Selection Sort: Desempenho com {data_type.capitalize()}', fontsize=16)
        plt.xlabel('Tamanho da Entrada (N)', fontsize=14)
        plt.ylabel('Tempo de Execução (ms)', fontsize=14)
        plt.xscale('log')
        plt.grid(True, which="both", ls="--", alpha=0.6)
        plt.legend(loc='upper left')
        
        output_path_type = f'selection_sort_performance_{data_type}.png'
        plt.savefig(output_path_type)
        plt.close()
        print(f"Gráfico de {data_type} salvo em {output_path_type}")


if __name__ == '__main__':
    generate_graphs('performance_results.csv')
