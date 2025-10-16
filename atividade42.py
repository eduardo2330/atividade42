# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.

produtos = []
soma_precos = 0

for i in range(5):
    nome = input(f"Nome do produto {i+1}: ")
    preco = float(input(f"Preço do produto {i+1}: R$ "))
    produtos.append(nome)
    soma_precos += preco

print("\nProdutos cadastrados:")
for produto in produtos:
    print(f"- {produto}")

print(f"\nSoma total dos preços: R$ {soma_precos:.2f}")
