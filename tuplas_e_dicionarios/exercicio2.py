produto = {
    "nome": "Notebook",
    "preco": 3500.00,
    "estoque": 12
}

# Aumenta o preço em 10%
produto["preco"] = produto["preco"] * 1.10
# ou: produto["preco"] *= 1.10

# Adiciona a chave "categoria"
produto["categoria"] = "Informática"

print(produto)