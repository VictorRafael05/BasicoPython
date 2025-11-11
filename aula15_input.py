
nome = input('Qual o seu nome? ')
print(f'O seu nome é {nome}')
numero1 = input('Digite um numero: ') #converter aqui para int pode gerar problema, como no caso de o usuario digitar uma letra provocando erro no programa
numero2 = input('Digite outro número: ') #porem é melhor ser feito uma checagem

int_numero1 = int(numero1) #Fazendo dessa maneira é possivel se fazer uma checagem do que foi digitado pelo usuario
int_numero2 = int(numero2)

print(f'A soma dos números é: {numero1+numero2}')