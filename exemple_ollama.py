"""Prova senzilla amb la llibreria oficial ollama.

Fa la mateixa pregunta que exemple_requests.py, però amb ollama.chat.
Requisits: Ollama en marxa i el model descarregat:
    ollama pull llama3.2
"""
import ollama

MODEL = "llama3.2"  # ja descarregat; admet xat i eines (agent)

try:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": "Explica en una frase què és un embedding."}
        ],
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
