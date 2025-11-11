'''
Faça uma lista de compras com listas
O Usuário deve ter a possibilidade de inserir, apagar e listar valores 
da sua lista.
Não permita que o programa quebre com erros de índices inexistentes na lista
'''

import os

lista_de_compras = []

while True:
    print('Selecione uma opção:')
    opcao = input('[i]nserir  [a]pagar  [l]istar: ').lower()
    
    if opcao == 'i':
        os.system('cls')
        lista_de_compras.append (input('Digite um item para adicionar a lista: '))
        os.system('cls')
        print(f'{lista_de_compras[-1]} adicionado a lista de compras.')
    elif opcao == 'a':
        
        try:
            item = int(input('Digite o indice do item a ser removido: '))
            os.system('cls')
            print(f'{lista_de_compras.pop(item)} apagado da lista de compras')
            
        except ValueError:
            os.system('cls')
            print('Valor inválido')
        except IndexError:
            os.system('cls')
            print('Índice inexistente.')
    elif opcao == 'l':
        for indice, produto in enumerate(lista_de_compras):
            print(indice, produto)
    else:
        os.system('cls')
        print('Opção inválida')