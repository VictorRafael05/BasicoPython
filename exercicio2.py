nome = 'Victor Rafael'
altura = 1.65
peso = 90
imc = peso/altura**2
print(nome, ' tem', altura, ' de altura, pesa ',
       peso, 'quilos e seu IMC é ', imc )
 # colocar f-string para formatação dos textos, uma das funcoes seria
 # colocar entre chaves as variaveis para imprimir o valor delas no print
 # dentro da chave é possivel formartar o texto ou o número. Por exemplo
 # para deixar com apenas duas casas decimais coloca-se :.2f apos a variavel

print(f'{nome} tem {altura:.2f} de altura, pesa {peso} quilos e seu IMC é {imc:.2f}.')