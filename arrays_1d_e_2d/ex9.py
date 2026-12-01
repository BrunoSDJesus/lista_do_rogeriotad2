# 9 - Desenvolva um programa completo em Python nativo para controle de estoque de
# uma empresa. Utilize duas listas paralelas: `produtos` (strings) e `quantidades`
# (inteiros). Implemente um menu interativo dentro de um laço `while` com as opções: 1.
# Cadastrar Produto; 2. Listar Estoque; 3. Atualizar Quantidade; 4. Excluir Produto; 5.
# Sair. Garantir a integridade dos índices sincronizados entre as duas listas


produtos = []
quantidades = []

while True:
    print("1 cadastrar produto")
    print("2 listar estoque")
    print("3 atualizar quantidade")
    print("4 excluir produto")
    print("5 sair")

    opcao = input("escolha uma opção: ")

    if opcao == "1":
        nome = input("nome do produto: ").strip()

        if nome == "":
            print("o nome do produto nao pode ficar vazio")
            continue

        if nome.lower() in [p.lower() for p in produtos]:
            print("esse produto ja está cadastrado")
            continue

        try:
            quantidade = int(input("quantidade inicial: "))

            if quantidade < 0:
                print("a quantidade não pode ser negativa")
                continue

            produtos.append(nome)
            quantidades.append(quantidade)

            print("produto cadastrdo com sucesso")

        except ValueError:
            print("digite uma quantidade inteira válida")

    elif opcao == "2":
        if len(produtos) == 0:
            print("o estoque esta vazio")
        else:
            print("estique atual")

            for i in range(len(produtos)):
                print(f"id: {i} produto: {produtos[i]}  quantidade {quantidades[i]}")

    elif opcao == "3":
        if len(produtos) == 0:
            print("nao ha produtos cadastrados")
            continue

        for i in range(len(produtos)):
            print(f"id: {i}  produto: {produtos[i]}  quantidade: {quantidades[i]}")

        try:
            id_produto = int(input("digite o id do produto: "))

            if id_produto < 0 or id_produto >= len(produtos):
                print("id invalido")
                continue

            nova_quantidade = int(input("digite a nova quantidade: "))

            if nova_quantidade < 0:
                print("a quantidade nao pode ser negativa")
                continue

            quantidades[id_produto] = nova_quantidade

            print("quantidade atualizada com sucesso")

        except ValueError:
            print("digite um numero inteiro valido")

    elif opcao == "4":
        if len(produtos) == 0:
            print("nao h[aprodutos para excluir")
            continue

        for i in range(len(produtos)):
            print(f"id: {i}  produto: {produtos[i]}  quantidade {quantidades[i]}")

        try:
            id_produto = int(input("digite o id do produto que deseja excluir: "))

            if id_produto < 0 or id_produto >= len(produtos):
                print("id invlido")
                continue

            produto_removido = produtos.pop(id_produto)
            quantidades.pop(id_produto)

            print(f"produto '{produto_removido}' excluido com sucesso")

        except ValueError:
            print("digite um id inteiro valido")

    elif opcao == "5":
        print("encerrando o sistema...")
        break

    else:
        print("opçao invalida. tente novamente")
