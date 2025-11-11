'''
enumerate - enumera iteráveis (índices)

'''

lista = ['Maria', 'Helena', 'Luiz']
lista.append('João')

for nome in enumerate(lista):
    print(nome)

for indice, nome in enumerate(lista):   # Cria uma tupla e mostra o indice e o nome para cada for
    print(indice, nome)
   
for tupla_enumerada in enumerate(lista):
    print('FOR da tupla:')
    for valor in tupla_enumerada:
        print(f'\t{valor}')     # O \t significa um tab