# Synthèse des mesures

| Framework | Variante | Essais | F1 moyen | Appel d'outil OK | JSON valide | Exceptions | Durée médiane (s) | Lignes de code |
|---|---|---|---|---|---|---|---|---|
| crewai | multi | 8 | 0.86 | 100% | 100% | 0% | 131 | 21 |
| crewai | single | 9 | 0.94 | 100% | 100% | 0% | 78 | 16 |
| langgraph | multi | 8 | 0.93 | 100% | 100% | 0% | 110 | 31 |
| langgraph | single | 11 | 0.94 | 100% | 100% | 0% | 68 | 11 |
| llamaindex | single | 1 | 1.00 | 100% | 100% | 0% | 79 | 11 |

# Grille notée (0 à 5)

| Critère | Poids | langgraph | crewai | llamaindex |
|---|---|---|---|---|
| justesse | 25 % | 4.7 | 4.5 | 5.0 |
| outils | 20 % | 5.0 | 5.0 | 5.0 |
| multi_agents | 15 % | ? | ? | ? |
| temps | 10 % | 4.4 | 3.8 | 5.0 |
| traces | 10 % | ? | ? | ? |
| support_rag | 10 % | ? | ? | ? |
| prise_en_main | 5 % | ? | ? | ? |
| lignes | 5 % | 2.6 | 3.0 | 5.0 |
| **Total /100** | | **55** (incomplet) | **53** (incomplet) | **60** (incomplet) |
