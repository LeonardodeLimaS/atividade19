# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.

dicionario = {'maçã':1.3,'banana':1.5,'romã': 4.75}

preço = ((input("Digite o nome da fruta que você deseja comprar: ")))

if preço=="maçã":
    print(dicionario['maçã'],"reais")

if preço== "banana":
    print(dicionario['banana'],"reais")

if preço=="romã":
    print(dicionario['romã'], "reais")
