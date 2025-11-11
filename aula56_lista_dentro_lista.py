'''
Lista de listas e seus índices
'''

salas = [
   #    0         1
    ['Maria', 'Helena', ],         # 0 
   #    0
    ['Elaine', ],                  # 1
   #    0       1        2 
    ['Luiz', 'João', 'Eduarda', (0, 10, 20, 30, 40)], # 2

]

print(salas[1])    # Acesso a lista com indice 1
print(salas[1][0]) # Acesso ao valor 0 da lista de indice 1 

# print(salas[0][1])
# print(salas[2][2])
# print(salas[2][3][2])           # Para acessar o valor 20 teve que seguir a ordem da lista ate chegar na tupla

for sala in salas:
    print(f'A sala é {sala}')
    for item in sala:
        print(item)

