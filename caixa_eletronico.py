saldo = 1000

while True:

    print('****SEJA BEM-VINDO(A) AO BANCO BRAZZ****')
    print('1 - Consultar saldo\n2 - Depositar\n3 - Sacar\n4 - Sair')

    try:
        escolha = input('O QUE DESEJA FAZER: ')
        opcao = int(escolha)
    except ValueError:
        print('Opção inválida! Digite apenas números inteiros.')
        continue

    if opcao == 1:
        print(f'Seu saldo atual é de R${saldo:.2f}')

    elif opcao == 2:
        valor = input('Você deseja depositar quanto: ')
        valor_float = float(valor)

        if valor_float > 0:
            saldo += valor_float
            print(f'Depósito realizado com sucesso! Seu novo saldo é de R${saldo:.2f}')

        else:
            print('Seu depósito deve ser maior do que R$0')

    elif opcao == 3:
        valor = input('Você deseja sacar quanto: ')
        valor_float = float(valor)

        if valor_float > saldo:
            print('Não é permitido sacar mais que o seu saldo.')

        elif valor_float > 0:
            saldo -= valor_float
            print(f'Saque realizado com sucesso! Seu novo saldo é de R${saldo:.2f}')

        else:
            print('Seu saque deve ser maior do que R$0')

    elif opcao == 4:
        print('Obrigado(a) por usar nossos serviços')
        break

    else:
        print('Opção inválida!')