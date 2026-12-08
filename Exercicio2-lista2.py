################################################################
# Descrição: Ler 30 números inteiros e contar os pares e ímpares.
# Parâmetros de entrada: 30 valores inteiros.
# Valores de saída: Quantidade de números pares e ímpares.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
par = 0
impar = 0

for i in range(30):
    num = int(input(f"Digite o número {i + 1}: "))
    A.append(num)
    if num % 2 ==40:
        par +=1
    else:
        impar += 1

print("\nVetor a):")
print(A)
print("Quantidade de números pares:", par)
print("Quantidade de números ímpares:", impar)
