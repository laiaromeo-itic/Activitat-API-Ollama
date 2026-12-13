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

## 3. Instal·lar Ollama i descarregar els models

1. Instal·la Ollama des de <https://ollama.com/download> (si ja el tens, actualitza'l:
   `think` necessita una versió recent). Comprova-ho amb `ollama --version`.
2. Descarrega els models de l'Activitat 4 des del terminal:

```powershell
ollama pull qwen3:4b                  # xat i agent (aprox. 2,5 GB)
ollama pull qwen3-embedding:0.6b      # embeddings per a la FAQ (més petit)
```

3. Comprova que s'han descarregat i que el servei respon:

```powershell
ollama list                           # han d'aparèixer els dos models
ollama run qwen3:4b "Hola!"           # prova ràpida des del terminal (/bye per sortir)
```

El servei escolta a `http://localhost:11434`; si l'obres al navegador ha de dir
«Ollama is running». Si no, executa `ollama serve`.

Si l'ordinador té molta memòria (més de 22 GB de RAM) pots provar un model més gran
canviant la constant `MODEL` dels exemples. Si el model no està descarregat, els
exemples ho detecten i et diran quina comanda `ollama pull` executar.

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
