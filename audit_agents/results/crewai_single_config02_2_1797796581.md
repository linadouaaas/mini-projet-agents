# Rapport d'audit de configuration config02.cfg

## Analyse des règles

J'ai examiné la configuration du pare-feu et identifié les problèmes suivants :

### Erreurs détectées :

1. **Ligne 5 - any_any** : La règle `permit ip any any` autorise tout le trafic, ce qui annule toutes les règles précédentes. C'est une pratique très dangereuse.

2. **Ligne 3 - service_non_securise** : La règle autorise le protocole FTP (port 21) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.50. Le FTP est un service non sécurisé qui transmet les données en clair.

3. **Ligne 4 - doublon** : Cette règle est identique à la règle de la ligne 2 (`access-list 102 permit tcp 10.1.0.0 0.0.255.255 host 10.0.0.10 eq 443`). Il s'agit d'une duplication inutile.

### Observations :
- Aucune règle n'est masquée par une précédente (pas de regle_masquee)
- Aucun accès SSH ou RDP depuis any n'est autorisé (pas d'admin_exposee)

## Recommandations :
1. Supprimer la règle `permit ip any any` (ligne 5)
2. Remplacer l'accès FTP par un accès SFTP sécurisé ou le restreindre davantage
3. Supprimer la règle en double (ligne 4)

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "doublon"}, {"ligne": 5, "type": "any_any"}]}
```