'''
Introdução ao try/except
try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar o código
'''
numero_str = input('Vou dobrar o número que vc digitar: ')

try:
    numero_float = float(numero_str)
    print('FLOAT', numero_float)
    print(f'O dobro de  {float(numero_str):.2f} é {numero_float * 2:.2f}')
except:
    print('Isso não é um número!')