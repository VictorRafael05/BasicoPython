# Desempacotamento em chamadas
# de métodos e funções
string = 'ABCD'
lista = ['Maria', 'Helena', 'Eduarda']
tupla = 'Python', 'é', 'legal'

# a, b, c = lista
# print(a, c)

for nome in lista:
    print(nome, end=' ') # Dessa forma nao irá pular a linha, fará apenas um espaço entre cada item da lista
                         # nesse caso fará espaço pq tem espaco entre as aspas, quando nao se coloca o end= é como se tivesse o end='\n'
print(*lista)    # fará a mesma coisa que o for
print(*string)   # o asterisco desempacota um iterável(como uma lista)
print(*tupla)    # para que os elementos sejam impressos individualmente
                 # para chamada de função) ou para coletar muúltiplos argumentos
                 # posicionais numa única tupla quando se define uma função.
                 # o sep= separa o que é colocado em múltiplos argumentos dentro de uma única chamada de função
