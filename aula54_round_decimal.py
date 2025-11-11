'''
Imprecisão de ponto flutuante 
Double-precision floating-point format IEEE 754
'''
import decimal   # ha uma classe Decimal dentro do modulo decimal que diminui a imprecisao do python
                 # o decimal é menos usado a menos que precise de contas muito precisas
numero_1 = decimal.Decimal('0.1')    # Se fizer uma string entao o Decimal fara toda a logica e dara o resultado arredondado 
numero_2 = decimal.Decimal('0.7')
numero_3 = numero_1 + numero_2
print(numero_3)
print(f'{numero_3:.2f}')
print(round(numero_3, 2))    # o round arredonda mas ele corta os zeros 


# Essas sao as tres formas de corrigir a imprecisao, sendo a mais usada na maioria
# dos casos usa o float normalmente 



