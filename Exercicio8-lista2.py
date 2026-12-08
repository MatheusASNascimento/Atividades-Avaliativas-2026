
################################################################
# Descrição: Criar uma matriz com a soma, o fatorial e o quadrado.
# Parâmetros de entrada: 10 números inteiros não negativos.
# Valores de saída: Matriz C com três colunas.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
C = []

for i in range(10):
    num = int(input(f"Digite o número {i + 1}: "))
    A.append(num)
    
for i in range(10):
    s= A[i] + 5
    fat = 1

    for j in range(1, A[i] + 1):
        fat = fat * j
    quad = A[i] ** 2
    C.append([s, fat, quad])

print("\nVetor a:")
print(A)
print("\nMatriz c:")

for linha in C:
    print(linha)
