nome = input("digite seu nome: ")
idade = int(input("digite a sua idade: "))

print("olá, ",nome,"! a sua idade é ",idade)

# a estrutura de decisão analisa uma comparação e executa o codigo
# com base na resposta. para utilizarmos a estrutura de decisão, precisamos
# de comparadores, que são:

# - > maior
# - < menor
# - == igual
# - != diferente
# - >= maior ou igual
# - >= menor ou igual
# - ! não

# o comando de decisao é o if
# a sintaxe é:
# if comparação
# e os itens a serem executados devem estar em um bloco identado
# if 20 > 30
#  printo("algo de errado não está certo")

if idade >= 18:
    print("você é meior de idade!")
    if idade >= 60:
        print("você é idoso!")
        print("já pode pegar a carteirinha de estacionamento")
else:
    print("você é menor de idade!")
    print("não pode comprar cigarro no reino unido")