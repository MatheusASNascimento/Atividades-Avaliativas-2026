
################################################################
# Descrição: Ler 25 temperaturas em Celsius e converter para Fahrenheit.
# Parâmetros de entrada: 25 valores reais de temperatura em Celsius.
# Valores de saída: Apresentar as temperaturas em Celsius e Fahrenheit.
# Autor: Matheus Augusto da Silva Nascimento
################################################################
A = []
B = []
for i in range(25):
    temp = float(input(f"Digite a temperatura {i + 1} em Celsius: "))
    A.append(temp)
    
    fah = temp * 1.8 + 32
    B.append(fah)

print("\nTemperaturas em graus Celsius (Matriz A):")
print(A)

print("\nTemperaturas em  graus Fahrenheit (Matriz B):")
print(B)
