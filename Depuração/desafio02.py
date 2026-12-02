produtos = {
    "Notebook": {"preco": 3500, "quantidade": 0},
    "Mouse": {"preco": 80, "quantidade": 2},
    "Teclado": {"preco": 150, "quantidade": 1}
}

soma = 0
contador = 0

for nome, info in produtos.items():

    if info["quantidade"] == 0:
        print(f"O estoque do {nome} está zerado")
        continue

    while True:
        
        try:
            quantidade = int(input(f"Quantidade de {nome}: "))

            if quantidade > info["quantidade"]:
                print("O pedido foi recusado.")
                print("A compra está maior que o estoque.")
                continue

            if quantidade < 1 or quantidade > 100:
                print("Quantidade inválida")
                continue

            total = quantidade * info["preco"]
            print(f"{nome}: R$ {total}")

            soma += total
            contador += 1

            break

        except ValueError:
            print("Digite uma quantidade numérica")
            continue

if contador > 0:

    print(f"Valor total da compra: R${soma}")
    print(f"Produtos com compras válidas: {contador}")

else: 
    print("Nenhuma compra foi válida.")

