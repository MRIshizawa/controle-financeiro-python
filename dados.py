def salvar_dados(saldo, extrato):
    with open("dados.txt", "w") as arquivo:
        arquivo.write(f"{saldo}\n")
        for item in extrato:
            arquivo.write(item + "\n")
            
def carregar_dados():
    try:
        with open("dados.txt", "r") as arquivo:
            linhas = arquivo.readlines()
            saldo = float(linhas[0])
            extrato = [linha.strip() for linha in linhas[1:]]
            return saldo, extrato
    except FileNotFoundError:
        return 0.0, []