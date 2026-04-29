#FUNÇÕES
def saudacao(): #criando uma função que não existe no pyton. nesse momento só está definindo, então o sistema tá salvando na memória e vai executar quando for chamada
    print('Olá, como vai?')

saudacao() #aqui estou chamando a função, então ele vai funcionar

for i in range(5):
    saudacao()

# nome = 'Maria' #essa função é uma variável
# print('Olá, mundo!') #função para printar um texto, o texto é um parâmetro
# print(f'Olá, {nome}!') #o f serve para printar uma variável

# ----------------------------------------------------------------------------------------------------------------------------------------

def saudacao(x): #o x quer dizer que a função tá esperando alguma coisa
    print(f'Oi, {x}, como vai?')

nome = 'Ana'
saudacao(nome)


#CÁLCULOS
def somar(a, b):
    r = a + b
    print(f'Resposta: {r}')

n1 = 10
n2 = 25
somar(n1, n2)

#-----------------------
def somar(a, b):
    r = a + b
    print(f'Resposta: {r}')

for i in range(3): #isso vc coloca quantas vezes quer que a pergunta repita. é tipo "para cada iten na faixa" (aí vai colocar a quantidade de vezes que quer que repita)
    n1 = int(input('Número 1: ')) #o input serve pra você colocar perguntas que dêem pra responder
    n2 = int(input('Número 2: '))
    somar(n1, n2)

# -----------------------

def somar(a, b):
    r = a + b
    return r

n1 = 50
n2 = 25

resposta = somar(n1, n2)
print(f'O resultado é: {resposta}')
