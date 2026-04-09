def valida_string(string, valor_minimo, valor_maximo):
    soma = 0
    for i in string:
        soma += 1
    if valor_maximo <= soma >= valor_minimo:
        return False
    else:
        return True

print(valida_string('abacaxiSICX',1,10))