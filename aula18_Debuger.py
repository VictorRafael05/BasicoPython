# if / elif / else
# se / se não se / se não
# operações condicionais

condicao1 = False    # Breakponint ao lado esquerdo mostra aonde esta parado para a leitura do código no debug
condicao2 = False    # Podemos ler linha a linha 
condicao3 = True
condicao4 = True

if condicao1: #É possível ter if sozinho
    print('Código para condicao 1')
elif condicao2:
    pass       # Significa que nao quis escrever o codigo no momento assim como os ...
elif condicao3:
    print('Código para condicao 3')
elif condicao4:
    print('Código para condicao 4')    
else:
    print('Nenhuma condicao foi satisfeita') # a checagem é feita na ordem se algo for True ira se encerrar e nao sera checado os proximos 
    

print('Fora do if')

if 10 == 10:
    print('Outro if')