import time
import time
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from utils.io_utils import citeste_matrice
from utils.backtracking import rezolva_tsp_backtracking
from hill_climbing_tsp import rezolva_tsp_hc


def main():
    cale_fisier = "orase.txt"
    print(f"--- Rezolvare TSP pe fisierul: {cale_fisier} ---\n")
    
    n, matrice = citeste_matrice(cale_fisier)
    print(f"Numar de orase: {n}\n")
    
   
   #backtracking
    start_bt = time.perf_counter()
    traseu_bt, cost_bt = rezolva_tsp_backtracking(n, matrice)
    durata_bt = time.perf_counter() - start_bt
    
    #formatare traseu
    traseu_bt_afisare = traseu_bt + [traseu_bt[0]]
    traseu_bt_str = " -> ".join(map(str, traseu_bt_afisare))
    
    print(">>> 1. BACKTRACKING (Garanteaza optimul) <<<")
    print(f"Traseu optim:   {traseu_bt_str}")
    print(f"Cost minim:     {cost_bt}")
    print(f"Timp executie:  {durata_bt:.6f} secunde\n")

   
    #hill climbing
    start_hc = time.perf_counter()
    

    traseu_hc, cost_hc = rezolva_tsp_hc(n, matrice, reporniri=10)
    durata_hc = time.perf_counter() - start_hc
    
    #formatare traseu
    traseu_hc_afisare = traseu_hc + [traseu_hc[0]]
    traseu_hc_str = " -> ".join(map(str, traseu_hc_afisare))
    
    print(">>> 2. HILL CLIMBING (Cauta rapid o solutie buna) <<<")
    print(f"Traseu gasit:   {traseu_hc_str}")
    print(f"Cost gasit:     {cost_hc}")
    print(f"Timp executie:  {durata_hc:.6f} secunde\n")

if __name__ == "__main__":
    main()