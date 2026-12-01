################################################################
# Descrição: Calcular soma, média e quantidade de valores lidos.
# Parâmetros de entrada: Valores numéricos.
# Valores de saída: Soma, média e quantidade dos valores númericos.
# Autor:Matheus Augusto da Silva Nascimento .
################################################################
s = 0
quant = 0

valor = float(input("Digite um valor: "))
while valor >= 0:
    s = s + valor
    quant = quant + 1
    valor = float(input("Digite outro valor: "))

if quant > 0:
    media = s / quant
else:
    media = 0
print("Soma:", s)
print("Media dos valores:", media)
print("Quantidade:", quant)
