"""Modul pentru generarea graficelor de performanta."""

import random
import time
import matplotlib.pyplot as plt
import sys
import os

# Setam caile pentru a putea importa algoritmii
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from src.utils.backtracking import rezolva_tsp_backtracking
from hill_climbing_tsp import rezolva_tsp_hc

def genereaza_matrice_aleatoare(n):
    """Genereaza o matrice simetrica cu distante intre 1 si 100."""
    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            # Generam un cost aleator
            cost = random.randint(1, 100)
            # O facem simetrica (dus-intors costa la fel)
            matrice[i][j] = cost
            matrice[j][i] = cost
    return matrice

def ruleaza_experiment():
    """Ruleaza comparatia intre algoritmi si deseneaza graficele."""
    # Fixam un seed pentru a primi mereu aceleasi numere aleatoare
    random.seed(42)

    valori_n_bt = [5, 7, 8, 10, 12] # Backtracking crapa la valori mari
    valori_n_hc = [5, 7, 8, 10, 12, 15, 20, 30] # Hill Climbing duce mult mai mult

    timpi_bt = []
    timpi_hc = []

    print("=== INCEPE EXPERIMENTUL ===")
    
    # 1. Testam Hill Climbing (Alpinistul)
    print("Testam Hill Climbing...")
    for n in valori_n_hc:
        matrice = genereaza_matrice_aleatoare(n)
        start = time.perf_counter()
        # Reporniri 10 pentru o solutie cat de cat buna
        rezolva_tsp_hc(n, matrice, reporniri=10) 
        durata = time.perf_counter() - start
        timpi_hc.append(durata)
        print(f"  HC ({n} orase): {durata:.4f} secunde")

    # 2. Testam Backtracking
    print("\nTestam Backtracking (atentie, la 12 orase poate dura cateva secunde!)...")
    for n in valori_n_bt:
        matrice = genereaza_matrice_aleatoare(n)
        start = time.perf_counter()
        rezolva_tsp_backtracking(n, matrice)
        durata = time.perf_counter() - start
        timpi_bt.append(durata)
        print(f"  BT ({n} orase): {durata:.4f} secunde")

    # 3. Desenam graficele cu Matplotlib
    print("\nGeneram graficele...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Graficul din stanga - Scara normala (liniara)
    ax1.plot(valori_n_bt, timpi_bt, marker='o', color='red', label='Backtracking')
    ax1.plot(valori_n_hc, timpi_hc, marker='s', color='blue', label='Hill Climbing')
    ax1.set_title('Timp de executie (Scara Liniara)')
    ax1.set_xlabel('Numar de orase (N)')
    ax1.set_ylabel('Timp (secunde)')
    ax1.legend()
    ax1.grid(True)

    # Graficul din dreapta - Scara logaritmica (ca sa vedem cresterea exponentiala)
    ax2.semilogy(valori_n_bt, timpi_bt, marker='o', color='red', label='Backtracking')
    ax2.semilogy(valori_n_hc, timpi_hc, marker='s', color='blue', label='Hill Climbing')
    ax2.set_title('Timp de executie (Scara Logaritmica)')
    ax2.set_xlabel('Numar de orase (N)')
    ax2.set_ylabel('Timp (secunde - LOG)')
    ax2.legend()
    ax2.grid(True)

    # Salvam graficul ca imagine
    plt.savefig('comparare_performanta.png')
    


if __name__ == "__main__":
    ruleaza_experiment()