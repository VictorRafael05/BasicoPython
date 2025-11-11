'''
Tipo de tupla - Uma lista imutável
'''

nomes = 'Maria', 'Helena', 'Luiz' # nao colocando os [] se cria uma tuple ou colocando entre()
print(nomes[1])
print(nomes)
lista2 = [23, 35, 56, 67]  # para fazer a coerção da lista para uma tuple
lista2 = tuple(lista2)  # agora a lista é uma tupla
print(lista2)

lista2 = list(lista2)  # O inverso tbm é possível, transformar a tupla em lista
print(lista2)