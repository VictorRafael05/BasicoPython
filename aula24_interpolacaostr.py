'''
Interpolação básica de strings
s - strings
d e i - int
f - float
x e X - Hexadecimal (ABCDEF0123456789)
A interpolação é feita colocando o simbolo de % e apos o tipo da variavel
e depois coloca-se mais uma vez o simbolo de % e entre parenteses se for 
mais de uma variavel, o nome das variáveis
'''

nome = 'Luiz'
preco = 1000.95897643
variavel = '%s, o preço é R$%.2f' % (nome, preco)   # A interpolação vem após a string
print(variavel)
print('O hexadecimal de %d é %x' % (15, 15))