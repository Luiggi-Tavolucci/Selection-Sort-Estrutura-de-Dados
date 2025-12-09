import time
import random
import string
import csv
from typing import List, Any, Dict, Tuple
from selection_sort import selection_sort, Item

# Tamanhos das listas para teste
# O teste de 100.000 elementos é muito lento para O(n^2) e foi removido.
LIST_SIZES = [100, 1000, 10000]

def generate_random_list(size: int, data_type: str) -> List[Any]:
    """Gera uma lista de dados aleatórios do tipo especificado."""
    if data_type == "numbers":
        # Números aleatórios entre 0 e 1.000.000
        return [random.randint(0, 1_000_000) for _ in range(size)]
    elif data_type == "strings":
        # Strings aleatórias de 10 caracteres
        chars = string.ascii_letters + string.digits
        return [''.join(random.choice(chars) for _ in range(10)) for _ in range(size)]
    elif data_type == "objects":
        # Objetos Item com valor aleatório e nome aleatório
        chars = string.ascii_letters
        return [Item(random.randint(0, 1_000_000), ''.join(random.choice(chars) for _ in range(5))) for _ in range(size)]
    else:
        raise ValueError(f"Tipo de dado desconhecido: {data_type}")

def run_test(data_list: List[Any], reverse: bool) -> float:
    """Executa o Selection Sort e mede o tempo de execução."""
    # Cria uma cópia da lista para garantir que o teste seja feito em dados não ordenados
    list_to_sort = data_list.copy()
    
    start_time = time.perf_counter()
    selection_sort(list_to_sort, reverse=reverse)
    end_time = time.perf_counter()
    
    # Retorna o tempo em milissegundos (ms)
    return (end_time - start_time) * 1000

def main():
    results: List[Dict[str, Any]] = []
    
    print("Iniciando testes de desempenho do Selection Sort...")
    
    for size in LIST_SIZES:
        print(f"\nTestando tamanho N = {size}...")
        
        for data_type in ["numbers", "strings", "objects"]:
            print(f"  - Gerando lista de {data_type}...")
            # Gera a lista base. Usaremos a mesma lista para os testes crescente e decrescente.
            base_list = generate_random_list(size, data_type)
            
            # Teste Crescente
            print(f"    - Teste Crescente...")
            time_crescente = run_test(base_list, reverse=False)
            results.append({
                "size": size,
                "data_type": data_type,
                "order": "crescente",
                "time_ms": time_crescente
            })
            print(f"      Tempo: {time_crescente:.4f} ms")
            
            # Teste Decrescente
            print(f"    - Teste Decrescente...")
            time_decrescente = run_test(base_list, reverse=True)
            results.append({
                "size": size,
                "data_type": data_type,
                "order": "decrescente",
                "time_ms": time_decrescente
            })
            print(f"      Tempo: {time_decrescente:.4f} ms")

    # Salvar resultados em um arquivo CSV
    output_file = "performance_results.csv"
    fieldnames = ["size", "data_type", "order", "time_ms"]
    
    with open(output_file, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)
        
    print(f"\nTestes concluídos. Resultados salvos em {output_file}")

if __name__ == "__main__":
    main()
