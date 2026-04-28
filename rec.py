# COPIE E COLE ESTE ENUNCIADO NO TERMINAL EM UM ARQUIVO .py. Para executar no terminal use "python3 nome_arquivo.py"
# Use somente o Classroom e o GitHub. Uso do Google ou qualquer tipo de IA = zero!
# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.

# 2) (0,5 p) Crie uma lista com 3 atividades que você gosta de fazer no final de semana.

# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.

# 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de água que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir.

# 6) (1,0 p) Crie um laço de repetição que conta de 1 a 128, mas ao invés de somar 1 no contador, multiplique-o por 2.

nome = "Bruna"
nota_prova = 1.5
serie = 3
turma = "DS B"
print ("olá, meu nome é ", nome ,"e eu tirei", nota_prova , "na prova, eu sou do ", serie , turma  )

lista_atividades = ["sair com meus amigos" , "pintar as unhas", "treinar"]

media = 1.6
if (nota_prova >= media):
    print ("você está acima da média")    
else:
    print ("você está abaixo da média")

def calcular_consumo_agua (peso):

        quantidade_litros = 0.035 * peso

        print(f"Para uma pessoa que pesa {peso} kg, a quatidade ideia de litros por dia é{quantidade_litros: .2f}.")

calcular_consumo_agua(70)

for hobby in lista_atividades:
    print(hobby)
    if ("estudar" == hobby):
        print("esse elemento é estudar")
    else:
         print("esse elemento não é estudar")



contador = 1
while (contador <= 128):
        print(contador)
        contador = contador * 2


