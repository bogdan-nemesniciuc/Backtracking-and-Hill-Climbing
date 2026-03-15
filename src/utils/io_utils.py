def citeste_matrice(cale_fisier):
    with open(cale_fisier,'r') as file:
        linii = [linie.strip() for linie in file if linie.strip()]
    n = int(linii[0])
    matrice = [[int(x) for x in linii[i+1].split()]for i in range(n)]
    return n , matrice