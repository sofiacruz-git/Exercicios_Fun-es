def soma_imposto():
    custo = float(input("Digite o valor do produto: "))
    taxa_imposto = float(input("digite a % do imposto: "))
    print(custo)
    print(taxa_imposto)
    return custo + ((custo/100)*taxa_imposto)

print(soma_imposto())