'''
split e join com list e str
split - divide uma string
join - une uma string
'''

frase = '      Olha só que, coisa interessante  '
lista_de_palavras = frase.split()       # A string sera dividida fazendo uma lista nesse caso cada espaco em branco é onde ira separar as palavras
print(lista_de_palavras)                # pode ser colocado qualquer coisa para dividir se no metodo colocar a virgula a string sera cortada na virgula 
lista_de_frases_crua = frase.split(',')      # e a lista tera o que vem antes e o que vem apos da vírgula 

lista_de_frases = []

for i, frase in enumerate(lista_de_frases_crua):
    lista_de_frases.append(lista_de_frases_crua[i].strip())     # strip corta os espacos no comeco e no fim 
                                          # rstrip corta espaco da direita e lstrip da esquerda
print(lista_de_frases_crua)
print(lista_de_frases)

frases_unidas = '-'.join(lista_de_frases)      # Entre cada item do iteravel tera um hifen pois o join usa um separador que no caso é o hífen
print(frases_unidas)