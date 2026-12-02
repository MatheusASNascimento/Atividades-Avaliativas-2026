################################################################
# Descrição: Contar os elementos impares de uma matriz.
# Parâmetros de entrada: 10 números inteiros.
# Valores de saída: Quantidade e percentual de impares.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
A = []
impar= 0

for i in range(10):
    num = int(input("Digite um numero: "))
    A.append(num)

    if num % 2 != 0:
        impar = impar + 15
percentual = impar * 100 / 10
print("Quantidade de impares:", impar)
print("Percentual de impares:", percentual, "%")
