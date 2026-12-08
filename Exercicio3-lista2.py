
################################################################
# Descrição: Calcular o fatorial de 15 números inteiros.
# Parâmetros de entrada: 15 números inteiros não negativos.
# Valores de saída: Fatoriais armazenados em ordem crescente.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
for i in range(15):
    num = int(input(f"Digite o número {i + 1}: "))
    A.append(num)
    fat = 1

    for j in range(1, num + 1):
        fat = fat * j
    B.append(fat)

B.sort()
print("\nVetor a:")
print(A)
print("\nFatoriais em ordem crescente (Matriz B):")
print(B)
