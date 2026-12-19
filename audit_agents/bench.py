"""Usage : python bench.py <framework> <variante> [répétitions]
framework : langgraph | crewai | llamaindex      variante : single | multi | rag"""
import csv
import importlib
import json
import re
import sys
import time
import urllib.request
from datetime import datetime

import audit_common as c

PREFIXE = {"single": "agent", "multi": "multi", "rag": "rag"}


def prechauffer():
    """Charge le modèle en mémoire avant les mesures (ne pas compter ce temps)."""
    req = urllib.request.Request(
        f"{c.BASE_URL}/api/generate", method="POST",
        data=json.dumps({"model": c.MODEL, "prompt": "ok", "stream": False,
                         "options": {"num_predict": 1}}).encode())
    urllib.request.urlopen(req, timeout=c.TIMEOUT).read()


def extraire(rapport):
    """Renvoie la liste des erreurs (dicts), ou None si le JSON est absent ou invalide."""
    blocs = re.findall(r"```json\s*(.*?)```", rapport, re.S)
    try:
        liste = json.loads(blocs[-1])["erreurs"]
        return [{"ligne": int(e["ligne"]), "type": e["type"], "bp": e.get("bp")} for e in liste]
    except (IndexError, KeyError, ValueError, TypeError):
        return None


def score(trouve, attendu):
    vp = len(trouve & attendu)
    p = vp / len(trouve) if trouve else float(not attendu)
    r = vp / len(attendu) if attendu else 1.0
    return round(p, 2), round(r, 2), round(2 * p * r / (p + r), 2) if p + r else 0.0


def main():
    nom, variante = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    module = importlib.import_module(f"{PREFIXE[variante]}_{nom}")
    sortie = c.RESULTS
    sortie.mkdir(exist_ok=True)
    fichier_csv = sortie / "mesures.csv"
    prechauffer()
    if variante == "rag":  # construire l'index avant de chronométrer
        module._get_retriever()
    for cfg in sorted((c.ROOT / "configs").glob("*.cfg")):
        verite = json.loads((c.ROOT / "truth" / f"{cfg.stem}.json").read_text())
        attendu = {(e["ligne"], e["type"]) for e in verite["erreurs"]}
        for essai in range(1, n + 1):
            c.TOOL_CALLS.clear()
            c.RAG_CALLS.clear()
            debut, exception, rapport = time.perf_counter(), "", ""
            try:
                rapport = module.run(cfg.name)
            except Exception as e:  # un échec est un résultat : on l'enregistre
                exception = f"{type(e).__name__}: {e}"[:200]
            duree = round(time.perf_counter() - debut, 1)
            erreurs = extraire(rapport)
            trouve = {(e["ligne"], e["type"]) for e in erreurs or []}
            p, r, f1 = score(trouve, attendu) if erreurs is not None else (0, 0, 0)
            bp_ok = ""
            if variante == "rag":  # part des vraies erreurs avec la bonne fiche citée
                vrais = [e for e in erreurs or [] if (e["ligne"], e["type"]) in attendu]
                bp_ok = round(sum(e["bp"] == c.BP_PAR_TYPE[e["type"]] for e in vrais)
                              / len(attendu), 2) if attendu else ""
            ligne = {
                "date": datetime.now().isoformat(timespec="seconds"), "framework": nom,
                "variante": variante, "config": cfg.name, "essai": essai, "duree_s": duree,
                "appels_outil": len(c.TOOL_CALLS), "bon_argument": cfg.name in c.TOOL_CALLS,
                "appels_rag": len(c.RAG_CALLS), "json_valide": erreurs is not None,
                "precision": p, "rappel": r, "f1": f1, "bp_ok": bp_ok, "exception": exception,
            }
            nouveau = not fichier_csv.exists()
            with fichier_csv.open("a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=ligne)
                if nouveau:
                    w.writeheader()
                w.writerow(ligne)
            (sortie / f"{nom}_{variante}_{cfg.stem}_{essai}_{int(time.time())}.md").write_text(
                rapport or exception, encoding="utf-8")
            print(ligne)


if __name__ == "__main__":
    main()
