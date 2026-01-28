
jeu = [
    [(4, 3), (5, 1), (6, 2)],
    [(2, 1), (8, 4), (3, 6)],
    [(3, 0), (9, 6), (2, 8)]
]


n_strat_j1 = len(jeu)
n_strat_j2 = len(jeu[0])

equilibres = []


for i in range(n_strat_j1):
    for j in range(n_strat_j2):
        gain_j1, gain_j2 = jeu[i][j]

        #best gain  pour j1 
        gains_colonne = [jeu[x][j][0] for x in range(n_strat_j1)]
        meilleur_j1 = max(gains_colonne)

        # best gain  j2
        gains_ligne = [jeu[i][y][1] for y in range(n_strat_j2)]
        meilleur_j2 = max(gains_ligne)

        # si equi de de nashh
        if gain_j1 == meilleur_j1 and gain_j2 == meilleur_j2:
            equilibres.append((i, j, jeu[i][j]))

if equilibres:
    print("********Équilibre de Nash trouvé :")
    for eq in equilibres:
        ligne, colonne, gains = eq
        print(f" - Position ({ligne+1}, {colonne+1}) avec gains {gains}")
else:
    print(" Aucun équilibre de Nash pur trouvé.")







n_strat_j1 = len(jeu)
n_strat_j2 = len(jeu[0])

pareto_optima = []

def est_domine(a, b):
    
    return (b[0] >= a[0] and b[1] >= a[1]) and (b[0] > a[0] or b[1] > a[1])

# tt les cases pr verif la dominance
for i in range(n_strat_j1):
    for j in range(n_strat_j2):
        actuel = jeu[i][j]
        domine = False

        # Comparer avec tous les autres
        for k in range(n_strat_j1):
            for l in range(n_strat_j2):
                if (k, l) != (i, j):
                    autre = jeu[k][l]
                    if est_domine(actuel, autre):
                        domine = True
                        break
            if domine:
                break

        if not domine:
            pareto_optima.append((i, j, actuel))


if pareto_optima:
    print("**********Optimum(s) de Pareto trouvé(s) :")
    for p in pareto_optima:
        print(f" - Position ({p[0]+1}, {p[1]+1}) avec gains {p[2]}")
else:
    print(" Aucun optimum de Pareto trouvé.")