a = 'A'
b = 'B'
c = 1.1
# as chaves seguirão a ordem que estiver no limite que foi proposto, 
# no exemplo temos 3 argumentos entao so irá mostrar ate 3 contando
# a partir do numero 0 ate 2. Para repetir o argumento, uma das formas seria
# numerando dentro das chaves
# Outra forma seria dando nome aos argumentos, mas uma vez nomeando o primeiro
# todos os outros devem ser nomeados tbm, fazendo do argumento um parametro,sendo exemplificado no argumento c.
formato = 'a={0} b={1} c={nome3:.2f}'.format(a, b, nome3=c)

print(formato)
