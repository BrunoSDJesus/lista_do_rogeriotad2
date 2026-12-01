# 3 - Faça um programa que inclua recebimentos no arquivo criado no Exercício 1,
# devendo verificar se o cliente já se encontra cadastrado.


import pandas as pd

arq_cli = "clientes.csv"
arq_rec = "recebimentos.csv"
continuar = "s"

while continuar == "s":
    clientes = pd.read_csv(arq_cli, dtype=str)
    receb = pd.read_csv(arq_rec, dtype=str)

    cod = input("codigo do cliente: ").strip()

    if cod not in clientes["Cod_Cli"].values:
        print("cliente nao cadastrado. cadastre-o antes de incluir o recebimento")
    else:
        num = input("numero do documento: ").strip()

        if num == "":
            print("o numero do documento e obrigatorio")
        elif num in receb["Num_doc"].values:
            print("ja existe um recebimento com esse numero de documento")
        else:
            try:
                valor = float(input("valor do documento: ").replace(",", "."))
                emissao = pd.to_datetime(input("data de emissão (dd/mm/aaaa): "), format="%d/%m/%Y")
                venc = pd.to_datetime(input("data de vencimento (dd/mm/aaaa): "), format="%d/%m/%Y")

                if valor <= 0:
                    print("o valor deve ser maior que zero")
                elif venc < emissao:
                    print("o vencimento nao pode ser anterior a emissão")
                else:
                    novo = pd.DataFrame(
                        [[num, f"{valor:.2f}", emissao.strftime("%d/%m/%Y"), venc.strftime("%d/%m/%Y"), cod]],
                        columns=receb.columns,
                    )
                    receb = pd.concat([receb, novo], ignore_index=True)
                    receb.to_csv(arq_rec, index=False)
                    print("recebimento incluido com sucesso")

            except ValueError:
                print("valor ou data invalida. use numeros no valor e o formato dd/mm/aaaa nas datas")

    continuar = input("incluir outro? s ou n? ").strip().lower()
