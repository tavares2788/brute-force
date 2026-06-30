import time
import datetime
senha = "1234"
numero_tentativas = 20
tentativas = 0

for numero in range(0,10000):
    hoje  = datetime.datetime.now()

    if tentativas >= numero_tentativas:
        print("limite execidos")
        print("aguarde")
        tentativas = 0
        time.sleep(2)
        continue

    print(f"tentando : {numero}")
    tentativas += 1 

    with open(r"C:\Users\caminho_do_arquivp/nome_do_arquivo" ,"a") as arquivo:
        arquivo.write(f"senha:{numero} as {hoje}\n")

    if numero ==  senha :
        print("Voce acertou a senha")
        break
        