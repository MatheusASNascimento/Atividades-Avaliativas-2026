################################################################
# Descrição: Ler 20 temperaturas e calcul1ar menor, maior e média.
# Parâmetros de entrada: 20 temperaturas em Celsius.
# Valores de saída: Menor, maior e média das temperaturas.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
A = []
s = 0
for i in range(20):
    temperatura = float(input("Digite a temperatura: "))
    A.append(temperatura)
    s = s + temperatura

menor = min(A)
maior = max(A)
media = s / 20
print("Menor temperatura:", menor)
print("Maior temperatura:", maior)
print("Media:", media)
