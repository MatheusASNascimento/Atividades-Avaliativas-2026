
################################################################
# Descrição: Apresentar as potências de 3 do expoente 0 até 15.
# Parâmetros de entrada: Nenhum.
# Valores de saída: Potências de 3.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
b = 3
res = 1
for i in range(16):
    print(b, "elevado a", i, "=", res)
    res = res * b
