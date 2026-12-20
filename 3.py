import numpy as np
import matplotlib.pyplot as plt

mu, sigma = 5, 4
N = 10000
n = 100

# Loi simulée : normale N(mu, sigma^2)
# Méthode : TCL (somme de n variables U(0,1), d'espérance 1/2 et de variance 1/12,
# centrée réduite puis transformation affine mu + sigma * Z_n)
def simulation_normale_tcl(mu, sigma, n, N):
    X = np.random.rand(N, n)
    S_n = np.sum(X, axis=1)
    Z_n = (S_n - n * 0.5) / np.sqrt(n / 12)
    return mu + sigma * Z_n

# Comparaison numérique
# Loi simulée : normale N(mu, sigma^2) - Méthode : TCL
# Compare les valeurs théoriques et empiriques et trace l'histogramme avec la densité théorique
def comparaison(mu,sigma,n,N):
    ech = simulation_normale_tcl(mu, sigma, n, N)
    theo = [mu, sigma**2, sigma]
    emp = [np.mean(ech), np.var(ech), np.std(ech)]
    print(f"Moyenne    -> Théorique : {mu:.4f} | Empirique : {np.mean(ech):.4f}")
    print(f"Variance   -> Théorique : {sigma**2:.4f} | Empirique : {np.var(ech):.4f}")
    print(f"Écart-type -> Théorique : {sigma:.4f} | Empirique : {np.std(ech):.4f}")

    x = np.linspace(mu - 4*sigma, mu + 4*sigma, 500)
    y_theo = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    fig = plt.figure(figsize=(7, 4.5))
    plt.hist(ech, bins=50, density=True, alpha=0.6, color="skyblue", edgecolor="black", label="Empirique")
    plt.plot(x, y_theo, "r-", lw=2, label=f"Théorique N({mu}, {sigma**2})")
    plt.title(f"TCL : N={N}, n={n}")
    plt.xlabel("x")
    plt.ylabel("Densité")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()
    
    return ech, theo, emp, fig

# Effet de n
# Loi simulée : normale N(mu, sigma^2) - Méthode : TCL
# Compare les histogrammes pour différentes valeurs de n
def effet_n(mu,sigma,valeurs_n,N):
    x = np.linspace(mu - 4*sigma, mu + 4*sigma, 500)
    y_theo = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    theo = [mu, sigma**2, sigma]
    echantillons, emp = [], []
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    cases = [axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]]
    for i in range(4):
        ech_n = simulation_normale_tcl(mu, sigma, valeurs_n[i], N)
        echantillons.append(ech_n)
        emp.append([np.mean(ech_n), np.var(ech_n), np.std(ech_n)])
        cases[i].hist(ech_n, bins=40, density=True, alpha=0.6, color="lightgreen", edgecolor="black")
        cases[i].plot(x, y_theo, "r", lw=2)
        cases[i].set_title(f"n = {valeurs_n[i]}")
        cases[i].grid(alpha=0.3)

    plt.tight_layout()
    plt.show()
    return echantillons, theo, emp, fig

# Effet de N
# Loi simulée : normale N(mu, sigma^2) - Méthode : TCL
# Compare les histogrammes pour différentes tailles d'échantillon N
def effet_N(mu,sigma,n,valeurs_N):
    x = np.linspace(mu - 4*sigma, mu + 4*sigma, 500)
    y_theo = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)
    theo = [mu, sigma**2, sigma]
    echantillons, emp = [], []
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    cases_N = [axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1]]

    for i in range(4):
        ech_N = simulation_normale_tcl(mu, sigma, n, valeurs_N[i])
        echantillons.append(ech_N)
        emp.append([np.mean(ech_N), np.var(ech_N), np.std(ech_N)])
        cases_N[i].hist(ech_N, bins=40, density=True, alpha=0.6, color="lightcoral", edgecolor="black")
        cases_N[i].plot(x, y_theo, "r", lw=2)
        cases_N[i].set_title(f"N={valeurs_N[i]}")
        cases_N[i].grid(alpha=0.3)

    plt.tight_layout()
    plt.show()
    return echantillons, theo, emp, fig


# Effet de mu et sigma
# Loi simulée : normale N(mu, sigma^2) - Méthode : TCL
# Compare les histogrammes pour différentes valeurs de mu (sigma fixé) puis de sigma (mu fixé)
def effet_mu_sigma(mu,sigma,n,N,valeurs_mu,valeurs_sigma):
    echantillons_mu, theo_mu, emp_mu = [], [], []
    echantillons_sigma, theo_sigma, emp_sigma = [], [], []
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    x_mu = np.linspace(-15, 30, 500)
    for m in valeurs_mu:
        ech_m = simulation_normale_tcl(m, sigma, n, N)
        echantillons_mu.append(ech_m)
        theo_mu.append([m, sigma**2, sigma])
        emp_mu.append([np.mean(ech_m), np.var(ech_m), np.std(ech_m)])
        courbe_m = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_mu - m) / sigma) ** 2)
        axes[0].hist(ech_m, bins=40, density=True, alpha=0.35, label=f"μ={m}")
        axes[0].plot(x_mu, courbe_m, lw=1.8)
    axes[0].set_title(f"Effet de μ (σ={sigma})")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    x_sig = np.linspace(-20, 30, 500)
    for s in valeurs_sigma:
        ech_s = simulation_normale_tcl(mu, s, n, N)
        echantillons_sigma.append(ech_s)
        theo_sigma.append([mu, s**2, s])
        emp_sigma.append([np.mean(ech_s), np.var(ech_s), np.std(ech_s)])
        courbe_s = (1 / (s * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x_sig - mu) / s) ** 2)
        axes[1].hist(ech_s, bins=40, density=True, alpha=0.35, label=f"σ={s}")
        axes[1].plot(x_sig, courbe_s, lw=1.8)
    axes[1].set_title(f"Effet de σ (μ={mu})")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    plt.tight_layout()
    plt.show()
    return echantillons_mu, echantillons_sigma, theo_mu, theo_sigma, emp_mu, emp_sigma, fig

comparaison(mu,sigma,n,N)
effet_n(mu,sigma,[1, 2, 10, 100],N)
effet_N(mu,sigma,n,[100, 500, 2000, 10000])
effet_mu_sigma(mu,sigma,n,N,[0, 5, 10, 15],[1, 2, 4, 8])
