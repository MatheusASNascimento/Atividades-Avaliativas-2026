################################################################
# Descrição: Criar duas matrizes e juntar seus elementos.
# Parâmetros de entrada: 12 valores para A e 12 para B.
# Valores de saída: Matriz C com 24 elementos.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
A = [] 
B = []
C = []
for i in range(12):
    val = int(input("Digite um valor para a matriz A: "))

    while val % 2 != 0 and val % 3 != 0:
        print("Valor é invalido!")
        val = int(input("Digite outro valor para a matriz A: "))
    A.append(val)

for i in range(12):
    val = int(input("Digite um valor para a matriz B: "))
    while val % 5 == 0:
        print("Valor invalido!")
        val = int(input("Digite outro valor para a matriz B: "))
    B.append(val)
C = A + B
print("Matriz C:")
for i in range(24):
    print(C[i])
