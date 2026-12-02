################################################################
# Descrição: Construir a matriz B com o somatório dos elementos.
# Parâmetros de entrada: 20 números inteiros.
# Valores de saída: Elementos da matriz B.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
A = []
B = []

for i in range(20):
    num = int(input("Digite um numero: "))
    A.append(num)
    s = 0

    for j in range(1, num + 1):
        s = s + j
    B.append(s)

print("Matriz B:")
for i in range(20):
    print(B[i])
