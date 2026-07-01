from datetime import datetime

# Contadores de senhas
contador_normal = 0
contador_preferencial = 0
contador_retirada = 0

# Lista para armazenar o histórico de senhas
historico = []

def gerar_senha_normal():
    global contador_normal

    contador_normal += 1
    senha = f"N{contador_normal:03}"

    hora = datetime.now().strftime("%H:%M:%S")

    historico.append({
        "senha": senha,
        "tipo": "Normal",
        "hora": hora
    })

    return senha

def gerar_senha_preferencial():
    global contador_preferencial

    contador_preferencial += 1
    senha = f"P{contador_preferencial:03}"

    hora = datetime.now().strftime("%H:%M:%S")

    historico.append({
        "senha": senha,
        "tipo": "Preferencial",
        "hora": hora
    })

    return senha

def gerar_senha_retirada():
    global contador_retirada

    contador_retirada += 1
    senha = f"R{contador_retirada:03}"

    hora = datetime.now().strftime("%H:%M:%S")

    historico.append({
        "senha": senha,
        "tipo": "Retirada",
        "hora": hora
    })

    return senha

def mostrar_historico():
    """Retornar a lista de senhas geradas."""
    return historico

def reiniciar_sistema():
    """Reiniciar os contadores e limpa o histórico"""
    global contador_normal, contador_preferencial, contador_retirada
    
    contador_normal = 0
    contador_preferencial = 0
    contador_retirada = 0
    
    historico.clear()