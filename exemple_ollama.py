"""Prova senzilla amb la llibreria oficial ollama.

Fa la mateixa pregunta que exemple_requests.py, però amb ollama.chat.
Requisits: Ollama en marxa i el model descarregat:
    ollama pull qwen3:4b
"""
import ollama

MODEL = "qwen3:4b"  # el model del xat i de l'agent a l'Activitat 4

try:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": "Explica en una frase què és un embedding."}
        ],
        think=False,  # qwen3 "pensa" abans de respondre; ho desactivem per anar més ràpid
    )
except ConnectionError:
    print("No puc connectar amb Ollama. Està en marxa? (ollama serve)")
    raise SystemExit(1)
except ollama.ResponseError as e:
    if e.status_code == 404:
        print(f"El model {MODEL} no està descarregat. Executa: ollama pull {MODEL}")
    else:
        print("Error d'Ollama:", e.error)
    raise SystemExit(1)

print("Resposta:", response["message"]["content"])
