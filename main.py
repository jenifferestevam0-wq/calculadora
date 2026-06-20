def calculadora():
    while True:
        print("\n--- Menu de Opções ---")
        print("1: Soma")
        print("2: Subtração")
        print("3: Multiplicação")
        print("4: Divisão")
        print("0: Sair")
        
        opcao = input("Digite o número da operação desejada: ")
        
        if opcao == '0':
            print("Saindo do programa...")
            break
    
        elif opcao in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Digite o primeiro valor: "))
                num2 = float(input("Digite o segundo valor: "))
                
                if opcao == '1':
                    print(f"Resultado: {num1 + num2}")
                elif opcao == '2':
                    print(f"Resultado: {num1 - num2}")
                elif opcao == '3':
                    print(f"Resultado: {num1 * num2}")
                elif opcao == '4':
                    if num2 != 0:
                        print(f"Resultado: {num1 / num2}")
                    else:
                        print("Erro: Divisão por zero não permitida.")
            except ValueError:
                print("Erro: Por favor, insira apenas números válidos.")
        else:
            print("Essa opção não existe")

if __name__ == "__main__":
    calculadora()