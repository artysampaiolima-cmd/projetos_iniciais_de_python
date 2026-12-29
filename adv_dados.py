import random 
print("==================")
print("SIMULADOR DE DADOS")
print("==================")

while True:
    input("Pressione Enter para lançar o dado...")  
    resultado = random.randint(1, 6)
    print("O resultado do lançamento do dado é:", resultado)
    continuar = input("Deseja lançar o dado novamente? (s/n): ")
    if continuar == "n":
        print("obrigado por jogar")
        break

    else:
        print("Lançando o dado novamente...")