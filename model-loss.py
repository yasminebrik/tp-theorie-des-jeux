import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F

# 1. Define the Game (Payoff Matrix for Player 1)
# Rock-Paper-Scissors: 
#       R   P   S
# R   [ 0, -1,  1]
# P   [ 1,  0, -1]
# S   [-1,  1,  0]
A = torch.tensor([
    [ 0.0, -1.0,  1.0],
    [ 1.0,  0.0, -1.0],
    [-1.0,  1.0,  0.0]
])

# 2. Define the "Simple Model"
# We use 'weights' as the logits for the mixed strategy probabilities.
class NashModel(nn.Module):
    def __init__(self):
        super().__init__()
        # Weights for Player 1 (Row player) and Player 2 (Column player)
        # Initialized randomly
        self.w1 = nn.Parameter(torch.randn(3)) 
        self.w2 = nn.Parameter(torch.randn(3)) 

    def forward(self):
        # Transform weights into Probabilities (Mixed Strategy)
        # "Supposi bli hadok l weight homa les probabilités" -> Use Softmax
        p1 = F.softmax(self.w1, dim=0)
        p2 = F.softmax(self.w2, dim=0)
        return p1, p2

model = NashModel()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# 3. Training Loop to find Nash Equilibrium
print("Training to find Nash Equilibrium...")

for epoch in range(5000):
    p1, p2 = model()
    
    # --- LOSS FUNCTION ---
    # Calculate expected payoff for Player 1 (Row) and Player 2 (Column)
    # V1 = p1 * A * p2.T
    # For zero-sum, Payoff(P2) = -Payoff(P1)
    
    # Expected Utility for P1 given current strategies
    u1 = torch.matmul(p1, torch.matmul(A, p2))
    
    # Expected Utility for P2 (Zero-sum: P2 tries to minimize P1's gain, so P2's utility is -u1)
    # BUT typically in general sum we defined matrices A and B. 
    # For zero-sum simple code: P2 wants to maximize (-u1).
    # Let's calculate P2's utility explicitly as -p1 * A * p2
    u2 = -u1 

    # --- CALCULATE REGRET ---
    # "Best Response": What is the maximum P1 could have gotten against P2's current strategy?
    # Payoff vector for P1 against P2 = A * p2
    payoff_vec_p1 = torch.matmul(A, p2)
    max_u1 = torch.max(payoff_vec_p1)
    
    # Payoff vector for P2 against P1 = p1 * (-A) (since P2 minimizes P1's gain)
    payoff_vec_p2 = torch.matmul(p1, -A)
    max_u2 = torch.max(payoff_vec_p2)
    
    # Regret = (Best Possible Score) - (Actual Score)
    # If Regret is 0, you are at Nash Equilibrium.
    regret_p1 = max_u1 - u1
    regret_p2 = max_u2 - u2
    
    # Total Loss to minimize
    loss = regret_p1 + regret_p2

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 1000 == 0:
        print(f"Epoch {epoch}: Loss {loss.item():.6f}")
        print(f"  P1 Strategy: {p1.detach().numpy()}")
        print(f"  P2 Strategy: {p2.detach().numpy()}")

# Final Result
p1_final, p2_final = model()
print("\n--- Final Equilibrium ---")
print(f"Player 1 Probabilities (Mixed Strategy): {p1_final.detach().numpy().round(3)}")
print(f"Player 2 Probabilities (Mixed Strategy): {p2_final.detach().numpy().round(3)}")
print(f"Expected Loss (Regret): {loss.item():.6f}")
