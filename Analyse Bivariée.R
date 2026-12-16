# À LA SUITE DU CODE UNIVARIÉE


# 1. QUANTI / QUANTI : Corrélation et Régression linéaire


# Matrice de corrélation globale (sert de base directe à l'ACP)
mat_cor <- round(cor(Dataset[, vars_quanti], use = "complete.obs"), 2)
print(mat_cor)

# --- Cas A : Gabarit physique (Poids en fonction de la Taille) ---
cor.test(Dataset$height_cm, Dataset$weight_kg) # Validation statistique (p-value)

modele_physique <- lm(weight_kg ~ height_cm, data = Dataset)
summary(modele_physique)

layout(matrix(1:2, 1, 2))
plot(Dataset$height_cm, Dataset$weight_kg,
     main = "Poids en fonction de la taille",
     xlab = "Taille (cm)", ylab = "Poids (kg)",
     pch = 16, col = rgb(0.2, 0.4, 0.6, 0.3))
abline(modele_physique, col = "red", lwd = 2)

plot(Dataset$height_cm, modele_physique$residuals,
     main = "Résidus (Poids ~ Taille)",
     xlab = "Taille (cm)", ylab = "Résidus",
     pch = 16, col = rgb(0.2, 0.4, 0.6, 0.3))
abline(h = 0, col = "red", lwd = 2)
layout(matrix(1:1, 1, 1))

# --- Cas B : Performance technique (Note globale en fonction de la Passe) ---
# Permet d'illustrer la Dim 1 de l'ACP (niveau global et qualité technique)
cor.test(Dataset$passing, Dataset$overall)

modele_tech <- lm(overall ~ passing, data = Dataset)
summary(modele_tech)

plot(Dataset$passing, Dataset$overall,
     main = "Note globale (Overall) selon la qualité de passe",
     xlab = "Passing", ylab = "Overall",
     pch = 16, col = rgb(0.1, 0.6, 0.3, 0.3))
abline(modele_tech, col = "red", lwd = 2)


# 2. QUANTI / QUALI : Comparaison de groupes (Boxplots + ANOVA)


# Moyennes des statistiques par catégorie de poste
aggregate(cbind(overall, shooting, passing, dribbling, defending, physic) ~ categorie_poste,
          data = Dataset, FUN = mean)

# 4 graphiques côte à côte pour visualiser les profils par poste et division
layout(matrix(1:4, 2, 2))
boxplot(shooting ~ categorie_poste, data = Dataset, main = "Tir selon le poste", col = heat.colors(3))
boxplot(defending ~ categorie_poste, data = Dataset, main = "Défense selon le poste", col = heat.colors(3))
boxplot(physic ~ categorie_poste, data = Dataset, main = "Physique selon le poste", col = heat.colors(3))
boxplot(overall ~ league_level, data = Dataset, main = "Note globale selon la division", col = terrain.colors(4))
layout(matrix(1:1, 1, 1))

# Tests ANOVA pour prouver que les différences de moyennes sont significatives (p < 0.05)
summary(aov(shooting ~ categorie_poste, data = Dataset))
summary(aov(defending ~ categorie_poste, data = Dataset))
summary(aov(physic ~ categorie_poste, data = Dataset))
summary(aov(overall ~ league_level, data = Dataset))


# 3. QUALI / QUALI : Tableaux croisés, profils et Test du Khi-deux


# --- Cas A : Poste vs Pied fort ---
tab_poste_pied <- table(Dataset$categorie_poste, Dataset$preferred_foot)
addmargins(tab_poste_pied)

prop_lignes_pied <- round(prop.table(tab_poste_pied, margin = 1) * 100, 2)
print(prop_lignes_pied)

barplot(t(prop_lignes_pied), beside = FALSE,
        main = "Répartition du pied fort selon le poste (%)",
        xlab = "Poste", ylab = "Pourcentage",
        col = c("coral", "steelblue"),
        legend.text = colnames(prop_lignes_pied))

chisq.test(tab_poste_pied)

# --- Cas B : Poste vs Niveau de division ---
tab_poste_ligue <- table(Dataset$categorie_poste, Dataset$league_level)
addmargins(tab_poste_ligue)

prop_lignes_ligue <- round(prop.table(tab_poste_ligue, margin = 1) * 100, 2)
print(prop_lignes_ligue)

barplot(t(prop_lignes_ligue), beside = TRUE,
        main = "Répartition des divisions selon le poste (%)",
        xlab = "Poste", ylab = "Pourcentage",
        col = terrain.colors(4),
        legend.text = paste("Div", colnames(prop_lignes_ligue)))

chisq.test(tab_poste_ligue)
