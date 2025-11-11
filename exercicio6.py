'''
Iterando strings com while
'''

nome = input('Escreva seu nome: ') # Iteráveis

n = 0
novo_nome = ''
while n < len(nome):
    letra = nome[n]
    novo_nome += f'*{letra}'
    n += 1
    
print(f'{novo_nome}*')