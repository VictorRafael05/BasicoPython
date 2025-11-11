'''
Fatiamento de strings
 012345678 indices positivos da string
 Olá mundo
-987654321 indices negativos da string
Fatiamento [i:f:p] [::]  i- inicio, f- fim, p- passo
o indice final nao é incluido, se for para aparecer tem que colocar um a mais

Obs.: a função len retorna a qtd
de caracteres da str
'''
variavel = 'Olá mundo' # os : indicam o fatiamento entre os cochetes
print(variavel[4:]) # omitindo o final ele aparecera tudo apos o inicio
print(variavel[:5]) # omitindo o inicio ele comeca do inicio e vai ate o indice marcado
print(len(variavel))  # len faz a contagem de caracteres 
print(variavel[0:len(variavel):2]) # O passo mostra de quantos em quantos caracteres é feita a verificação
print(variavel[::-1]) # colocando negativo a string é invertida pq o passo irá para tras