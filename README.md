# Vowel Counter (Flask)

Simple Flask app that counts vowels in a provided input string.

Quick start (PowerShell on Windows):

1. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run the app

```powershell
python app.py
```

4. Open your browser at `http://127.0.0.1:5000/` and use the form.

API example (PowerShell):

```powershell
Invoke-RestMethod -Uri http://127.0.0.1:5000/api/count -Method Post -Body (@{text="hello world"} | ConvertTo-Json) -ContentType 'application/json'
```
