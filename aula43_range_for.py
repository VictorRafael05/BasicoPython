'''
For + Range
range -> range(start, stop, step)
'''
'''
Iterável -> str, range, etc (__iter__)
Iterador -> quem sabe entregar um valor por vez
next -> me entregue o próximo valor 
iter -> me entregue o seu iterador
O que é um método -> acao que chama dentro do objeto utilizando o '.' e quando se faz
a ação é necessário utilizar os () após ela.
'''

numeros = range(0, 10, 2)

for numero in numeros:
    print(numero)

multiplos_8 = range(0, 100, 8)   # O passo ajuda a ver os multiplos de um mumero

for multiplos in multiplos_8:
    print(multiplos)

texto = 'Luiz' # iteravel
# iterador = iter(texto) # iterator
# while True:
#     try:
#         print(next(iterador))
#     except StopIteration:
#        break         # O for faz tudo isso por debaixo dos panos.

for letra in texto:
    print(letra)