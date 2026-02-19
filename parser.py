import re

def extrair_pedido(texto):
    try:
        dados = {
            "Nome": re.search(r"Nome:\s*(.*)", texto).group(1),
            "Produto": re.search(r"Produto:\s*(.*)", texto).group(1),
            "Quantidade": re.search(r"Quantidade:\s*(\d+)", texto).group(1),
            "Valor": re.search(r"Valor:\s*(\d+)", texto).group(1),
            "Data": re.search(r"Data:\s*(.*)", texto).group(1),
            "Telefone": re.search(r"Telefone:\s*(.*)", texto).group(1)
        }
        return dados
    except:
        return None
