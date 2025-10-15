from datetime import date

STAGES = ["novo"] # por enquanto, só marcamos como novo

def model_leads(name, company, email): # criar/modelar um lead como um dicionário simples
    return {
        "name": name,
        "company": company,
        "email": email,
        "stage": "novo",
        "created": date.today().isoformat() # -> isoformat tira o datetime quando exibir no print
    }