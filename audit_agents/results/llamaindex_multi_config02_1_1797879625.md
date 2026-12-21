Voici les règles numérotées telles quelles :

*   **Ligne 2** : `access-list 102 permit tcp 10.1.0.0 0.0.255.255 host 10.0.0.10 eq 443`
*   **Ligne 3** : `access-list 102 permit tcp any host 10.0.0.50 eq 21`
*   **Ligne 4** : `access-list 102 permit tcp 10.1.0.0 0.0.255.255 host 10.0.0.10 eq 443`
*   **Ligne 5** : `access-list 102 permit ip any any`
*   **Ligne 6** : `access-list 102 permit udp any host 10.0.0.60 eq 53`

Je passe maintenant la main à l'agent analyse pour qu'il examine ces règles.