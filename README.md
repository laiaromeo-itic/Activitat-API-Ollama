# Proves amb l'API d'Ollama

Dos exemples mínims que envien una pregunta a Ollama i mostren la resposta:

- `exemple_requests.py`: crida HTTP directa amb `requests` (URL + JSON).
- `exemple_ollama.py`: el mateix amb la llibreria oficial `ollama`.

## 1. Clonar el repositori amb Git

```powershell
git clone https://github.com/<usuari>/<repositori>.git
cd <repositori>
code .
```

`code .` obre la carpeta a VS Code. Si no tens la comanda `code`, obre VS Code i fes
**Fitxer > Obrir carpeta**. També pots clonar des de VS Code:
`Ctrl+Shift+P` > **Git: Clone**.

## 2. Entorn virtual i llibreries (terminal de VS Code: Ctrl+ñ)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Després, `Ctrl+Shift+P` > **Python: Select Interpreter** i tria el de `venv`.
Si PowerShell bloqueja l'activació:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## 3. Models d'Ollama

Els exemples fan servir `llama3.2`, que admet xat i eines (agent). Comprova quins models
tens descarregats:

```powershell
ollama list
```

Si no hi és, descarrega'l: `ollama pull llama3.2` (uns 2 GB). Prova ràpida des del terminal:

```powershell
ollama run llama3.2 "Hola!"      # /bye per sortir
```

El servei escolta a `http://localhost:11434`; si l'obres al navegador ha de dir
«Ollama is running». Si no, executa `ollama serve`.

### Altres models que pots usar (a la constant `MODEL`)

| Ús | Model | Nota |
|---|---|---|
| Xat | `llama3.2`, `gemma3:4b` | Qualsevol dels dos. |
| Agent (eines) | `llama3.2` | `gemma3:4b` no admet eines. |
| Embeddings (FAQ) | `bge-m3`, `nomic-embed-text` | `bge-m3` va millor amb català. |

L'Activitat 4 recomana `qwen3:4b` (xat i agent) i `qwen3-embedding:0.6b` (embeddings).
Si els vols fer servir: `ollama pull qwen3:4b` i `ollama pull qwen3-embedding:0.6b`.
Indica al README quins models has fet servir finalment. Si canvies de model
d'embeddings, torna a ajustar el llindar de similitud.

## 4. Executar

Obre un fitxer i prem el botó ▷ (Run Python File), o des del terminal:

```powershell
python exemple_requests.py
python exemple_ollama.py
```

## 5. Treballar amb Git des de VS Code

Quan canviïs alguna cosa:

```powershell
git status
git add .
git commit -m "Descripció del canvi"
git push
```

Des de VS Code també pots usar el panell **Control de codi font** (icona de branques,
`Ctrl+Shift+G`): escriu el missatge, fes **Commit** i després **Sync Changes**.

> No pugis mai la carpeta `venv/`: el `.gitignore` ja l'exclou.
