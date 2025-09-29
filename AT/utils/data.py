from datetime import datetime

def retorna_data_atual():
    data_atual = datetime.now()
    return data_atual.strftime("%d/%m/%Y %H:%M")

    