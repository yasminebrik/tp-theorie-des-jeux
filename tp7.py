import numpy as np
from scipy.optimize import linprog

# Matrice du jeu Pierre–Feuille–Ciseaux
# Ordre : Pierre, Feuille, Ciseaux
A = np.array([
    [ 0,  1, -1],
    [-1,  0,  1],
    [ 1, -1,  0]
], dtype=float)

print("Matrice du jeu A :")
print(A)

n = A.shape[0]

# Variables : x1, x2, x3
# Objectif : minimiser somme(x)
c = np.ones(n)

# Contraintes : A^T x >= 1  <=>  -A^T x <= -1
A_ub = -A.T
b_ub = -np.ones(n)

# Bornes : x_i >= 0
bounds = [(0, None)] * n

# Résolution PL
res = linprog(
    c,
    A_ub=A_ub,
    b_ub=b_ub,
    bounds=bounds,
    method="highs"
)

if not res.success:
    print("❌ Échec de la résolution")
    print("Statut :", res.status)
    print("Message :", res.message)
    exit()

# Récupération de la stratégie mixte
x = res.x
S = x.sum()
p = x / S
v = 1 / S

print("\n🎲 Point de selle en stratégies mixtes")
print("Stratégie optimale du joueur Ligne :")
print(f"  Pierre  : {p[0]:.3f}")
print(f"  Feuille : {p[1]:.3f}")
print(f"  Ciseaux : {p[2]:.3f}")
print(f"\nValeur du jeu v = {v:.3f}")
