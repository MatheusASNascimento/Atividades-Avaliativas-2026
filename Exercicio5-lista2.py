###############################################################
# Descrição: Trocar os elementos das posições pares e ímpares.
# Parâmetros de entrada: 6 números reais.
# Valores de saída: Apresentar os vetores A e B.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
for i in range(6):
    num = float(input(f"Digite o número {i + 1}: "))
    A.append(num)

for i in range(0, 6, 2):
    B.append(A[i + 1])
    B.append(A[i])

print("\nVetor a):")
print(A)

print("\nVetor b) com as posições invertidas:")
print(B)
