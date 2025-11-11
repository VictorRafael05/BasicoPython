'''
Cuidados com dados mutáveis
= - copiado o valor (imutáveis)
= - aponta para o mesmo valor na memória (mutável)
'''

lista_a = ['Luiz', 'Maria']
# lista_b = lista_a  #isso nao é uma copia e sim fazendo com o que as duas variáveis apontem para um mesmo lugar da memoria
lista_b = lista_a.copy()  # Fazendo assim eu estou copiando os valores da lista_a para a lista_b

lista_a[0] = 'Qualquer coisa'  # Irá mudar tbm na lista_b pois está apontando para o mesmo local da memória
print(lista_a)      # mesmo que a mudanca tenha sido feito apos colocar que lista_b = lista_a
print(lista_b)     # já com o copy ficamos com dois resultados diferentes pois ja nao leva para um mesmo local da memória


