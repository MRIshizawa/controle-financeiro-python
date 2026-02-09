def ver_saldo(saldo):
    print(f"Saldo atual: R${saldo:.2f}")

def depositar(saldo, extrato):
    valor = float(input("Digite o valor do depósito: "))
    
    if valor > 0:
        saldo += valor
        extrato.append(f"Depósito: R${valor:.2f}")
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido.")
        
    return saldo

def sacar(saldo, extrato):
    valor = float(input("Digite o valor do saque: "))
    
    if valor > saldo:
        print("Saldo insuficiente.")
    elif valor <= 0:
        print("Valor inválido.")
    else:
        saldo -= valor
        extrato.append(f"Saque: R${valor:.2f}")
        print("Saque realizado com sucesso.")
        
    return saldo

def mostrar_extrato(saldo, extrato):
    print("===== EXTRATO =====")
    
    if not extrato:
        print("Nenhuma movimentação.")
    else:
        for item in extrato:
            print(item)
    
    print(f"Saldo final: R${saldo:.2f}")
        