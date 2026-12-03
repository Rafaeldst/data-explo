#À LA SUITE DU CODE UNIVARIÉE




#1. QUANTI / QUANTI : Corrélation et Régression linéaire

# Matrice de corrélation pour repérer les liens forts (entre -1 et 1)
mat_cor <- round(cor(Dataset[, vars_quanti], use = "complete.obs"), 2)
print(mat_cor)

# Régression linéaire : Poids en fonction de la Taille (r = 0.76)
plot(Dataset$height_cm, Dataset$weight_kg,
     main = "Poids en fonction de la taille",
     xlab = "Taille (cm)", ylab = "Poids (kg)",
     pch = 16, col = rgb(0.2, 0.4, 0.6, 0.3))

modele_physique <- lm(weight_kg ~ height_cm, data = Dataset)
summary(modele_physique) # Donne l'équation de la droite et le R²
abline(modele_physique, col = "red", lwd = 2)

# Vérification des résidus (doivent être répartis au hasard autour de 0)
plot(Dataset$height_cm, modele_physique$residuals,
     main = "Résidus du modèle Poids ~ Taille",
     xlab = "Taille (cm)", ylab = "Résidus",
     pch = 16, col = rgb(0.2, 0.4, 0.6, 0.3))
abline(h = 0, col = "red", lwd = 2)


#2. QUANTI / QUALI : Comparaison de groupes (Boîtes à moustaches) 

# Moyennes des statistiques par catégorie de poste
aggregate(cbind(overall, shooting, passing, dribbling, defending, physic) ~ categorie_poste,
          data = Dataset, FUN = mean)

# 4 graphiques côte à côte pour voir l'impact du poste et de la division
layout(matrix(1:4, 2, 2))
boxplot(shooting ~ categorie_poste, data = Dataset, main = "Tir selon le poste", col = heat.colors(3))
boxplot(defending ~ categorie_poste, data = Dataset, main = "Défense selon le poste", col = heat.colors(3))
boxplot(physic ~ categorie_poste, data = Dataset, main = "Physique selon le poste", col = heat.colors(3))
boxplot(overall ~ league_level, data = Dataset, main = "Note globale selon la division", col = terrain.colors(5))
layout(matrix(1:1, 1, 1))


#3. QUALI / QUALI : Tableau croisé et profils

# Tableau de contingence : Poste vs Pied fort
tab_poste_pied <- table(Dataset$categorie_poste, Dataset$preferred_foot)
addmargins(tab_poste_pied) # Effectifs + totaux

# Pourcentages par ligne (part de gauchers/droitiers dans chaque poste)
prop_lignes <- round(prop.table(tab_poste_pied, margin = 1) * 100, 2)
print(prop_lignes)

# Graphique en barres empilées
barplot(t(prop_lignes), beside = FALSE,
        main = "Répartition du pied fort selon le poste (%)",
        xlab = "Poste", ylab = "Pourcentage",
        col = c("coral", "steelblue"),
        legend.text = colnames(prop_lignes))

# Test du Khi-deux (p-value < 0.05 = les deux variables sont liées)
chisq.test(tab_poste_pied)
