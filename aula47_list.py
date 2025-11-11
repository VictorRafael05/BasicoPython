'''
Listas em Python
Tipo list - Mutável
Suporta vários valores de qualquer tipo
Conhecimentos reutilizáveis - índices e fatiamento
Métodos úteis: 
append: - Adiciona um item no final
insert: - Adiciona um item no índice escolhido
pop - Remove do final ou do índice escolhido
del - apaga um índice
clear - limpa a lista
extend - extende a lista
+ - concatena a lista 
Create Read Update   Delete
Criar, ler, alterar, apagar  = lista[i] (CRUD)
'''
#        0    1    2   3 
lista = [10, 20 , 30, 40]
lista.append('Luiz')
nome = lista.pop()
lista.append(1233)
del lista[-1]  # -1 é o último item da lista 
# lista.clear() #  limparia a lista retirando todos os itens dela 
lista.insert(0, 5)    # o primeiro argumento é o local onde será alterado e o segundo o valor novo
print(lista[0])   # para acessar um indice da lista, se coloca entre []
