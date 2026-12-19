import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, probplot

# --- Paramètres du groupe 8 : N(mu=5, sigma^2=16) ---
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
print("=== Comparaison théorique vs empirique ===")
print(f"Moyenne    -> Théorique : {mu:.4f} | Empirique : {np.mean(ech):.4f}")
print(f"Variance   -> Théorique : {sigma**2:.4f} | Empirique : {np.var(ech, ddof=1):.4f}")
print(f"Écart-type -> Théorique : {sigma:.4f} | Empirique : {np.std(ech, ddof=1):.4f}")


# Bloc 2 : Histogramme + densité théorique
x = np.linspace(mu - 4*sigma, mu + 4*sigma, 500)
y_theo = norm.pdf(x, loc=mu, scale=sigma)
plt.figure(figsize=(7, 4.5))
plt.hist(ech, bins=50, density=True, alpha=0.6, color="skyblue", edgecolor="black", label="Empirique")
plt.plot(x, y_theo, "r-", lw=2, label=f"Théorique N({mu}, {sigma**2})")
plt.title(f"TCL : N={N}, n={n}")
plt.xlabel("x")
plt.ylabel("Densité")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# Bloc 4 : Effet de n (nombre de variables sommées)
valeurs_n = [1, 2, 10, 100]
fig, axes = plt.subplots(2, 2, figsize=(10, 7))

for ax, n_test in zip(axes.ravel(), valeurs_n):
    ech_n = simulation_normale_tcl(mu, sigma, n_test, N)
    ax.hist(ech_n, bins=40, density=True, alpha=0.6, color="lightgreen", edgecolor="black")
    ax.plot(x, y_theo, "r-", lw=2)
    ax.set_title(f"n = {n_test}")
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()


# Effet de N (taille de l'échantillon) avec n = 100 fixé
valeurs_N = [100, 500, 2000, 10000]
fig, axes = plt.subplots(2, 2, figsize=(10, 7))

for ax, N_test in zip(axes.ravel(), valeurs_N):
    ech_N = simulation_normale_tcl(mu, sigma, n=100, N=N_test)
    ax.hist(ech_N, bins=40, density=True, alpha=0.6, color="lightcoral", edgecolor="black")
    ax.plot(x, y_theo, "r-", lw=2)
    ax.set_title(f"N = {N_test} (moy={np.mean(ech_N):.2f}, var={np.var(ech_N, ddof=1):.2f})")
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()



# --- Effet de mu et sigma (transformation affine de la loi normale) ---
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

# 1. Effet de mu (sigma fixé à 4)
mus_test = [0, 5, 10, 15]
x_mu = np.linspace(-15, 30, 500)
for m in mus_test:
    ech_m = simulation_normale_tcl(mu=m, sigma=4, n=100, N=10000)
    axes[0].hist(ech_m, bins=40, density=True, alpha=0.35, edgecolor="none", label=f"μ={m}")
    axes[0].plot(x_mu, norm.pdf(x_mu, loc=m, scale=4), lw=1.8)
axes[0].set_title("Effet de μ (σ = 4 fixé) : translation")
axes[0].set_xlabel("x")
axes[0].set_ylabel("Densité")
axes[0].legend()
axes[0].grid(alpha=0.3)

# 2. Effet de sigma (mu fixé à 5)
sigmas_test = [1, 2, 4, 8]
x_sig = np.linspace(-20, 30, 500)
for s in sigmas_test:
    ech_s = simulation_normale_tcl(mu=5, sigma=s, n=100, N=10000)
    axes[1].hist(ech_s, bins=40, density=True, alpha=0.35, edgecolor="none", label=f"σ={s}")
    axes[1].plot(x_sig, norm.pdf(x_sig, loc=5, scale=s), lw=1.8)
axes[1].set_title("Effet de σ (μ = 5 fixé) : dispersion / hauteur")
axes[1].set_xlabel("x")
axes[1].set_ylabel("Densité")
axes[1].legend()
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.show()