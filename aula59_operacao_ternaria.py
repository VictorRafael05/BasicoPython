'''
Operação ternária (condicional de uma linha) - É um if else em uma linha só
<valor> if <condição> else <outro valor>
'''
condicao = 10 == 11
variavel = 'Valor' if condicao else 'Outro valor'
print(variavel)

digito = 10
novo_digito = digito if digito <= 9 else 0
print(novo_digito)