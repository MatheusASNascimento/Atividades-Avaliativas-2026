
################################################################
# Descrição: Somar os quadrados dos elementos de dois vetores.
# Parâmetros de entrada: 10 números inteiros para A e 10 para B.
# Valores de saída: Vetor C em ordem decrescente.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
C = []
for i in range(10):
    n = int(input(f"Digite o número {i + 1} do vetor A: "))
    A.append(n)

for i in range(10):
    n = int(input(f"Digite o número {i + 1} do vetor B: "))
    B.append(n)

for i in range(10):
    resp = A[i] ** 2 + B[i] ** 2
    C.append(resp)

C.sort(reverse=True)
print("\nVetor a:")
print(A)
print("\nVetor b:")
print(B)
print("\nVetor C em ordem decrescente:")
print(C)
