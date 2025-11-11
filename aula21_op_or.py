# or - Qualquer condição lógica verdadeira avalia toda a
# expressão como verdadeira.
# Se qualquer valor for considerado verdadeiro,
# a expressão inteira será avaliada naquele valor. 
# São considerados falsy (que você já viu)
# 0 0.0 '' False
# Também o tipo None que é usado para representar um não valor

entrada = input('[E]ntrar [S]air: ')
senha_digitada = input('Senha: ')

senha_permitida = '123456'

if (entrada == 'E' or entrada == 'e') and senha_digitada == senha_permitida:
    print('Entrar')
else:
    print('Sair')

#Avaliação de curto circuito
senha = input('Senha: ') or 'Sem senha'
print(senha)
# se o usuario nao escrever nada em senha aparecerá 'Sem senha'