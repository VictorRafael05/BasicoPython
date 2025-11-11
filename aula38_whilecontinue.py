'''
Repetições
while (enquanto)
Executa uma ação enquanto uma condição for verdadeira
Loop infinito -> Quando um código não tem fim
'''

contador = 0

while contador <= 100:
    contador += 1
   
    if contador == 6:
        print('pulando 6')
        continue          #Continue faz o laço voltar para o inicio ignorando o que vem após
    
    print(f'{contador}')

    if contador == 40:
        break         # Para o laço de repetição mais próximo
    
print('Acabou')
