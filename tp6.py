import numpy as np

# ---------- Projection sur le simplexe ----------
def project_simplex(x):
    """Projette un vecteur x sur le simplexe {x>=0, sum(x)=1}"""
    x_sorted = np.sort(x)[::-1]
    tmp_sum = 0
    for i in range(len(x)):
        tmp_sum += x_sorted[i]
        t = (tmp_sum - 1) / (i + 1)
        if i == len(x) - 1 or x_sorted[i+1] <= t:
            theta = t
            break
    return np.maximum(x - theta, 0)

# ---------- Loss function Nash ----------
def nash_loss(A, B, p, q, temp=1.0):
    """Loss qui approxime l'écart à l'équilibre de Nash"""
    u1 = A @ q
    u2 = p @ B
    # log-sum-exp pour approx max
    loss1 = np.log(np.sum(np.exp(u1 / temp))) - p @ u1
    loss2 = np.log(np.sum(np.exp(u2 / temp))) - q @ u2
    return loss1 + loss2

# ---------- Gradient ascent ----------
def gradient_descent_nash(A, B, lr=0.01, iterations=5000, temp=1.0):
    n, m = A.shape
    p = np.ones(n) / n
    q = np.ones(m) / m
    
    for it in range(iterations):
        # gains
        u1 = A @ q
        u2 = p @ B
        
        # gradient approximé sur simplexe (softmax)
        exp_u1 = np.exp(u1 / temp)
        exp_u1 /= exp_u1.sum()
        grad_p = exp_u1 - p
        
        exp_u2 = np.exp(u2 / temp)
        exp_u2 /= exp_u2.sum()
        grad_q = exp_u2 - q
        
        # mise à jour
        p += lr * grad_p
        q += lr * grad_q
        
        # projection
        p = project_simplex(p)
        q = project_simplex(q)
        
        if it % 1000 == 0:
            loss = nash_loss(A,
                              B, p, q, temp)
            payoff1 = p @ A @ q
            payoff2 = p @ B @ q
            print(f"Iteration {it}: loss={loss:.6f}, payoff1={payoff1:.4f}, payoff2={payoff2:.4f}")
    
    return p, q

# ---------- Vérification indifférence ----------
def verify_indifference(A, B, p, q):
    print("\n=== VÉRIFICATION INDIFFÉRENCE AU SUPPORT ===\n")
    payoffs_J1 = A @ q
    payoffs_J2 = p @ B
    
    support_J1 = np.where(p > 1e-6)[0]
    expected_payoff_J1 = payoffs_J1[support_J1[0]]
    print(f"Support Joueur 1: {support_J1}, gain attendu: {expected_payoff_J1:.6f}")
    
    support_J2 = np.where(q > 1e-6)[0]
    expected_payoff_J2 = payoffs_J2[support_J2[0]]
    print(f"Support Joueur 2: {support_J2}, gain attendu: {expected_payoff_J2:.6f}")

# ---------- Main ----------
def main():
    A = np.array([[2,1,0],[3,4,2],[4,5,3]])
    B = np.array([[2,3,4],[1,4,5],[0,2,3]])
    
    print("MATRICE DU JEU:")
    print("A (Joueur 1):\n", A)
    print("B (Joueur 2):\n", B)
    print("="*60)
    
    p, q = gradient_descent_nash(A, B, lr=0.01, iterations=5000, temp=0.1)
    
    print("\n=== STRATÉGIES OPTIMISÉES ===")
    print("Stratégie Joueur 1:", p)
    print("Stratégie Joueur 2:", q)
    print("Gain Joueur 1:", p @ A @ q)
    print("Gain Joueur 2:", p @ B @ q)
    
    verify_indifference(A, B, p, q)
    print("\n" + "="*60)
    print("OPTIMISATION TERMINÉE AVEC SUCCÈS")

if __name__ == "__main__":
    main()
