import numpy as np
import nashpy

# -------------------------------------------------------------
# MATRICE DU JEU (TP)
# -------------------------------------------------------------
A = np.array([
 [2, 1, 0], [3, 4, 2], [4, 5, 3]
])

B = np.array([
    [2, 3, 4], [1, 4, 5], [0, 2, 3]
])

m, n = A.shape


# -------------------------------------------------------------
# 1) CALCUL STRATEGIE MIXTE DE J1 (indifférence de J2)
# -------------------------------------------------------------
def calcul_p(A):
    M = np.vstack([A.T, np.ones(m)])
    b = np.append(np.zeros(n), 1)
    
    p, *_ = np.linalg.lstsq(M, b, rcond=None)
    p = np.maximum(p, 0)
    return p / p.sum()


# -------------------------------------------------------------
# 2) CALCUL STRATEGIE MIXTE DE J2 (indifférence de J1)
# -------------------------------------------------------------
def calcul_q(B):
    M = np.vstack([B, np.ones(n)])
    b = np.append(np.zeros(m), 1)
    
    q, *_ = np.linalg.lstsq(M, b, rcond=None)
    q = np.maximum(q, 0)
    return q / q.sum()


# -------------------------------------------------------------
# 3) VERIFICATION : Indifférence au support
# -------------------------------------------------------------
def verif_indifference(A, B, p, q):
    paiement_J1 = A @ q
    paiement_J2 = B.T @ p
    
    print("\n--- Vérification Indifférence ---")
    print("Paiements J1 :", paiement_J1)
    print("Paiements J2 :", paiement_J2)

    u1 = np.dot(p, A @ q)
    u2 = np.dot(q, B.T @ p)

    print("Utilité J1 =", u1)
    print("Utilité J2 =", u2)

    print("\nSupport J1 =", [i for i in range(len(p)) if p[i] > 1e-6])
    print("Support J2 =", [j for j in range(len(q)) if q[j] > 1e-6])


# -------------------------------------------------------------
# EXECUTION
# -------------------------------------------------------------
p = calcul_p(A)
q = calcul_q(B)

print("Stratégie mixte Joueur 1 (p) =", p)
print("Stratégie mixte Joueur 2 (q) =", q)

verif_indifference(A, B, p, q)


# -------------------------------------------------------------
# 4) VERIFICATION AVEC NASHPY (TP)
# -------------------------------------------------------------
print("\n=== Vérification avec nashpy ===")

game = nashpy.Game(A, B)

equilibres = game.support_enumeration()

for eq in equilibres:
    print("Équilibre nashpy :", eq)
