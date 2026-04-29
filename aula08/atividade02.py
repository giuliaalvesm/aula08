def calcula_multa(e):
    multa = e * MULTA_VALOR
    return multa

MULTA_VALOR = 4.0
LIMITE = 100 #isso é uma constante, serve pra poder substituir valores por apenas uma palavra, então se o valor mudar, não precisa refazer tudo, só o valor da constante
peso_pescado = float(input('Peso: '))
if peso_pescado > LIMITE:
    excedente = peso_pescado - LIMITE
    valor_multa = calcula_multa(excedente)
    print(f'Valor da multa: R$ {valor_multa}')
else:
    print(f'Peso {peso_pescado}. Sem multa!')