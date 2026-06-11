nome = input("Digite seu nome: ")
saldo = int(input("Digite seu saldo inicial: ") )
saques = 0
total = 0

while saldo !=0:
    valor= float(input("Digite o valor do saque: "))
    if valor > saldo:
        print("Operação cancelada, saldo insuficiente ")
    elif valor <0:
        print("Valor inválido. Operação não realizada")
    elif valor == 0:
         print("Atendimento encerrado!")
         print(nome)
         print("Quantidade de saques: ",saques)
         print("Valor total sacado: ",total)
         print("Saldo final: ",saldo)
         break
    else:
        saldo -= valor 
        total = total + valor 
        saques = saques + 1
        print("Operação aprovada! Saldo atual: R$", saldo)
    if saldo == 0:
        print("Saldo zerado. Atendimento encerrado automaticamente.")
        print(nome)
        print("Quantidade de saques: ",saques)
        print("Valor total sacado: R$",total)
        print("Saldo final: R$",saldo)
        break