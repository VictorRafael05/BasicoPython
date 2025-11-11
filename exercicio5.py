# numero_inteiro = input('Digite um numero inteiro: ')
# if numero_inteiro.isdigit():
#     numero_inteiro = int(numero_inteiro)
#     if numero_inteiro % 2 == 0:
#         print(f'O número {numero_inteiro} é par.')
#     if numero_inteiro % 2 != 0:
#         print(f'O número {numero_inteiro} é ímpar.')
# else:
#     print('Não é um número inteiro.')

    # OUTRA FORMA

# numero_inteiro = input('Digite um número: ')

# try:
#     numero_inteiro = int(numero_inteiro)
#     par_impar = numero_inteiro % 2 == 0
#     par_impar_texto = 'Ímpar'

#     if par_impar:
#         par_impar_texto = 'Par'

#     print(f'O número {numero_inteiro} é {par_impar_texto}')
# except:
#     print('Você não digitou um número inteiro')




# hora = input('Digite a hora atual: ')

# try:
#     hora = int(hora)
#     if hora >= 0 and hora <= 11:
#         print('Bom dia!')
#     elif hora >= 12 and hora <= 17:
#         print('Boa tarde!')
#     elif hora >= 18 and hora <= 23:
#         print('Boa noite!')
#     else:
#         print('Não conheço essa hora.')
# except:
#     print('Você não digitou uma hora válida. ')


nome = input('Digite seu nome: ')
numero_de_letras = len(nome)

if numero_de_letras <= 4:
    print(f'Seu nome tem {numero_de_letras} letras e é curto')
elif numero_de_letras <= 6:
    print(f'Seu nome tem {numero_de_letras} letras e é normal')
else:
    print(f'Seu nome tem {numero_de_letras} letras e é muito grande')