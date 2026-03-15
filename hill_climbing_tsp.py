

import random
from simpleai.search import SearchProblem, hill_climbing_random_restarts

class TSPHillClimbing(SearchProblem):
    

    def __init__(self, n, matrice, stare_initiala):
        super().__init__(initial_state=stare_initiala)
        self.n = n
        self.matrice = matrice

    def actions(self, state):
        actiuni_posibile = []
        for i in range(1, self.n):
            for j in range(i + 1, self.n):
                actiuni_posibile.append((i, j))
        return actiuni_posibile

    def result(self, state, action):
        i, j = action
        stare_noua = list(state)
        stare_noua[i], stare_noua[j] = stare_noua[j], stare_noua[i]
        return tuple(stare_noua)

    def value(self, state):
        cost_total = 0
        for i in range(self.n - 1):
            oras_curent = state[i]
            oras_urmator = state[i + 1]
            cost_total += self.matrice[oras_curent][oras_urmator]
            
        cost_total += self.matrice[state[-1]][state[0]]
        return -cost_total

    def generate_random_state(self):
       
        stare_aleatoare = list(range(self.n))
        
        random.shuffle(stare_aleatoare)
       
        return tuple(stare_aleatoare)

def rezolva_tsp_hc(n, matrice, reporniri=10):
    
    stare_initiala = tuple(range(n))
    problema = TSPHillClimbing(n, matrice, stare_initiala)
    
   
    rezultat = hill_climbing_random_restarts(problema, restarts_limit=reporniri)
    
    traseu_optim = list(rezultat.state)
    cost_minim = -rezultat.value
    
    return traseu_optim, cost_minim