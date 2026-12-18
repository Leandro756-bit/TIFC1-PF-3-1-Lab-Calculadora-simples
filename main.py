continuar = 's'
while continuar != 'n':
    print ('=== CALCULADORA ===')
    print ('1 - adição')
    print ('2 - subtração')
    print ('3 - multiplicação')
    print ('4 - divisão')

    operacao = input('Escolha uma operação para prosseguir: ')
    num1 = float(input('digite o primeiro numero: '))
    num2 = float(input('digite o segunto numero: '))

    if operacao == '1':
        resultado = num1 + num2
        print(f'Resultado: {resultado}')
    elif operacao == '2':
        resultado = num1 - num2
        print(f'Resultado: {resultado}')
    elif operacao == '3':
        resultado = num1 * num2
        print(f'Resultado: {resultado}')
    elif operacao == '4':
        if num2 == 0:
            print('Não é possível dividir por zero.')
        else:
            resultado = num1 / num2
            print(f'Resultado: {resultado}')
    else:
        print('Operação inválida.')
    continuar =str(input('deseja fazer outro cálculo? (s/n): ')).lower()
    if continuar == 's':
        continuar ='s'
    else:
        continuar = 'n'
        print('calculadora encerrada.')
