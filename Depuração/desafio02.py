produtos = {
    "Notebook": {"preco": 3500, "quantidade": 10},
    "Mouse": {"preco": 80, "quantidade": 50},
    "Teclado": {"preco": 150, "quantidade": 20}
}

soma = 0
contador = 0

for nome, info in produtos.items():

    while True:
        try:
            quantidade = int(input(f"Quantidade de {nome}: "))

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

