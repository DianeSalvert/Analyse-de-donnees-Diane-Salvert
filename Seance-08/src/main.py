#coding:utf8

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd
import scipy
import scipy.stats
import prince
import matplotlib.pyplot as plt

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding="utf-8") as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

# Question 1
print("Question 1 : Analyse en composantes principales")
# Analyse en composantes principales
# Question 1b
print("Question 1b")

# "Code ISO" : code ISO du territoire
# "Country" : territory name
# "État" : nom du territoire
# "Continent" : Continent
# "1949","1950","1951","1952","1953","1954","1955","1956","1957","1958","1959","1960","1961","1962","1963","1964","1965","1966","1967","1968","1969","1970","1971","1972","1973","1974","1975","1976","1977","1978","1979","1980","1981","1982","1983","1984","1985","1986","1987","1988","1989","1990","1991","1992","1993","1994","1995","1996","1997","1998","1999","2000","2001","2002","2003","2004","2005","2006","2007","2008","2009","2010","2011","2012","2013","2014","2015","2016","2017","2018","2019","2020","2021","2022","2023","2024","2025" : 77 colonnes des différentes années

donnees = ouvrirUnFichier("data/SIPRI-1949-2025.csv")
individus = donnees["Code ISO"]
donnees = donnees.drop(columns=["Code ISO"])
donnees = donnees.drop(columns=["Country"])
donnees = donnees.drop(columns=["État"])
donnees = donnees.drop(columns=["Continent"])
print(donnees.shape)

# Centrer-réduire
# Question 1c
print("Question 1c")

# Remplacement des NaN par 0
donnees = donnees.fillna(0)
scaler = StandardScaler()
donnees_cr = scaler.fit_transform(donnees)

# ACP
pca = PCA(n_components=77)
pca.fit(donnees_cr)

# Question 1d
print("Question 1d")

# Affichage de l'A.C.P.
print(pca)
facteurs = []
for i in range(77):
    facteurs.append("F" + str(i + 1))

# Variance expliquée
# Question 1e
print("Question 1e")

# print(pca.explained_variance_)
print(pca.explained_variance_)
# Variance expliquée en pourcentage
print(pca.explained_variance_ratio_ * 100)
# Calcul des valeurs propres
n = donnees.shape[0]
valeurs_propres = pca.explained_variance_ * (n - 1) / n
print(valeurs_propres)

# Question 1f
print("Question 1f")

resultat = pd.DataFrame(pca.components_, index=facteurs, columns=donnees.columns)
print(resultat)

# Coordonnées des individus
# Question 1g
print("Question 1g")

coord_individus = pd.DataFrame(pca.transform(donnees_cr), index=individus, columns=facteurs)
print(coord_individus)

# Visualisation des individus

plt.figure(figsize=(10, 8))
plt.scatter(coord_individus["F1"], coord_individus["F2"])
for i in range(n):
    plt.annotate(individus[i], (coord_individus["F1"].iloc[i], coord_individus["F2"].iloc[i]), fontsize=7)
plt.axhline(0, color="grey")
plt.axvline(0, color="grey")
plt.xlabel("F1")
plt.ylabel("F2")
plt.title("A.C.P. : mapping des individus")
plt.savefig("Graphiques/acp_individus.png")
plt.close()

# Contribution des individus
# Question 1h
print("Question 1h")

print("Question 1h")
contributions = coord_individus ** 2 / (coord_individus ** 2).sum() * 100
noms_ctr = []
for i in range(77):
    noms_ctr.append("CTR_F" + str(i + 1))
contributions.columns = noms_ctr
print(contributions)

# Qualité de représentation (cosinus carré) des individus

cosinus2 = (coord_individus ** 2).div((coord_individus ** 2).sum(axis=1), axis=0)
noms_cos = []
for i in range(77):
    noms_cos.append("COS2_F" + str(i + 1))
cosinus2.columns = noms_cos
print(cosinus2)

# Coordonnées des variables : cercle de corrélation
# Question 1i
print("Question 1i")

# Racine carrée des valeurs propres
racine_vp = np.sqrt(valeurs_propres)

# Matrice vide pour avoir les coordonnées
coord_variables = np.zeros((77, 77))
for k in range(77):
    coord_variables[:, k] = pca.components_[k] * racine_vp[k]

# Création d'un DataFrame
coord_variables = pd.DataFrame(coord_variables, index=donnees.columns, columns=facteurs)
print(coord_variables)

# Visualisation du cercle de corrélation
plt.figure(figsize=(8, 8))
angle = np.linspace(0, 2 * np.pi, 100)
plt.plot(np.cos(angle), np.sin(angle), color="grey")
for annee in coord_variables.index:
    plt.arrow(0, 0, coord_variables.loc[annee, "F1"], coord_variables.loc[annee, "F2"], color="steelblue")
plt.axhline(0, color="grey")
plt.axvline(0, color="grey")
plt.xlabel("F1")
plt.ylabel("F2")
plt.title("A.C.P. : cercle de corrélation")
plt.savefig("Graphiques/acp_cercle_correlation.png")
plt.close()

# Question 2
print("Question 2 : Analyse factorielle de correspondances multiples")
# Analyse factorielle de correspondances multiples
# Question 2a

chiens = ouvrirUnFichier("data/chiens.csv")

# Question 2b

races = chiens["Race"]
variables = chiens[["Taille", "Poids", "Vitesse", "Intelligence", "Affection", "Agressivité", "Fonction", "Origine"]]

# Question 2c
print("Question 2c")
# Calcul du tableau disjonctif complet

tdc = pd.get_dummies(variables)
print(tdc)

# Question 2d
print("Question 2d")

acm = prince.MCA(n_components=8, one_hot=False)
acm = acm.fit(tdc)

# Question 2e
print("Question 2e")

# Calcul des valeurs propres
print(acm.eigenvalues_)

# Question 2f
print("Question 2f")

# Coordonnées des lignes et des colonnes
coord_lignes = acm.row_coordinates(tdc)
coord_lignes.index = races
coord_colonnes = acm.column_coordinates(tdc)
print(coord_lignes)
print(coord_colonnes)

# Question 2g
print("Question 2g")

# Visualiser les deux premiers facteurs
plt.figure(figsize=(12, 9))
plt.scatter(coord_lignes[0], coord_lignes[1], color="steelblue")
for i in range(len(coord_lignes)):
    plt.annotate(coord_lignes.index[i], (coord_lignes[0].iloc[i], coord_lignes[1].iloc[i]), color="steelblue", fontsize=8)
plt.scatter(coord_colonnes[0], coord_colonnes[1], color="firebrick", marker="^")
for i in range(len(coord_colonnes)):
    plt.annotate(coord_colonnes.index[i], (coord_colonnes[0].iloc[i], coord_colonnes[1].iloc[i]), color="firebrick", fontsize=8)
plt.axhline(0, color="grey")
plt.axvline(0, color="grey")
plt.xlabel("F1")
plt.ylabel("F2")
plt.title("A.C.M. : mapping des races (bleu) et des modalités (rouge)")
plt.savefig("Graphiques/acm_mapping.png")
plt.close()

# Question 2h
print("Question 2h")
cos2_lignes = acm.row_cosine_similarities(tdc)
cos2_lignes.index = races
cos2_colonnes = acm.column_cosine_similarities(tdc)
print(cos2_lignes)
print(cos2_colonnes)

# Calculer la contribution de l'A.C.M. avec `Prince` des lignes
nb_lignes = len(coord_lignes)
contrib_lignes = coord_lignes ** 2 / (nb_lignes * acm.eigenvalues_) * 100
print(contrib_lignes)

# Calculer la contribution de l'A.C.M. avec `Prince` des colonnes
poids = tdc.sum() / (nb_lignes * variables.shape[1])
contrib_colonnes = (coord_colonnes ** 2).mul(poids, axis=0) / acm.eigenvalues_ * 100
print(contrib_colonnes)

# Question bonus
print("Question bonus")
