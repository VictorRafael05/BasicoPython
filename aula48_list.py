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

lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
lista_c = lista_a + lista_b # concatenação das listas por meio do +
# lista_d = lista_a.extend(lista_b) # não irá funcionar pois esse método não retorna nada, a maneira correta é a seguir
lista_a.extend(lista_b) # o extend meche diretamente na lista_a
print(lista_c)
print(lista_a)