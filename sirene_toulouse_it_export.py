#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import requests, pandas as pd, time

API_KEY = ""
SIRENE_SIRET_URL = "https://api.insee.fr/api-sirene/3.11/siret"

# Codes NAF de l’informatique
NAF_CODES = ["62.01Z","62.02A","62.03Z","62.09Z","63.11Z","63.12Z"]

# Communes de Toulouse Métropole
COMMUNE_CODES = [
    "31555","31069","31149","31254","31044","31446","31506","31557",
    "31157","31561","31088","31056","31042","31282","31417","31351",
    "31522","31526","31205","31079","31331"
]

def build_query():
    naf_part = "(" + " OR ".join([f'activitePrincipaleUniteLegale:"{naf}"' for naf in NAF_CODES]) + ")"
    com_part = "(" + " OR ".join([f'codeCommuneEtablissement:"{c}"' for c in COMMUNE_CODES]) + ")"
    return f"{naf_part} AND {com_part}"

def fetch_page(q, debut=0, nombre=100):
    headers = {"X-INSEE-Api-Key-Integration": API_KEY}
    params = {"q": q, "debut": debut, "nombre": nombre}
    r = requests.get(SIRENE_SIRET_URL, headers=headers, params=params, timeout=60)
    r.raise_for_status()
    return r.json()

def extract_info(e):
    u = e.get("uniteLegale", {})
    adr = e.get("adresseEtablissement", {})
    return {
        "Entreprise": u.get("denominationUniteLegale") or (u.get("prenomUsuelUniteLegale","")+" "+u.get("nomUniteLegale","")).strip(),
        "SIREN": u.get("siren"),
        "SIRET": e.get("siret"),
        "Commune": adr.get("libelleCommuneEtablissement"),
        "CodePostal": adr.get("codePostalEtablissement"),
        "NAF": u.get("activitePrincipaleUniteLegale")
    }

def main():
    q = build_query()
    print("Requête:", q)
    results, debut = [], 0
    while len(results) < 1000:
        data = fetch_page(q, debut, 100)
        etabs = data.get("etablissements", [])
        if not etabs: break
        for e in etabs:
            results.append(extract_info(e))
            if len(results) >= 1000: break
        debut += 100
        time.sleep(0.3)
    df = pd.DataFrame(results)
    df.to_excel("entreprises_toulouse_it.xlsx", index=False)
    print(f"✅ {len(results)} entreprises exportées dans entreprises_toulouse_it.xlsx")

if __name__ == "__main__":
    main()
