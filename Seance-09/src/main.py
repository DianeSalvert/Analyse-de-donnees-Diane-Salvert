#coding:utf8

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import statsmodels.api as sm
from statsmodels.regression.linear_model import OLS
import scipy
import scipy.stats
import math

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding = "utf-8") as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

# Question 1
print("Question 1")
tableauTemperature = ouvrirUnFichier("C:\\M1 GEOPO-GEOINT\\Analyse_de_donnees_exercices\\Seance-09\\src\\data\\temperature.csv")

# Question 1 - Premier tiret
print("Question 1 - Premier tiret")
matriceCorrélationTemperature = tableauTemperature.corr(numeric_only = True)
print(matriceCorrélationTemperature)

# Question 1 - Deuxième tiret
print("Question 1 - Deuxième tiret")
statistiquesDescriptivesTemperature = tableauTemperature.describe()
print(statistiquesDescriptivesTemperature)

# Question 1 - Troisième tiret
print("Question 1 - Troisième tiret")
colonneVille = tableauTemperature["Ville"]
colonneTempératureEnJanvier = tableauTemperature["Température_en_janvier"]
tableauVariablesExplicativesTemperature = tableauTemperature[["Latitude", "Longitude", "Altitude"]]
print(colonneVille)
print(colonneTempératureEnJanvier)
print(tableauVariablesExplicativesTemperature)

# Question 1 - Quatrième tiret
print("Question 1 - Quatrième tiret")
tableauVariablesExplicativesAvecConstanteTemperature = sm.add_constant(tableauVariablesExplicativesTemperature)
modèleRégressionTemperature = OLS(colonneTempératureEnJanvier, tableauVariablesExplicativesAvecConstanteTemperature)
résultatRégressionTemperature = modèleRégressionTemperature.fit()

# Question 1 - Cinquième tiret
print("Question 1 - Cinquième tiret")
coefficientsRégressionTemperature = résultatRégressionTemperature.params
coefficientDéterminationTemperature = résultatRégressionTemperature.rsquared
coefficientDéterminationCorrigéTemperature = résultatRégressionTemperature.rsquared_adj
pValuesRégressionTemperature = résultatRégressionTemperature.pvalues
résuméRégressionTemperature = résultatRégressionTemperature.summary()
print(coefficientsRégressionTemperature)
print(coefficientDéterminationTemperature)
print(coefficientDéterminationCorrigéTemperature)
print(pValuesRégressionTemperature)
print(résuméRégressionTemperature)

# Question 1 - Sixième tiret
print("Question 1 - Sixième tiret")
modèleSklearnTemperature = LinearRegression()
modèleSklearnTemperature.fit(tableauVariablesExplicativesTemperature, colonneTempératureEnJanvier)
coefficientsSklearnTemperature = modèleSklearnTemperature.coef_
constanteSklearnTemperature = modèleSklearnTemperature.intercept_
print(coefficientsSklearnTemperature)
print(constanteSklearnTemperature)

# Question 1 - Septième tiret
print("Question 1 - Septième tiret")
print("Voir le rapport")

# Question 2
print("Question 2")
tableauGéomarketing = ouvrirUnFichier("C:\\M1 GEOPO-GEOINT\\Analyse_de_donnees_exercices\\Seance-09\\src\\data\\geomarketing.csv")

# Question 2 - Premier tiret
print("Question 2 - Premier tiret")
colonneChiffreAffaires = tableauGéomarketing["ca"]
listeVariablesSignificativesACP = ["surface_totale", "potentiel_Z20", "nb_primaire_Z10", "nb_primaire_Z20", "nb_gsa_Z10", "nb_pharmacie_Z5", "nb_conc2_Z10", "nb_conc2_Z20", "P10_POP_Z15", "P10_MEN_Z10"]
tableauVariablesSignificativesGéomarketing = tableauGéomarketing[listeVariablesSignificativesACP]
print(colonneChiffreAffaires)
print(tableauVariablesSignificativesGéomarketing)

# Question 2 - Deuxième tiret
print("Question 2 - Deuxième tiret")
tableauVariablesSignificativesAvecConstanteGéomarketing = sm.add_constant(tableauVariablesSignificativesGéomarketing)
modèleRégressionGéomarketing = OLS(colonneChiffreAffaires, tableauVariablesSignificativesAvecConstanteGéomarketing)
résultatRégressionGéomarketing = modèleRégressionGéomarketing.fit()

# Question 2 - Troisième tiret
print("Question 2 - Troisième tiret")
coefficientsRégressionGéomarketing = résultatRégressionGéomarketing.params
coefficientDéterminationGéomarketing = résultatRégressionGéomarketing.rsquared
coefficientDéterminationCorrigéGéomarketing = résultatRégressionGéomarketing.rsquared_adj
pValuesRégressionGéomarketing = résultatRégressionGéomarketing.pvalues
résuméRégressionGéomarketing = résultatRégressionGéomarketing.summary()
print(coefficientsRégressionGéomarketing)
print(coefficientDéterminationGéomarketing)
print(coefficientDéterminationCorrigéGéomarketing)
print(pValuesRégressionGéomarketing)
print(résuméRégressionGéomarketing)

# Question 2 - Quatrième tiret
print("Question 2 - Quatrième tiret")
tableauToutesVariablesExplicativesGéomarketing = tableauGéomarketing.drop(columns = ["enseigne", "ca"])
tableauToutesVariablesAvecConstanteGéomarketing = sm.add_constant(tableauToutesVariablesExplicativesGéomarketing)
modèleRégressionCompletGéomarketing = OLS(colonneChiffreAffaires, tableauToutesVariablesAvecConstanteGéomarketing)
résultatRégressionCompletGéomarketing = modèleRégressionCompletGéomarketing.fit()
coefficientDéterminationCompletGéomarketing = résultatRégressionCompletGéomarketing.rsquared
coefficientDéterminationCorrigéCompletGéomarketing = résultatRégressionCompletGéomarketing.rsquared_adj
pValuesRégressionCompletGéomarketing = résultatRégressionCompletGéomarketing.pvalues
résuméRégressionCompletGéomarketing = résultatRégressionCompletGéomarketing.summary()
print(coefficientDéterminationCompletGéomarketing)
print(coefficientDéterminationCorrigéCompletGéomarketing)
print(pValuesRégressionCompletGéomarketing)
print(résuméRégressionCompletGéomarketing)