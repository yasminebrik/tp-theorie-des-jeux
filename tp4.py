
jeu = [
    [(4, 3), (5, 1), (6, 2)],
    [(2, 1), (8, 4), (3, 6)],
    [(3, 0), (9, 6), (2, 8)]
]


sigma1 = [1/3, 1/3, 1/3]  
sigma2 = [0, 1/2, 1/2]    


print("**********POUR JOUEUR 1 : ")

n_strat_j1 = len(jeu)
n_strat_j2 = len(jeu[0])

esperances_j1 = []

for i in range(n_strat_j1):
    esp = sum(jeu[i][j][0] * sigma2[j] for j in range(n_strat_j2))
    esperances_j1.append(esp)
    print(f"Ligne {i+1} : U1({i+1}, σ2) = {esp:.2f}")

max_gain = max(esperances_j1)
print(f"\n Gain maximal possible pour J1 = {max_gain:.2f}")
print(" Paiement pour chaque stratégie de J1 :", [round(x,2) for x in esperances_j1])


gain_total_j1 = sum(sigma1[i] * esperances_j1[i] for i in range(len(sigma1)))
print(f"Paiement total espéré de J1 sous (σ1, σ2) = {gain_total_j1:.2f}\n")



print("******POUR JOUEUR 2 :")

esperances_j2 = []

for j in range(n_strat_j2):
    esp = sum(jeu[i][j][1] * sigma1[i] for i in range(n_strat_j1))
    esperances_j2.append(esp)
    print(f"Colonne {j+1} : U2(σ1, {j+1}) = {esp:.2f}")

max_gain_j2 = max(esperances_j2)
print(f"\n Gain maximal possible pour J2 = {max_gain_j2:.2f}")
print(" Paiement pour chaque stratégie de J2 :", [round(x,2) for x in esperances_j2])

# Paiement total pour J2
gain_total_j2 = sum(sigma2[j] * esperances_j2[j] for j in range(len(sigma2)))
print(f"→ Paiement total espéré de J2 sous (σ1, σ2) = {gain_total_j2:.2f}")




print("*****EQUILIBRE DE NASH : ")


tol = 1e-6


eq_j1 = all(abs(esperances_j1[i] - esperances_j1[0]) < tol for i in range(n_strat_j1) if sigma1[i] > 0)
eq_j2 = all(abs(esperances_j2[j] - esperances_j2[0]) < tol for j in range(n_strat_j2) if sigma2[j] > 0)

if eq_j1 and eq_j2:
    print(" Il existe un équilibre de Nash mixte : tous les paiements sont égaux pour les stratégies jouées.")
else:
    print("Pas d'équilibre de Nash mixte.")
    if not eq_j1:
        print("   Les paiements de J1 ne sont pas égaux :", [round(x,2) for x in esperances_j1])
    if not eq_j2:
        print("    Les paiements de J2 ne sont pas égaux :", [round(x,2) for x in esperances_j2])