#coding:utf8

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy
import scipy.stats
import math
import os

def ouvrirUnFichier(nom):
    with open(nom, "r", encoding='utf-8') as fichier:
        contenu = pd.read_csv(fichier)
    return contenu

def conversionLog(liste):
    log = []
    for element in liste:
        log.append(math.log(element))
    return log

def ordreDecroissant(liste):
    liste.sort(reverse = True)
    return liste

def ordrePopulation(pop, etat):
    ordrepop = []
    for element in range(0, len(pop)):
        if np.isnan(pop[element]) == False:
            ordrepop.append([float(pop[element]), etat[element]])
    ordrepop = ordreDecroissant(ordrepop)
    for element in range(0, len(ordrepop)):
        ordrepop[element] = [element + 1, ordrepop[element][1]]
    return ordrepop

def classementPays(ordre1, ordre2):
    classement = []
    if len(ordre1) <= len(ordre2):
        for element1 in range(0, len(ordre2) - 1):
            for element2 in range(0, len(ordre1) - 1):
                if ordre2[element1][1] == ordre1[element2][1]:
                    classement.append([ordre1[element2][0], ordre2[element1][0], ordre1[element2][1]])
    else:
        for element1 in range(0, len(ordre1) - 1):
            for element2 in range(0, len(ordre2) - 1):
                if ordre2[element2][1] == ordre1[element1][1]:
                    classement.append([ordre1[element1][0], ordre2[element2][0], ordre1[element][1]])
    return classement

def colonneNumerique(donnees, colonne):
    return list(pd.to_numeric(donnees[colonne], errors="coerce"))

# Question 2
print("Question 2")

sipri = ouvrirUnFichier("C:\M1 GEOPO-GEOINT\Analyse_de_donnees_exercices\Seance_05\src\data\SIPRI-1949-2025.csv")
print(sipri)

# Question 3
print("Question 3")

# "Code ISO" : code ISO du territoire
# "Country" : territory name
# "État" : nom du territoire
# "Continent" : Continent
# "1949","1950","1951","1952","1953","1954","1955","1956","1957","1958","1959","1960","1961","1962","1963","1964","1965","1966","1967","1968","1969","1970","1971","1972","1973","1974","1975","1976","1977","1978","1979","1980","1981","1982","1983","1984","1985","1986","1987","1988","1989","1990","1991","1992","1993","1994","1995","1996","1997","1998","1999","2000","2001","2002","2003","2004","2005","2006","2007","2008","2009","2010","2011","2012","2013","2014","2015","2016","2017","2018","2019","2020","2021","2022","2023","2024","2025" : 77 colonnes des différentes années

depenses_brutes = list(sipri["2025"])
depenses = []
for valeur in depenses_brutes:
    if np.isnan(valeur) == False and valeur != 0.0:
        depenses.append(float(valeur))

print("Nombre d'États avec une dépense militaire non nulle en 2025 :", len(depenses))

# Question 4
print("Question 4")

depenses = ordreDecroissant(depenses)
print("Les 5 plus grandes dépenses (milliards USD courants) :", depenses[:5])
print("La plus petite dépense :", depenses[-1])

# Question 5
print("Question 5")

rangs = list(range(1, len(depenses) + 1))

os.makedirs("src/img", exist_ok = True)

plt.figure(figsize = (8, 6))
plt.plot(rangs, depenses, "o", markersize = 3)
plt.xlabel("Rang")
plt.ylabel("Dépenses militaires 2025 (milliards USD courants)")
plt.title("Loi rang-taille des dépenses militaires en 2025")
plt.savefig("src/img/Rang-taille-depenses-militaires-2025.png", dpi = 150, bbox_inches = "tight")
plt.close()

# Question 6
print("Question 6")

log_rangs = conversionLog(rangs)
log_depenses = conversionLog(depenses)

plt.figure(figsize = (8, 6))
plt.plot(log_rangs, log_depenses, "o", markersize = 3)
plt.xlabel("log(rang)")
plt.ylabel("log(dépenses militaires 2025)")
plt.title("Loi rang-taille des dépenses militaires en 2025 (axes logarithmiques)")
plt.savefig("src/img/Rang-taille-depenses-militaires-2025-log.png", dpi = 150, bbox_inches = "tight")
plt.close()

# Question 7
print("Question 7")
# Mettre ici votre réponse argumentée
# Non, pas sur cette série seule. Un test sur les rangs (Spearman, Kendall) compare DEUX classements d'un même ensemble d'objets. Ici, on n'a qu'une seule variable : le rang est simplement obtenu en triant les valeurs, donc la relation entre le rang et la valeur est mécanique (strictement décroissante). Le rho de Spearman vaudrait exactement -1 par construction, ce qui n'apprend rien.
# Un test sur les rangs devient possible si l'on dispose d'un second classement des mêmes États (les dépenses d'une autre année, la population, la densité, etc.).
rho_test = scipy.stats.spearmanr(rangs, depenses)
print("Spearman entre le rang et la valeur (trivial) :", round(rho_test.statistic, 3))

# Question 9
print("Question 9")

monde = ouvrirUnFichier("C:\M1 GEOPO-GEOINT\Analyse_de_donnees_exercices\Seance_05\src\data\Le-Monde-HS-Etats-du-monde-2007-2026.csv")
print(monde)

# Question 10
print("Question 10")

etats = list(monde["État"])
pop_2007 = colonneNumerique(monde, "Pop 2007")
pop_2026 = colonneNumerique(monde, "Pop 2026")
densite_2007 = colonneNumerique(monde, "Densité 2007")
densite_2026 = colonneNumerique(monde, "Densité 2026")

print("Nombre d'États :", len(etats))

# Question 11
print("Question 11")

ordre_pop_2007 = ordrePopulation(pop_2007, etats)
ordre_pop_2026 = ordrePopulation(pop_2026, etats)
ordre_densite_2007 = ordrePopulation(densite_2007, etats)
ordre_densite_2026 = ordrePopulation(densite_2026, etats)

print("Population 2007 : 5 premiers :", ordre_pop_2007[:5])
print("Population 2026 : 5 premiers :", ordre_pop_2026[:5])
print("Densité 2007 : 5 premiers :", ordre_densite_2007[:5])
print("Densité 2026 : 5 premiers :", ordre_densite_2026[:5])

# Question 12
print("Question 12")

classement_2007 = classementPays(ordre_pop_2007, ordre_densite_2007)
classement_2026 = classementPays(ordre_pop_2026, ordre_densite_2026)

classement_2007.sort()
classement_2026.sort()

print("Classement 2007 (rang population, rang densité, État) :", classement_2007[:5])
print("Classement 2026 (rang population, rang densité, État) :", classement_2026[:5])

# Question 13
print("Question 13")

rang_pop_2007 = []
rang_densite_2007 = []
for element in range(0, len(classement_2007)):
    rang_pop_2007.append(classement_2007[element][0])
    rang_densite_2007.append(classement_2007[element][1])

rang_pop_2026 = []
rang_densite_2026 = []
for element in range(0, len(classement_2026)):
    rang_pop_2026.append(classement_2026[element][0])
    rang_densite_2026.append(classement_2026[element][1])

print("Nombre d'États comparés en 2007 :", len(rang_pop_2007))
print("Nombre d'États comparés en 2026 :", len(rang_pop_2026))

# Question 14
print("Question 14")

spearman_2007 = scipy.stats.spearmanr(rang_pop_2007, rang_densite_2007)
kendall_2007 = scipy.stats.kendalltau(rang_pop_2007, rang_densite_2007)
spearman_2026 = scipy.stats.spearmanr(rang_pop_2026, rang_densite_2026)
kendall_2026 = scipy.stats.kendalltau(rang_pop_2026, rang_densite_2026)

print("2007 - Spearman : rho =", round(spearman_2007.statistic, 3), "; p-value =", spearman_2007.pvalue)
print("2007 - Kendall : tau =", round(kendall_2007.statistic, 3), "; p-value =", kendall_2007.pvalue)
print("2026 - Spearman : rho =", round(spearman_2026.statistic, 3), "; p-value =", spearman_2026.pvalue)
print("2026 - Kendall : tau =", round(kendall_2026.statistic, 3), "; p-value =", kendall_2026.pvalue)

alpha = 0.05
if spearman_2007.pvalue > alpha:
    print("2007 : on garde H0, le lien entre les rangs n'est pas significatif")
else:
    print("2007 : on rejette H0, le lien entre les rangs est significatif")
if spearman_2026.pvalue > alpha:
    print("2026 : on garde H0, le lien entre les rangs n'est pas significatif")
else:
    print("2026 : on rejette H0, le lien entre les rangs est significatif")