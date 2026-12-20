import numpy as np
import matplotlib.pyplot as plt

mu, sigma = 5, 4
N = 10000
n = 100

def simulation_normale_tcl(mu, sigma, n, N):
    X = np.random.rand(N, n)
    S_n = np.sum(X, axis=1)
    Z_n = (S_n - n * 0.5) / np.sqrt(n / 12)
    return mu + sigma * Z_n

ech = simulation_normale_tcl(mu, sigma, n, N)

# Comparaison numérique
print(f"Moyenne    -> Théorique : {mu:.4f} | Empirique : {np.mean(ech):.4f}")
print(f"Variance   -> Théorique : {sigma**2:.4f} | Empirique : {np.var(ech):.4f}")
print(f"Écart-type -> Théorique : {sigma:.4f} | Empirique : {np.std(ech):.4f}")

x = np.linspace(mu - 4*sigma, mu + 4*sigma, 500)
y_theo = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
plt.figure(figsize=(7, 4.5))
plt.hist(ech, bins=50, density=True, alpha=0.6, color="skyblue", edgecolor="black", label="Empirique")
plt.plot(x, y_theo, "r-", lw=2, label=f"Théorique N({mu}, {sigma**2})")
plt.title(f"TCL : N={N}, n={n}")
plt.xlabel("x")
plt.ylabel("Densité")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# Effet de n
valeurs_n = [1, 2, 10, 100]
fig, axes = plt.subplots(2, 2, figsize=(10, 7))
cases = [axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]]
for i in range(4):
    ech_n = simulation_normale_tcl(mu, sigma, valeurs_n[i], N)
    cases[i].hist(ech_n, bins=40, density=True, alpha=0.6, color="lightgreen", edgecolor="black")
    cases[i].plot(x, y_theo, "r", lw=2)
    cases[i].set_title(f"n = {valeurs_n[i]}")
    cases[i].grid(alpha=0.3)

plt.tight_layout()
plt.show()


# Effet de N
valeurs_N = [100, 500, 2000, 10000]
fig, axes = plt.subplots(2, 2, figsize=(10, 7))
cases_N = [axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]]

for i in range(4):
    ech_N = simulation_normale_tcl(mu, sigma, n, valeurs_N[i])
    cases_N[i].hist(ech_N, bins=40, density=True, alpha=0.6, color="lightcoral", edgecolor="black")
    cases_N[i].plot(x, y_theo, "r", lw=2)
    cases_N[i].set_title(f"N={valeurs_N[i]}")
    cases_N[i].grid(alpha=0.3)

plt.tight_layout()
plt.show()


# Effet de mu et sigma
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

x_mu = np.linspace(-15, 30, 500)
for m in [0, 5, 10, 15]:
    ech_m = simulation_normale_tcl(m, sigma, n, N)
    courbe_m = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_mu - m) / sigma) ** 2)
    axes[0].hist(ech_m, bins=40, density=True, alpha=0.35, label=f"μ={m}")
    axes[0].plot(x_mu, courbe_m, lw=1.8)
axes[0].set_title("Effet de μ (σ=4)")
axes[0].legend()
axes[0].grid(alpha=0.3)

x_sig = np.linspace(-20, 30, 500)
for s in [1, 2, 4, 8]:
    ech_s = simulation_normale_tcl(mu, s, n, N)
    courbe_s = (1 / (s * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_sig - mu) / s) ** 2)
    axes[1].hist(ech_s, bins=40, density=True, alpha=0.35, label=f"σ={s}")
    axes[1].plot(x_sig, courbe_s, lw=1.8)
axes[1].set_title("Effet de σ (μ=5)")
axes[1].legend()
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.show()
