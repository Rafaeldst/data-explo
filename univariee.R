library(stringr)

Dataset_temp <- read.csv("FC26_20250921.csv")

Dataset <- Dataset_temp[Dataset_temp$player_positions != "GK", ]
#on enlève les goals

# Lister les noms des colonnes voulues avec c(...)
vars_quanti <- c("overall", "age", "height_cm", "weight_kg",
          "value_eur", "pace", "shooting", "passing", "dribbling",
          "defending", "physic")

poste_principale <- word(Dataset$player_positions, 1, sep = ",")

Dataset$categorie_poste <- "Attaquant"
# On remplace par "Defenseur" pour les lignes qui ont un poste défensif
Dataset$categorie_poste[poste_principale %in% c("CB", "LB", "RB", "LWB", "RWB")] <- "Defenseur"
Dataset$categorie_poste[poste_principale %in% c("CDM", "CM", "CAM", "LM", "RM")] <- "Milieu"

vars_quali <- c("categorie_poste", "preferred_foot", "league_level")

Dataset$categorie_poste = factor(Dataset$categorie_poste)
Dataset$preferred_foot  = factor(Dataset$preferred_foot)
Dataset$league_level    = factor(Dataset$league_level)


# analyse univariee quali
# --- 1. Catégorie de poste ---
eff_poste  <- table(Dataset$categorie_poste)
freq_poste <- round(prop.table(eff_poste) * 100, 2)
cbind(Effectif = eff_poste, Pourcentage = freq_poste)

# --- 2. Pied fort ---
eff_pied  <- table(Dataset$preferred_foot)
freq_pied <- round(prop.table(eff_pied) * 100, 2)
cbind(Effectif = eff_pied, Pourcentage = freq_pied)

# --- 3. Niveau de division ---
eff_ligue  <- table(Dataset$league_level)
freq_ligue <- round(prop.table(eff_ligue) * 100, 2)
cbind(Effectif = eff_ligue, Pourcentage = freq_ligue)

layout(matrix(1:1, 1, 1))

#création des camemberts
pie(eff_poste, main = "Repartition par poste", col = heat.colors(3),labels = paste(names(eff_poste), freq_poste, "%"))
pie(eff_pied,  main = "Repartition par pied fort", col = heat.colors(2),labels = paste(names(eff_pied), freq_pied, "%"))

#création du diagramme baton
barplot(eff_ligue, main = "Niveau de division", xlab = "Division", ylab = "Effectif",
        legend = TRUE, col = heat.colors(4))

# analyse univariee quanti

summary(Dataset[, vars_quanti])
round(sapply(Dataset[, vars_quanti], sd), 2)

# 1. Les 6 statistiques de jeu
layout(matrix(1:6, 2, 3))

hist(Dataset$pace,      main = "Pace",      xlab = "Note", ylab = "Effectif", col = "steelblue")
hist(Dataset$shooting,  main = "Shooting",  xlab = "Note", ylab = "Effectif", col = "steelblue")
hist(Dataset$passing,   main = "Passing",   xlab = "Note", ylab = "Effectif", col = "steelblue")
hist(Dataset$dribbling, main = "Dribbling", xlab = "Note", ylab = "Effectif", col = "steelblue")
hist(Dataset$defending, main = "Defending", xlab = "Note", ylab = "Effectif", col = "steelblue")
hist(Dataset$physic,    main = "Physic",    xlab = "Note", ylab = "Effectif", col = "steelblue")

# 2. Les 5 variables générales
layout(matrix(1:6, 2, 3))

hist(Dataset$overall,         main = "Overall",       xlab = "Note",       ylab = "Effectif", col = "steelblue")
hist(Dataset$age,             main = "Age",           xlab = "Ans",        ylab = "Effectif", col = "steelblue")
hist(Dataset$height_cm,       main = "Taille",        xlab = "cm",         ylab = "Effectif", col = "steelblue")
hist(Dataset$weight_kg,       main = "Poids",         xlab = "kg",         ylab = "Effectif", col = "steelblue")
hist(Dataset$value_eur / 1000000, main = "Valeur (M€)",   xlab = "Millions €", ylab = "Effectif", col = "steelblue")



# --- Boxplots (boîtes de Tukey) avec moyenne sur les variables générales ---
# 1. Les 6 statistiques de jeu
layout(matrix(1:6, 2, 3))

boxplot(Dataset$pace, main = "Pace", ylab = "Note", col = "pink")
points(mean(Dataset$pace), col = "blue", pch = 19)

boxplot(Dataset$shooting, main = "Shooting", ylab = "Note", col = "pink")
points(mean(Dataset$shooting), col = "blue", pch = 19)

boxplot(Dataset$passing, main = "Passing", ylab = "Note", col = "pink")
points(mean(Dataset$passing), col = "blue", pch = 19)

boxplot(Dataset$dribbling, main = "Dribbling", ylab = "Note", col = "pink")
points(mean(Dataset$dribbling), col = "blue", pch = 19)

boxplot(Dataset$defending, main = "Defending", ylab = "Note", col = "pink")
points(mean(Dataset$defending), col = "blue", pch = 19)

boxplot(Dataset$physic, main = "Physic", ylab = "Note", col = "pink")
points(mean(Dataset$physic), col = "blue", pch = 19)

# 2. Les 5 variables générales
layout(matrix(1:6, 2, 3))

boxplot(Dataset$overall, main = "Overall", ylab = "Note", col = "pink")
points(mean(Dataset$overall), col = "blue", pch = 19)

boxplot(Dataset$age, main = "Age", ylab = "Ans", col = "pink")
points(mean(Dataset$age), col = "blue", pch = 19)

boxplot(Dataset$height_cm, main = "Taille", ylab = "cm", col = "pink")
points(mean(Dataset$height_cm), col = "blue", pch = 19)

boxplot(Dataset$weight_kg, main = "Poids", ylab = "kg", col = "pink")
points(mean(Dataset$weight_kg), col = "blue", pch = 19)

boxplot(Dataset$value_eur / 1000000, main = "Valeur (M€)", ylab = "Millions €", col = "pink")
points(mean(Dataset$value_eur / 1000000), col = "blue", pch = 19)
