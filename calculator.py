def somar ( a, b ):
    return a + b
def subtrair (a,b):
    return a - b
def multiplicar (a,b):
    return a * b
def dividir (a,b):
    if b != 0:
        return a / b
    else:
        return "Erro: Divisão por zero não é permitida."

def mostrar_menu():
    print("Selecione a operação:")
    print("1.somar")
    print("2.subtrair")
    print("3.multiplicar")
    print("4.dividir")
    print("5.sair")

def main():
    while True:
        mostrar_menu()
        escolha = input("Digite sua escolha (1/2/3/4/5): ")

        if escolha == '5':
            print("Saindo do programa...")
            break

        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if escolha == '1':
            print(f"{num1} + {num2} = {somar(num1, num2)}")
        elif escolha == '2':
            print(f"{num1} - {num2} = {subtrair(num1, num2)}")
        elif escolha == '3':
            print(f"{num1} * {num2} = {multiplicar(num1, num2)}")
        elif escolha == '4':
            resultado = dividir(num1, num2)
            print(f"{num1} / {num2} = {resultado}")
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
