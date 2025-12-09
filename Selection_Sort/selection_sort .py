import time
from typing import List, Any, Callable, Optional

# Classe simples para testar a ordenação de objetos
class Item:
    def __init__(self, value: int, name: str):
        self.value = value
        self.name = name

    # Define como o objeto deve ser comparado.
    # Para o Selection Sort funcionar com objetos, ele precisa saber como compará-los.
    # O Python usa o método __lt__ (less than) e outros para comparações.
    # Vamos definir apenas o __lt__ e o __repr__ para facilitar.
    def __lt__(self, other: 'Item') -> bool:
        return self.value < other.value

    def __repr__(self) -> str:
        return f"Item({self.value}, '{self.name}')"

def selection_sort(arr: List[Any], reverse: bool = False) -> List[Any]:
    """
    Implementação do algoritmo Selection Sort.

    Args:
        arr: A lista a ser ordenada. Pode conter números, strings ou objetos.
        reverse: Se True, ordena em ordem decrescente. Padrão é False (crescente).

    Returns:
        A lista ordenada.
    """
    n = len(arr)
    
    # A função de comparação (comparator) define se a ordenação é crescente ou decrescente.
    # Se reverse=False (crescente), queremos encontrar o menor elemento (arr[j] < arr[min_idx]).
    # Se reverse=True (decrescente), queremos encontrar o maior elemento (arr[j] > arr[min_idx]).
    if reverse:
        # Para decrescente, o elemento atual é "menor" se for MAIOR que o mínimo atual.
        # Ou seja, buscamos o máximo.
        comparator = lambda a, b: a > b
    else:
        # Para crescente, o elemento atual é "menor" se for MENOR que o mínimo atual.
        # Ou seja, buscamos o mínimo.
        comparator = lambda a, b: a < b

    for i in range(n):
        # Assume que o elemento atual é o mínimo/máximo
        min_max_idx = i
        
        # Procura o elemento mínimo/máximo no restante da lista não ordenada
        for j in range(i + 1, n):
            # Usa a função de comparação definida
            if comparator(arr[j], arr[min_max_idx]):
                min_max_idx = j
        
        # Troca o elemento encontrado com o elemento na posição atual (i)
        arr[i], arr[min_max_idx] = arr[min_max_idx], arr[i]
        
    return arr

# Função para demonstrar o funcionamento passo a passo (para a apresentação)
def selection_sort_step_by_step(arr: List[Any], reverse: bool = False) -> None:
    """
    Demonstra o Selection Sort passo a passo, imprimindo o estado da lista a cada iteração.
    """
    n = len(arr)
    print(f"Lista inicial: {arr}")
    
    if reverse:
        comparator = lambda a, b: a > b
    else:
        comparator = lambda a, b: a < b

    for i in range(n):
        min_max_idx = i
        
        for j in range(i + 1, n):
            if comparator(arr[j], arr[min_max_idx]):
                min_max_idx = j
        
        # Se o elemento mínimo/máximo não for o elemento atual, faz a troca
        if min_max_idx != i:
            print(f"Passo {i+1}: Encontrado o elemento {'máximo' if reverse else 'mínimo'} {arr[min_max_idx]} na posição {min_max_idx}. Trocando com {arr[i]} na posição {i}.")
            arr[i], arr[min_max_idx] = arr[min_max_idx], arr[i]
        else:
            print(f"Passo {i+1}: O elemento na posição {i} ({arr[i]}) já é o {'máximo' if reverse else 'mínimo'} do restante da lista. Nenhuma troca necessária.")
            
        print(f"Lista após o passo {i+1}: {arr}")
        
    print(f"Lista final: {arr}")

if __name__ == '__main__':
    # Teste com números (crescente)
    nums = [64, 25, 12, 22, 11]
    print("--- Teste com Números (Crescente) ---")
    selection_sort_step_by_step(nums.copy())
    
    # Teste com números (decrescente)
    nums_rev = [64, 25, 12, 22, 11]
    print("\n--- Teste com Números (Decrescente) ---")
    selection_sort_step_by_step(nums_rev.copy(), reverse=True)

    # Teste com strings
    strings = ["banana", "maçã", "uva", "laranja", "abacaxi"]
    print("\n--- Teste com Strings (Crescente) ---")
    selection_sort_step_by_step(strings.copy())
    
    # Teste com objetos
    objects = [
        Item(20, "Pedro"),
        Item(10, "Tiego"),
        Item(30, "Luiggi"),
        Item(5, "Felippe")
    ]
    print("\n--- Teste com Objetos (Crescente por valor) ---")
    # A ordenação de objetos depende da implementação do método __lt__ na classe Item
    selection_sort_step_by_step(objects.copy())
    
    # Teste de tempo (apenas um pequeno teste de sanidade)
    import random
    big_list = [random.randint(0, 10000) for _ in range(1000)]
    start_time = time.time()
    selection_sort(big_list)
    end_time = time.time()
    print(f"\nTempo de execução para 1000 elementos: {end_time - start_time:.6f} segundos")
