#Dobro do número
def dobro(a):
    r = a * 2
    return r


#Quadrado do número
def quadrado(a):
    r = a**2
    return r


n1 = int(input('Insira o valor: '))


quad = quadrado(n1)
dob = dobro(n1)

print(f'O quadrado do valor informado é: {quad}')
print(f'O dobro do valor informado é: {dob}')


 