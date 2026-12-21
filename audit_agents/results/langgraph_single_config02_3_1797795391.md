## Rapport d'audit de la configuration config02.cfg

J'ai analysé la configuration du pare-feu et identifié les problèmes suivants :

**Erreurs détectées :**

1. **Ligne 3 - service_non_securise** : Autorisation du protocole FTP (port 21) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.50. Le FTP est un service non sécurisé qui transmet les données en clair.

2. **Ligne 4 - doublon** : Cette règle est identique à la règle de la ligne 2 (autorisation du trafic HTTPS depuis le réseau 10.1.0.0 vers l'hôte 10.0.0.10). Il s'agit d'une duplication inutile.

3. **Ligne 5 - any_any** : Règle "permit ip any any" qui autorise tout le trafic restant, annulant ainsi toutes les règles de sécurité précédentes. C'est une pratique très dangereuse.

4. **Ligne 6 - regle_masquee** : Cette règle (autorisation du DNS UDP) est potentiellement masquée par la règle "any_any" de la ligne 5 qui s'exécute avant elle dans l'ordre des règles.

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "doublon"}, {"ligne": 5, "type": "any_any"}]}
```