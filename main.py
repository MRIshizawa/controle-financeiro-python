from util import limpar_tela, pausa
from operacoes import ver_saldo, depositar, sacar, mostrar_extrato
from dados import salvar_dados, carregar_dados

saldo, extrato = carregar_dados()

menu = """
===== SISTEMA FINANCEIRO =====
1 - Ver saldo
2 - Depositar
3 - Sacar
4 - Ver extrato
5 - Sair
"""

while True:
    limpar_tela()
    print(menu)
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        ver_saldo(saldo)
    
    elif opcao == "2":
        saldo = depositar(saldo, extrato)
    
    elif opcao == "3":
        saldo = sacar(saldo, extrato)
    
    elif opcao == "4":
        mostrar_extrato(saldo, extrato)
    
    elif opcao == "5":
        salvar_dados(saldo, extrato)
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida.")
    
    pausa()