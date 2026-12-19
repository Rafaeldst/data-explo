import math
import numpy as np
import matplotlib.pyplot as plt

# groupe 8 partie 2 : simulation par méthode d'inversion

def generer_uniformes(N, methode="numpy", seed=42): # genere N nombres pseudo-aléatoires suivant la loi uniforme U(0, 1)
    if methode == "lcg":
        a, c, m = 493827157, 987654321, 2**32 # parametres du bon LCG de la partie 1 
        x = np.empty(N, dtype=np.int64)
        x[0] = (a * seed + c) % m
        for i in range(1, N): # genere les N-1 nombres en fonctions des precedents et de LCG
            x[i] = (a * x[i - 1] + c) % m
        return x / m
    np.random.seed(seed) # si pas LCG on rempli toujour meme facon
    return np.random.rand(N)

# loi discrete  Poisson(lambda = 7)  methode inversion

def simuler_poisson_inversion(lam=7, N=10000, generateur="numpy", seed=42, afficher_graph=True):
    U = generer_uniformes(N, methode=generateur, seed=seed)
    echantillon = np.empty(N, dtype=int)
    for i, u in enumerate(U): # inversion tableau
        k = 0 # initialise ou remet k à 0
        F = math.exp(-lam)  # F(0) = P(X = 0)
        while u > F: # Avance k tant que la probabilité cumulée F(k) n'a pas atteint u
            k += 1
            p_k = math.exp(-lam) * (lam**k) / math.factorial(k)
            F += p_k
        echantillon[i] = k
    esp_theo = lam # par def 
    var_theo = lam
    moy_emp = float(np.mean(echantillon))
    var_emp = float(np.var(echantillon, ddof=1))
    print(f"Poisson(lambda={lam}) - Inversion ({generateur}, N={N})")
    print(f"Espérance : théorique = {esp_theo:.4f} | empirique = {moy_emp:.4f}")
    print(f"Variance  : théorique = {var_theo:.4f} | empirique = {var_emp:.4f}\n")
    fig = None
    if afficher_graph:
        valeurs, effectifs = np.unique(echantillon, return_counts=True) # recup les dif k et leur nombre
        freq_emp = effectifs / N
        k_vals = np.arange(0, int(valeurs.max()) + 1) 
        prob_theo = [math.exp(-lam) * (lam**k) / math.factorial(k) for k in k_vals]
        fig, ax = plt.subplots(figsize=(9, 5)) #cree graph
        ax.bar(valeurs, freq_emp, width=0.6, alpha=0.6, color="steelblue", label="Fréquences empiriques") # graph baton empirique
        ax.plot(k_vals, prob_theo, "ro-", markersize=4, label=f"Probabilités théoriques Poisson({lam})") # droite point proba theorique
        ax.set_title(f"Simulation de Poisson({lam}) par inversion (N={N})")
        ax.set_xlabel("k")
        ax.set_ylabel("Probabilité / Fréquence")
        ax.legend()
        ax.grid(axis="y", linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.show()
    return {
        "echantillon": echantillon,
        "theorique": {"esperance": esp_theo, "variance": var_theo},
        "empirique": {"moyenne": moy_emp, "variance": var_emp},
        "figure": fig,
    }

# loi continue f(x) = 2 / x^3 sur [1, +infini [  methode inversion

def simuler_pareto_inversion(N=10000, generateur="numpy", seed=42, afficher_graph=True):
    U = generer_uniformes(N, methode=generateur, seed=seed)
    echantillon = 1.0 / np.sqrt(1.0 - U) # inversion tableau 
    esp_theo = 2.0 # par calcul
    var_theo = np.inf  # L'intégrale de 2/x sur [1, +inf[ diverge donc infini
    moy_emp = float(np.mean(echantillon))
    var_emp = float(np.var(echantillon, ddof=1))
    print(f"Loi continue f(x)=2/x^3 sur [1,+inf[ - Inversion ({generateur}, N={N})")
    print(f"Espérance : théorique = {esp_theo:.4f} | empirique = {moy_emp:.4f}")
    print(f"Variance  : théorique = +inf (non définie) | empirique = {var_emp:.4f}\n")
    fig = None
    if afficher_graph:
        x_min = float(echantillon.min())
        x_max = float(np.percentile(echantillon, 99.5)) # 99,5% pour que le graph ne soit plus lisible pas de valeur extreme
        x_grid = np.linspace(x_min, x_max, 500)
        f_theo = 2.0 / (x_grid ** 3)
        fig, ax = plt.subplots(figsize=(9, 5)) # cree graph
        ax.hist(echantillon, bins=60, range=(x_min, x_max), density=True, alpha=0.6, color="steelblue", edgecolor="white", label="Histogramme empirique",) # graph baton empirique
        ax.plot(x_grid, f_theo, "r-", linewidth=2, label=r"Densité théorique $f(x) = 2/x^3$") # droite point proba theorique
        ax.set_title(f"Simulation de f(x)=2/x^3 sur [1,+inf[ par inversion (N={N})")
        ax.set_xlabel("x")
        ax.set_ylabel("Densité")
        ax.legend()
        ax.grid(linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.show()

    return {
        "echantillon": echantillon,
        "theorique": {"esperance": esp_theo, "variance": var_theo},
        "empirique": {"moyenne": moy_emp, "variance": var_emp},
        "figure": fig,
    }

N_SIMUL = 10000
res_poisson = simuler_poisson_inversion(lam=7, N=N_SIMUL, generateur="lcg", seed=42)
res_pareto = simuler_pareto_inversion(N=N_SIMUL, generateur="lcg", seed=42)
