import numpy as np
import pandas as pd 



payoffs = [
    [(3, 2), (7, 4)],  
    [(2, 1), (1, 3)],  
    [(1, 4), (0, 5)]   
]


strategies_A = ['A1', 'A2', 'A3']
strategies_B = ['B1', 'B2']

def strategie_dominante_joueur1():
    nA = len(strategies_A)
    nB = len(strategies_B)
    dominante = None

    #  compare les lignes 
    for i in range(nA):
        est_dominante = True
        for k in range(nA):
            if i == k:
                continue
    
            for j in range(nB):
                if payoffs[i][j][0] < payoffs[k][j][0]:
                    est_dominante = False
                    break
            if not est_dominante:
                break
        if est_dominante:
            dominante = strategies_A[i]
            break
    return dominante




def strategie_dominante_joueur2():
    nA = len(strategies_A)
    nB = len(strategies_B)
    dominante = None

    # comparer les colonnes
    for j in range(nB):
        est_dominante = True
        for l in range(nB):
            if j == l:
                continue
            
            for i in range(nA):
                if payoffs[i][j][1] < payoffs[i][l][1]:
                    est_dominante = False
                    break
            if not est_dominante:
                break
        if est_dominante:
            dominante = strategies_B[j]
            break
    return dominante


dom_A = strategie_dominante_joueur1()
dom_B = strategie_dominante_joueur2()


print(f"Strategie dominante du joueur 1 : {dom_A if dom_A else 'Aucune'}")
print(f"Strategie dominante du joueur 2 : {dom_B if dom_B else 'Aucune'}")