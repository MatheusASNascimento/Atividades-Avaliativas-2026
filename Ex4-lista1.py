################################################################
# Descrição: Calcular a área total de uma residência.
# Parâmetros de entrada: Nome, largura e comprimento dos cômodos.
# Valores de saída: Área de cada cômodo e área total.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
tt = 0
continuar = "SIM"

while continuar != "NÃO":
    nome = input("Nome do comodo da residencia: ")
    largura = float(input("Largura: "))
    comp = float(input("Comprimento: "))

    area = largura * comp
    tt = tt + area
    print("Area do", nome, ":", area)
    continuar = input("Deseja continuar? SIM ou NÃO: ").upper()
print("Area total da propriedade:", tt, "m²")
