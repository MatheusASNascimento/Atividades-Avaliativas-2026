################################################################
# Descrição: Calcular o total de grãos em um tabuleiro.
# Parâmetros de entrada: Nenhum.
# Valores de saída: Total de grãos de trigo.
# Autor:Matheus Augusto da Silva Nascimento.
################################################################
gr = 1
tt = 0
for i in range(64):
    tt = tt + gr
    gr = gr * 2
print("Total de graos:", tt)
