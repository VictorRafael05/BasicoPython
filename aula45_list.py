'''
Listas em Python
Tipo list - Mutável
Suporta vários valores de qualquer tipo
Conhecimentos reutilizáveis - índices e fatiamento
Métodos úteis: append, insert, pop, del, clear, extend, +
'''

#         01234
#        -54321
string = 'ABCDE' # 5 caracteres
 # para criar a lista há dois modos uma seria list() e outra colocar []
#         0     1         2         3    4   os indices da lista que podem ser negativos tbm
lista = [123, True, 'Luiz Otávio', 1.2, []] # [] lista vazia, uma lista vazia é falsy
# print(lista, type(lista))
print(lista[2].upper(), type(lista[2]))   # O que está dentro da lista tem os tipos delas que podem ser diferentes entre eles
lista[2] = 'Maria'    # os itens da lista podem ser alterados 
print(lista)