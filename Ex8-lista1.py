################################################################
# Descrição: Construir a matriz B seguindo a lei de formação.
# Parâmetros de entrada: 15 números reais.
# Valores de saída: Elementos da matriz B.
# Autor:Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
for i in range(15):
    val = float(input("Digite um valor: "))
    A.append(val)
    if i % 2 == 0:
        B.append(val / 2)
    else:
        B.append(val * 1.5)
print("Matriz B:")

for i in range(15):
    print(B[i])
