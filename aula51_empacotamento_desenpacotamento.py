'''
Introdução ao desenpacotamento + tuples (tuplas)
'''

nome1, nome2, nome3 = ['Maria', 'Helena', 'Luiz']   #pacote de nomes
print(nome2)

nome1, *resto = ['Maria', 'Helena', 'Luiz']  # Com o * é empacotado em uma lista chamada resto
print(nome1, resto)

nome1, *_ = ['Maria', 'Helena', 'Luiz'] # por convencao usa-se underline para mostrar uma variavel que nao sera usada

_, nome2, *_ = ['Maria', 'Helena', 'Luiz']  # com o underline antes mostra que o que vem antes tbm nao será usado 
print(nome2)
