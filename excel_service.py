import pandas as pd
import os

ARQUIVO = "pedidos.xlsx"

def salvar_excel(dados):
    novo = pd.DataFrame([dados])

    if os.path.exists(ARQUIVO):
        existente = pd.read_excel(ARQUIVO)

        if not existente[
            (existente["Nome"] == dados["Nome"]) &
            (existente["Data"] == dados["Data"]) &
            (existente["Produto"] == dados["Produto"])
        ].empty:
            print("Pedido já existe, ignorado.")
            return

        df = pd.concat([existente, novo], ignore_index=True)
    else:
        df = novo

    df.to_excel(ARQUIVO, index=False)
    print("Pedido salvo!")
