library(stringr)
library(FactoMineR)

# IMPORTATION ET PREPARATION DES DONNEES
Dataset_temp <- read.csv("FC26_20250921.csv")
Dataset <- Dataset_temp[Dataset_temp$player_positions != "GK", ]

vars_quanti <- c("overall", "age", "height_cm", "weight_kg",
                 "value_eur", "pace", "shooting", "passing", "dribbling",
                 "defending", "physic")

poste_principale <- word(Dataset$player_positions, 1, sep = ",")
Dataset$categorie_poste <- "Attaquant"
Dataset$categorie_poste[poste_principale %in% c("CB", "LB", "RB", "LWB", "RWB")] <- "Defenseur"
Dataset$categorie_poste[poste_principale %in% c("CDM", "CM", "CAM", "LM", "RM")] <- "Milieu"
Dataset$categorie_poste <- factor(Dataset$categorie_poste)

# --- ACP NORMEE ---
donnees_acp <- Dataset[, vars_quanti]

acp_fc26 <- PCA(donnees_acp, scale.unit = TRUE, graph = FALSE)

acp_fc26$eig

par(mfrow = c(1, 1))
barplot(acp_fc26$eig[, 2],
        main = "Pourcentage d'inertie par composante",
        xlab = "Composantes principales",
        ylab = "% d'inertie")

plot.PCA(acp_fc26, choix = "var", axes = c(1, 2))
plot.PCA(acp_fc26, choix = "ind", axes = c(1, 2))

acp_fc26$var$coord
acp_fc26$var$cos2
acp_fc26$var$contrib

head(acp_fc26$ind$coord)
head(acp_fc26$ind$cos2)
head(acp_fc26$ind$contrib)

# CLUSTERING : K-MEANS
donnees_norm <- scale(Dataset[, vars_quanti])

valeurs_k <- 2:7
r2_kmeans <- numeric(length(valeurs_k))

for (i in seq_along(valeurs_k)) {
  k_courant <- valeurs_k[i]
  cl_test <- kmeans(donnees_norm, centers = k_courant, nstart = 5)
  r2_kmeans[i] <- cl_test$betweenss / cl_test$totss
}

plot(valeurs_k, r2_kmeans, type = "b",
     main = "R^2 en fonction du nombre de clusters k",
     xlab = "Nombre de clusters (k)",
     ylab = "R^2")

k_choisi <- 3
set.seed(123)
cl_kmeans <- kmeans(donnees_norm, centers = k_choisi, nstart = 5)

cl_kmeans$size
cl_kmeans$centers
cl_kmeans$betweenss / cl_kmeans$totss

Dataset$cluster_kmeans <- factor(cl_kmeans$cluster)

plot(donnees_norm[, c("overall", "value_eur")], col = cl_kmeans$cluster,
     main = "k-means : overall et value_eur (normalisés)")

plot(acp_fc26$ind$coord[, 1], acp_fc26$ind$coord[, 2],
     col = cl_kmeans$cluster,
     xlab = "Dim 1", ylab = "Dim 2",
     main = "Clusters k-means projetés sur le plan de l'ACP")

aggregate(Dataset[, vars_quanti], by = list(Cluster = Dataset$cluster_kmeans), FUN = mean)
table(Dataset$cluster_kmeans, Dataset$categorie_poste)

# CLUSTERING : CAH
set.seed(123)
taille_ech <- min(1500, nrow(donnees_norm))
ech <- sample(1:nrow(donnees_norm), taille_ech)

d_cah <- dist(donnees_norm[ech, ], method = "euclidean")
cah_fc26 <- hclust(d_cah, method = "ward.D2")

plot(cah_fc26$height, type = "b",
     main = "Évolution des indices d'agrégation (Ward)",
     xlab = "Étape", ylab = "Hauteur")

plot(cah_fc26, labels = FALSE,
     main = "Dendrogramme CAH (distance euclidienne, Ward)")
rect.hclust(cah_fc26, k = k_choisi)

groupes_cah <- cutree(cah_fc26, k = k_choisi)
table(groupes_cah)

