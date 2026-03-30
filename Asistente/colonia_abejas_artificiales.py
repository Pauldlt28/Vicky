import numpy as np
import matplotlib.pyplot as plt

# Funcion Eggholder
def eggholder(x):
    """
    x: vector [x1, x2]
    retorna valor de la funcion Eggholder
    """
    x1 = x[0]
    x2 = x[1]
    
    term1 = -(x2 + 47) * np.sin(np.sqrt(abs(x2 + x1/2 + 47)))
    term2 = -x1 * np.sin(np.sqrt(abs(x1 - (x2 + 47))))
    
    return term1 + term2


# Parametros del algoritmo

NP = 40              # numero de fuentes (tam poblacion)
D = 2                # dimensiones(x,y)
limit = 100          # limite antes de ser exploradora
max_iter = 200       # generaciones

lb = -512
ub = 512


# Inicializacion

population = np.random.uniform(lb, ub, (NP, D))
fitness = np.array([eggholder(ind) for ind in population])
trial = np.zeros(NP)

best_values = []
pop_initial = population.copy()

# Ciclo principal

for iteration in range(max_iter):

    #  FASE EMPLEADAS
    for i in range(NP):
        k = np.random.randint(0, NP)
        while k == i:
            k = np.random.randint(0, NP)
            
        phi = np.random.uniform(-1, 1, D)
        candidate = population[i] + phi * (population[i] - population[k])
        candidate = np.clip(candidate, lb, ub)
        
        f_candidate = eggholder(candidate)
        
        # Seleccion greedy
        if f_candidate < fitness[i]:
            population[i] = candidate
            fitness[i] = f_candidate
            trial[i] = 0
        else:
            trial[i] += 1

    # FASE OBSERVADORAS
    prob = (1 / (1 + fitness - np.min(fitness)))
    prob = prob / np.sum(prob)

    for i in range(NP):
        if np.random.rand() < prob[i]:
            k = np.random.randint(0, NP)
            while k == i:
                k = np.random.randint(0, NP)

            phi = np.random.uniform(-1, 1, D)
            candidate = population[i] + phi * (population[i] - population[k])
            candidate = np.clip(candidate, lb, ub)

            f_candidate = eggholder(candidate)

            if f_candidate < fitness[i]:
                population[i] = candidate
                fitness[i] = f_candidate
                trial[i] = 0
            else:
                trial[i] += 1

    #FASE EXPLORADORAS 
    for i in range(NP):
        if trial[i] > limit:
            population[i] = np.random.uniform(lb, ub, D)
            fitness[i] = eggholder(population[i])
            trial[i] = 0

    best_values.append(np.min(fitness))

pop_final = population.copy()


# Graficas

plt.figure()
plt.plot(best_values)
plt.title("Mejor fitness por generacion")
plt.xlabel("Iteracion")
plt.ylabel("Fitness")
plt.show()


# Grafica de poblaciones
plt.figure()
plt.scatter(pop_initial[:,0], pop_initial[:,1])
plt.title("Poblacion inicial")
plt.show()

plt.figure()
plt.scatter(population[:,0], population[:,1])
plt.title("Poblacion final")
plt.show()


# Mejor solucion encontrada
best_index = np.argmin(fitness)
print("Mejor solucion:", population[best_index])
print("Valor minimo:", fitness[best_index])