import socket
import time

HOST = "127.0.0.1"
PORT = 5000

tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
dest = (HOST, PORT)
tcp.connect(dest)

while True:
    print("\nescolha uma opção")
    print("opção a = cria um contador de 0 á 20")
    print("opção b = impressão na tela do nome da Faculdade")
    print("opção c = tabuada do 7")
    print("opção d = valores ímpares do intervalo 1 à 30")
    print("digite 'sair' para encerrar")

    opcao = input("Escolha uma opção: ")

    if opcao == 'a':
        numeros = list(range(21))
        print(numeros)
        msg = str(numeros)

    elif opcao == 'b':
        print("Faculdade SENAI Antonio Adolpho Lobbe")
        msg = "Faculdade SENAI Antonio Adolpho Lobbe"

    elif opcao == 'c':
        resultado = ""
        for i in range(1, 11):
            linha = f"7 x {i} = {7 * i}"
            print(linha)
            resultado += linha + "\n"
        msg = resultado

    elif opcao == 'd':
        impares = list(range(1, 31, 2))
        print(impares)
        msg = str(impares)

    elif opcao.lower() == 'sair':
        print("Encerrando...")
        break

    else:
        print("Opção inválida")
        continue

    tcp.send(msg.encode('utf-8'))
    time.sleep(1)
