# 2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.

import pandas as pd

arquivo = "clientes.csv"
continuar = "s"

while continuar == "s":
    clientes = pd.read_csv(arquivo, dtype=str)

    cod = input("código do cliente: ").strip()
    nome = input("nome: ").strip()
    endereco = input("endereço: ").strip()
    fone = input("telefone: ").strip()

    if cod == "" or nome == "":
        print("código e nome são obrigatórios. ")
    elif cod in clientes["Cod_Cli"].values:
        print("já existe um cliente com esse código.")
    else:
        novo = pd.DataFrame([[cod, nome, endereco, fone]], columns=clientes.columns)
        clientes = pd.concat([clientes, novo], ignore_index=True)
        clientes.to_csv(arquivo, index=False)
        print("Cliente cadastrado com sucesso!")

    continuar = input("Cadastrar outro? s ou n? ").strip().lower()