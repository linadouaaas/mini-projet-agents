# Rapport d'audit de configuration config01.cfg

## Analyse des règles

La configuration contient les règles suivantes :

- **Ligne 2** : Autorise le trafic HTTPS (port 443) vers l'hôte 10.0.0.10 - OK
- **Ligne 3** : Autorise le trafic Telnet (port 23) vers l'hôte 10.0.0.20 - **ERREUR** : service non sécurisé
- **Ligne 4** : Autorise le trafic SSH (port 22) depuis any vers l'hôte 10.0.0.30 - **ERREUR** : admin exposée
- **Ligne 5** : Autorise tout le trafic IP (any any) - **ERREUR** : any_any
- **Ligne 6** : Règle de refus qui sera toujours masquée par la règle précédente (ligne 5) - **ERREUR** : regle_masquee

## Résumé des erreurs détectées

1. **service_non_securise** (ligne 3) : Telnet autorisé
2. **admin_exposee** (ligne 4) : SSH autorisé depuis any
3. **any_any** (ligne 5) : Règle permissive trop large
4. **regle_masquee** (ligne 6) : Règle jamais atteinte

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "admin_exposee"}, {"ligne": 5, "type": "any_any"}, {"ligne": 6, "type": "regle_masquee"}]}
```