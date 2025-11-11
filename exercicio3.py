primeiro_valor = input('Digite um valor: ')
segundo_valor = input('Digite outro valor: ')

if primeiro_valor == segundo_valor:
    print('Valores iguais.')
elif primeiro_valor > segundo_valor:
    print(f'Primeiro valor {primeiro_valor} maior que {segundo_valor}.')
else:
    print(f'Primeiro valor {primeiro_valor} menor que {segundo_valor}')
