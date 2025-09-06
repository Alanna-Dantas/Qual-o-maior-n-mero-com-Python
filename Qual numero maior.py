# Leitura dos três números
a = int(input('Digite o primeiro número: '))
b = int(input('Digite o segundo número: '))
c = int(input('Digite o terceiro número:'))

#Verificando o maior
if a >= b and a >= c: 
    maior = a
elif b >= a and b>= c:
    maior = b
else:
    maior = c

print("O maior número é:", maior)
