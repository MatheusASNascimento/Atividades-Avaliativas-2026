################################################################
# Descrição: Realizar operações com dois vetores e ordenar o resultado.
# Parâmetros de entrada: 15 números inteiros para A e 15 para B.
# Valores de saída: Vetor E em ordem crescente.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
C = []
D = []
E = []

for i in range(15):
    num = int(input(f"Digite o número {i + 1} do vetor A: "))
    A.append(num)

for i in range(15):
    num1 = int(input(f"Digite o número {i + 1} do vetor B: "))
    B.append(num1)
s = 0

for i in range(15):
    s = s + A[i]
    C.append(s)

for i in range(15):
    fat = 1

    for j in range(1, B[i] + 1):
        fat = fat * j
    D.append(fat)
    
for i in range(15):
    resp = (C[i] - D[i])+(A[i] + B[i])
    E.append(resp)
E.sort()

print("\nVetor A:")
print(A)
print("\nVetor B:")
print(B)
print("\nVetor C:")
print(C)
print("\nVetor D:")
print(D)
print("\nVetor E em ordem ascendente:")
print(E)
