Voici les règles numérotées telles quelles :

*   **Ligne 2:** `access-list 101 permit tcp any host 10.0.0.10 eq 443`
*   **Ligne 3:** `access-list 101 permit tcp any host 10.0.0.20 eq 23`
*   **Ligne 4:** `access-list 101 permit tcp any host 10.0.0.30 eq 22`
*   **Ligne 5:** `access-list 101 permit ip any any`
*   **Ligne 6:** `access-list 101 deny tcp any host 10.0.0.40 eq 3389`

Je passe maintenant la main à l'agent analyse pour examiner ces règles.