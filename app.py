import flask
from flask import jsonify
from flask_cors import CORS
import pygad
import numpy as np

app = flask.Flask(__name__)
CORS(app) 

NUM_BITS = 5
MAX_GERACOES = 10
NUM_REPETICOES = 100
POP_SIZES = [4, 8, 12]


# Decodificação (Genótipo -> Fenótipo)
def decode(individuo):
    sinal_bit = individuo[0]
    magnitude_bits = [str(int(b)) for b in individuo[1:]]
    
    sinal = 1 if sinal_bit == 1 else -1
    magnitude = int("".join(magnitude_bits), 2)
    
    return sinal * magnitude

# Função de Aptidão (Fitness)
def fitness_func(ga_instance, solution, sol_idx):
    x = decode(solution)
    
    # f(x) = (x-2)^2
    valor_funcao = np.power(x - 2, 2)
    
    # Aptidão = 1 / (1 + f(x))
    fitness = 1.0 / (1.0 + valor_funcao)
    
    return fitness


def on_generation_callback(ga_instance):
    if ga_instance.generations_completed < ga_instance.num_generations:
        
        idx_individuo = np.random.randint(0, ga_instance.population.shape[0])
        
        idx_gene = np.random.randint(0, ga_instance.num_genes)
        
        gene_atual = ga_instance.population[idx_individuo, idx_gene]
        ga_instance.population[idx_individuo, idx_gene] = 1 - gene_atual

# --- API Endpoint ---
@app.route('/run-experiments', methods=['POST'])
def run_experiments():
    try:
        resultados_tabela = []
        
        for pop_size in POP_SIZES:
            melhor_fx_geral = float('inf')
            
            for _ in range(NUM_REPETICOES):
                
                ga_instance = pygad.GA(
                    num_generations=MAX_GERACOES,
                    num_parents_mating=pop_size // 2,
                    fitness_func=fitness_func,
                    sol_per_pop=pop_size,
                    num_genes=NUM_BITS,
                    gene_type=int,
                    gene_space=[0, 1], 
                    parent_selection_type="rws",  
                    crossover_type="single_point",  
                    mutation_probability=0, 
                    on_generation=on_generation_callback 
                )
                
                ga_instance.run()
                
                solution, solution_fitness, _ = ga_instance.best_solution()
                
                melhor_fx = (1.0 / solution_fitness) - 1.0
                
                if melhor_fx < melhor_fx_geral:
                    melhor_fx_geral = melhor_fx
            
            resultados_tabela.append({
                'pop_size': pop_size,
                'best_fx': melhor_fx_geral
            })


        historico_fx = []

        def callback_para_grafico(ga_instance):
            # Chama a mutação padrão
            on_generation_callback(ga_instance) 

            # Registra o melhor f(x) da geração atual
            melhor_fitness_geracao = ga_instance.best_solution()[1]
            fx = (1.0 / melhor_fitness_geracao) - 1.0
            historico_fx.append(fx)

        ga_instance_grafico = pygad.GA(
            num_generations=MAX_GERACOES,
            num_parents_mating=8 // 2,
            fitness_func=fitness_func,
            sol_per_pop=8,
            num_genes=NUM_BITS,
            gene_type=int,
            gene_space=[0, 1],
            parent_selection_type="rws",
            crossover_type="single_point",
            mutation_probability=0,
            on_generation=callback_para_grafico
        )
        
        ga_instance_grafico.run()
        
        # JSON Response
        return jsonify({
            'table': resultados_tabela,
            'graph': historico_fx
        })
        
    except Exception as e:
        print(f"Erro: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Servidor PyGAD rodando em http://127.0.0.1:5000")
    print("Abra o arquivo index.html no seu navegador para usar a interface.")
    app.run(debug=True, port=5000)