# Operadores in e not in -- esta entre e nao esta entre
# Strings são iteráveis -- navegar item por item 
# 0 1 2 3 4 5 
# O t á v i o 
#-6-5-4-3-2-1 

# nome = 'Otávio'
# print(nome[2])   # numeros dos indices de cada letra
# print(nome[-4])

# print('á' in nome)   # se á estiver nas letras de nome ele retorna True
# print('z' in nome)
# print('vio' in nome)   
# print('vio' not in nome)   # retorna False pois vio esta em nome 

nome = input('Digite seu nome: ')
encontrar = input('Digite o que deseja encontrar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}')
else:
    print(f'{encontrar} não está em {nome}')
