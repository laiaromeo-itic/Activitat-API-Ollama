"""Prova senzilla amb l'API d'Ollama usant la llibreria requests.

Enviem un prompt a /api/generate i mostrem la resposta completa.
Requisits: Ollama en marxa (localhost:11434) i el model descarregat:
    ollama pull qwen3:4b
"""
import requests

URL = "http://localhost:11434/api/generate"
MODEL = "qwen3:4b"  # el model del xat i de l'agent a l'Activitat 4

# Cos de la petició (el "fitxer JSON" que enviem)
data = {
    "model": MODEL,
    "prompt": "Explica en una frase què és un embedding.",
    "stream": False,  # False = rebem tota la resposta d'una vegada
    "think": False,   # qwen3 "pensa" abans de respondre; ho desactivem per anar més ràpid
}

try:
    response = requests.post(URL, json=data, timeout=120)
except requests.exceptions.ConnectionError:
    print("No puc connectar amb Ollama. Està en marxa? (ollama serve)")
    raise SystemExit(1)

if response.status_code == 200:
    resultat = response.json()  # JSON -> diccionari de Python
    print("Resposta:", resultat["response"])
elif response.status_code == 404:
    print(f"El model {MODEL} no està descarregat. Executa: ollama pull {MODEL}")
else:
    print("Error:", response.status_code, response.text)
