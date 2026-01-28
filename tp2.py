import numpy as np
import pandas as pd


payoffs = np.array([
    [(4, 3), (5, 1), (6, 2)],
    [(2, 1), (8, 4), (3, 6)],
    [(3, 0), (9, 6), (2, 8)]
], dtype=object)

def afficher_matrice(matrice, lignes, colonnes):
    df = pd.DataFrame(matrice.tolist(), index=lignes, columns=colonnes)
    print(df, "\n")

def strategies_dominées_joueur(U):
    dominées = []
    n, m = U.shape
    for i in range(n):
        for j in range(n):
            if i != j and np.all(U[i, :] <= U[j, :]) and np.any(U[i, :] < U[j, :]):
                dominées.append(i)
    return list(set(dominées))

def strategies_dominées_colonnes(U):
    dominées = []
    n, m = U.shape
    for i in range(m):
        for j in range(m):
            if i != j and np.all(U[:, i] <= U[:, j]) and np.any(U[:, i] < U[:, j]):
                dominées.append(i)
    return list(set(dominées))

def elimination_iterative(payoffs):
    lignes = [f"A{i+1}" for i in range(payoffs.shape[0])]
    colonnes = [f"B{j+1}" for j in range(payoffs.shape[1])]
    tour = 1

    while True:
        print(f"\n Etape {tour} ")

        U1 = np.array([[p[0] for p in row] for row in payoffs])
        U2 = np.array([[p[1] for p in row] for row in payoffs])

        dom_j2 = strategies_dominées_colonnes(U2)
        if dom_j2:
            supprimées = [colonnes[i] for i in dom_j2]
            print("Suppression des colonnes (Joueur 2) :", supprimées)
            payoffs = np.delete(payoffs, dom_j2, axis=1)
            colonnes = [c for i, c in enumerate(colonnes) if i not in dom_j2]
            afficher_matrice(payoffs, lignes, colonnes)
            tour += 1
            continue

        dom_j1 = strategies_dominées_joueur(U1)
        if dom_j1:
            supprimées = [lignes[i] for i in dom_j1]
            print("Suppression des lignes (Joueur 1) :", supprimées)
            payoffs = np.delete(payoffs, dom_j1, axis=0)
            lignes = [l for i, l in enumerate(lignes) if i not in dom_j1]
            afficher_matrice(payoffs, lignes, colonnes)
            tour += 1
            continue

        print("Aucune strategie dominee restante.\n")
        print("**Matrice finale (aucune strategie dominée) **")
        afficher_matrice(payoffs, lignes, colonnes)
        break


elimination_iterative(payoffs)
