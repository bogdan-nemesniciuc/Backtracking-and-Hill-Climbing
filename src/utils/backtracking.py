import sys

def rezolva_tsp_backtracking(n,matrice):
    stare_optima = [sys.maxsize,[]]
    def _backtracking(oras_curent,vizitat , traseu , cost):
        if len(traseu) == n:
            cost_total = cost+matrice[oras_curent][traseu[0]]
            if cost_total < stare_optima[0]:
                stare_optima[0] = cost_total
                stare_optima[1] = traseu[:]
            return
        for urmator in range(n):
            if not vizitat[urmator]:
                cost_nou = cost+matrice[oras_curent][urmator]

                if cost_nou >= stare_optima[0]:
                    continue
                vizitat[urmator] = True

                traseu.append(urmator)

                _backtracking(urmator,vizitat , traseu,cost_nou)

                traseu.pop()
                vizitat[urmator] = False
    vizitat = [False] * n
    vizitat[0] = True
    _backtracking(0 , vizitat , [0] , 0)
    return stare_optima[1] , stare_optima[0]