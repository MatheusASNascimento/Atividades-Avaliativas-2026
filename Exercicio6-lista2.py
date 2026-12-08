################################################################
# Descrição: Juntar dois vetores de textos e ordenar em ordem decrescente.
# Parâmetros de entrada: 10 textos para A e 15 textos para B.
# Valores de saída: Vetor C com 25 elementos em ordem decrescente.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
C = []

for i in range(10):
    tex = input(f"Digite o texto {i + 1} do vetor A: ")
    A.append(tex)

for i in range(15):
    texto = input(f"Digite o texto {i + 1} do vetor B: ")
    B.append(texto)
C= A + B

C.sort(reverse=True)
print("\nVetor A:")
print(A)
print("\nVetor B:")
print(B)
print("\nVetor c em ordem decrescente:")
print(C)
