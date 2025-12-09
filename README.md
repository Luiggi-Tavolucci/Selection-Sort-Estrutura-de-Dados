# Selection-Sort-Estrutura-de-Dados

# 📊 Avaliação de Complexidade: Selection Sort

Projeto desenvolvido para a disciplina de **Estrutura de Dados**, visando implementar, testar e analisar a complexidade computacional do algoritmo de ordenação **Selection Sort**.

## 👥 Integrantes
* **Tiego da Costa Ferreira** (RA 22403192)
* **Pedro Perçu Nazari Ribeiro Reis** (RA 22401219)
* **Luiggi Benso Cavalhieri Tavolucci** (RA 22408691)

## 🎯 Objetivos do Projeto
* Implementar o algoritmo **Selection Sort** em Python.
* Permitir ordenação **Crescente** e **Decrescente**.
* Suportar diferentes tipos de dados: **Números**, **Strings** e **Objetos Customizados**.
* Realizar testes de desempenho com diferentes tamanhos de entrada (100, 1.000, 10.000).
* Gerar gráficos comparativos para comprovar a complexidade teórica $O(N^2)$.

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python 3
* **Bibliotecas:** * `matplotlib` (para geração de gráficos)
    * `pandas` (para manipulação dos dados de teste)

## 📂 Estrutura do Projeto
* `selection_sort.py`: Implementação do algoritmo (com suporte a classe `Item` para objetos).
* `performance_test.py`: Script que gera listas aleatórias, executa os testes e salva em `.csv`.
* `generate_graphs.py`: Lê o CSV gerado e cria os gráficos de desempenho visual (escala logarítmica).
* `performance_results.csv`: Base de dados com os tempos coletados.

## 🚀 Como Executar

1. **Instale as dependências:**
   ```bash
   pip install matplotlib pandas
