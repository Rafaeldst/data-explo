import numpy as np
import matplotlib.pyplot as plt


def lcg_simulation(a, c, m, x0, N=10000, nom="LCG", afficher_graph=True):
    """
    Simulation de la loi uniforme U(0, 1) par la méthode du générateur
    congruentiel linéaire (LCG) : X_{n+1} = (a * X_n + c) mod m, u_n = X_n / m.

    Paramètres
    ----------
    a, c, m : int
        Multiplicateur, incrément et module du LCG.
    x0 : int
        Graine (seed).
    N : int
        Taille de l'échantillon (par défaut 10000).
    nom : str
        Nom affiché dans les titres de graphiques.
    afficher_graph : bool
        Si True, affiche les graphiques de diagnostic.

    Retourne
    --------
    dict : échantillon, statistiques théoriques et empiriques, période estimée.
    """
    X = np.empty(N, dtype=np.int64)
    X[0] = x0
    for i in range(1, N):
        X[i] = (a * X[i - 1] + c) % m
    u = X / m

    # Statistiques théoriques de U(0, 1)
    esp_theo = 0.5
    var_theo = 1.0 / 12.0

    # Statistiques empiriques
    esp_emp = float(np.mean(u))
    var_emp = float(np.var(u, ddof=1))
    nb_uniques = int(np.unique(u).size)
    corr_lag1 = float(np.corrcoef(u[:-1], u[1:])[0, 1])

    if afficher_graph:
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        fig.suptitle(f"{nom}  (a={a}, c={c}, m={m}, x0={x0})", fontsize=12)

        # 1. Histogramme vs densité théorique f(x) = 1 sur [0, 1]
        axes[0].hist(u, bins=25, range=(0, 1), density=True,
                     edgecolor="black", alpha=0.7, label="Empirique")
        axes[0].axhline(1.0, color="red", linestyle="--", linewidth=2,
                        label="Théorique U(0,1)")
        axes[0].set_title("Histogramme de l'échantillon")
        axes[0].set_xlabel("u")
        axes[0].set_ylabel("Densité")
        axes[0].legend()

        # 2. Nuage de points (u_n, u_{n+1}) pour voir les corrélations/périodes
        axes[1].scatter(u[:2000], u[1:2001], s=8, alpha=0.5)
        axes[1].set_title("Couples consécutifs (u_n, u_{n+1})")
        axes[1].set_xlabel("u_n")
        axes[1].set_ylabel("u_{n+1}")
        axes[1].set_xlim(0, 1)
        axes[1].set_ylim(0, 1)

        plt.tight_layout()
        plt.show()

    return {
        "nom": nom,
        "echantillon": u,
        "esp_theo": esp_theo,
        "var_theo": var_theo,
        "esp_emp": esp_emp,
        "var_emp": var_emp,
        "nb_valeurs_uniques": nb_uniques,
        "corr_lag1": corr_lag1,
    }


def comparer_avec_numpy(N=10000):
    """
    Comparaison de la loi U(0, 1) entre :
    - Un mauvais LCG
    - Un bon LCG (Hull-Dobell vérifié)
    - Le générateur de NumPy (np.random.rand)
    """
    res_mauvais = lcg_simulation(
        a=5, c=4, m=64, x0=1, N=N, nom="Mauvais LCG"
    )
    res_bon = lcg_simulation(
        a=493827157, c=987654321, m=2**32, x0=42, N=N, nom="Bon LCG"
    )

    # Simulation NumPy
    u_np = np.random.rand(N)
    res_np = {
        "nom": "NumPy (rand)",
        "echantillon": u_np,
        "esp_theo": 0.5,
        "var_theo": 1.0 / 12.0,
        "esp_emp": float(np.mean(u_np)),
        "var_emp": float(np.var(u_np, ddof=1)),
        "nb_valeurs_uniques": int(np.unique(u_np).size),
        "corr_lag1": float(np.corrcoef(u_np[:-1], u_np[1:])[0, 1]),
    }

    # Affichage du tableau comparatif
    print(f"{'Générateur':<16} | {'E[U] (0.5)':>10} | {'Var (0.0833)':>12} | "
          f"{'Val. uniques':>12} | {'Corr(n,n+1)':>11}")
    print("-" * 73)
    for r in (res_mauvais, res_bon, res_np):
        print(f"{r['nom']:<16} | {r['esp_emp']:>10.5f} | {r['var_emp']:>12.5f} | "
              f"{r['nb_valeurs_uniques']:>12d} | {r['corr_lag1']:>11.5f}")

    return res_mauvais, res_bon, res_np

comparer_avec_numpy(N=10000)
