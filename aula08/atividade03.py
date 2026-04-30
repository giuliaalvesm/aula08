#PESO IMC

def calcula_imc(p, a):
    i = p / (a ** 2)
    return i #o return encerra a função. nada que vier abaixo dele, dentro da função, vai funcionar.


qtd = int(input('Informe a quantidade de pessoas: '))
for i in range(qtd):
    print(f'\nPessoa {i+1}') #i+1 é pra ele começar na pessoa 1, ao invés da pessoa 0
    peso = float(input('Informe o peso: '))
    altura = float(input('Informe a altura: '))
    imc = calcula_imc(peso, altura)
    print(imc)

    match imc:
        case imc if imc < 17:
            classificacao = 'Muito abaixo do peso.'
        case imc if imc < 18.5:
            classificacao = 'Abaixo do peso.'
        case mc if imc < 25:
            classificacao = 'Peso normal.'
        case imc if imc < 30:
            classificacao = 'Acima do peso.'
        case imc if imc < 35:
            classificacao = 'Obesidade Grau I.'
        case imc if imc < 40:
            classificacao = 'Obesidade Grau II.'
        case _:
            classificacao = 'Obesidade Grau III.'
    
    #saída
    print()
    print(30 * "=")
    print('RESULTADO')
    print(f'IMC: {imc: .2f}')
    print(f'Classificação: {classificacao}')