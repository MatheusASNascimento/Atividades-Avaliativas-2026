################################################################
# Descrição: Calcular o resultado inteiro de uma divisão.
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente da divisão.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
dd = int(input("Digite o dividendo: "))
div = int(input("Digite o divisor: "))
quociente = 0

if div == 0:
    print("Nao existe divisao por zero.")

else:
    while dd >= div:
        dd = dd - div
        quociente = quociente + 1

    print("Quociente/resultado:", quociente)
