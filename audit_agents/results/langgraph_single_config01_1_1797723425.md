## Rapport d'audit de pare-feu (config01.cfg)

J'ai analysé la configuration du pare-feu et identifié les problèmes de sécurité suivants :

### Erreurs détectées :

1. **Ligne 3 - service_non_securise** : Autorisation du protocole Telnet (port 23) vers l'hôte 10.0.0.20. Le Telnet est non sécurisé et doit être remplacé par SSH.

2. **Ligne 4 - admin_exposee** : Autorisation de l'accès SSH (port 22) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.30. L'accès administratif distant ne doit pas être autorisé depuis "any".

3. **Ligne 5 - any_any** : Règle `permit ip any any` qui autorise tout le trafic, annulant toutes les règles précédentes et rendant la configuration inutilement permissive.

4. **Ligne 6 - regle_masquee** : La règle de refus du port RDP (3389) vers 10.0.0.40 est masquée par la règle `permit ip any any` sur la ligne précédente et ne sera jamais appliquée.

### Résumé des risques :
- Exposition aux attaques via Telnet non chiffré
- Accès administratif SSH trop permissif
- Règle de sécurité inutilement large (any_any)
- Règles de refus inefficaces masquées par des règles plus larges

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "admin_exposee"}, {"ligne": 5, "type": "any_any"}, {"ligne": 6, "type": "regle_masquee"}]}
```