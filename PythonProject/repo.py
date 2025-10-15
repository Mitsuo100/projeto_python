#repo é tipo o back
from pathlib import Path
import json, csv

DATA_DIR = Path(__file__).resolve().parent / "data"#caminho da paste repo
DATA_DIR.mkdir(exist_ok=True) #cria a pasta ?
DB_PATH = DATA_DIR / "leads.json" # cria o json bd

def _load(): #_ indica que só vai usar a função nesse arquivo
    if not DB_PATH.exists(): #se esse arquivo não existe
        return [] #retorna o array de dicionários vazio

    try:
        return json.loads(DB_PATH.read_text(encoding="utf-8"))#lê um texto e converte p dicionário  # utf8 -> lê todos os caracteres do nosso idioma
    except json.JSONDecodeError:
        return [] #retorna o array de dicionários vazio se tiver algum erro

#precisa dos leads pra salvar o arquivo
def _save(leads):
    DB_PATH.write_text(json.dumps(leads, ensure_ascii=False, indent=2), encoding="utf-8") #json.dumps lê o dicionário e converte pra texto
    #ensure_ascii -> algo com binário ?

def create_lead(lead_dict): #novo lead modelado no front
    leads_loaded = _load() # 1° vez retorna array vazio
    leads_loaded.append(lead_dict)
    _save(leads_loaded)

def read_leads():
    return _load()

def export_csv():
    path_csv = DATA_DIR / "leads.csv"
    leads = _load()

    try:
        with path_csv.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "company", "email", "stage", "created"])
            writer.writeheader()
            for lead in leads:
                writer.writerow(lead)
        return path_csv
    except PermissionError:
        return None