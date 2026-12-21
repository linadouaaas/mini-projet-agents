## Rapport d'audit de pare-feu (config01.cfg)

**Règles analysées :**
- Ligne 2 : Autorisation HTTPS vers 10.0.0.10 (correcte)
- Ligne 3 : Autorisation Telnet vers 10.0.0.20 (**service_non_securise**)
- Ligne 4 : Autorisation SSH depuis any vers 10.0.0.30 (**admin_exposee**)
- Ligne 5 : Règle "permit ip any any" (**any_any**)
- Ligne 6 : Règle de refus RDP (jamais atteinte car la ligne 5 autorise tout)

**Erreurs détectées :**
1. **service_non_securise** (ligne 3) : Telnet (port 23) autorisé
2. **admin_exposee** (ligne 4) : SSH (port 22) accessible depuis n'importe quelle source
3. **any_any** (ligne 5) : Règle "permit ip any any" trop permissive
4. **regle_masquee** (ligne 6) : La règle de refus RDP est masquée par la règle précédente

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "admin_exposee"}, {"ligne": 5, "type": "any_any"}, {"ligne": 6, "type": "regle_masquee"}]}
```