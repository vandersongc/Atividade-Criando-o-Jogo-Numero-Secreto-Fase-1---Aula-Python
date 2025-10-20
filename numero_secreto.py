'''
Instruções
Objetivo: Desenvolver um jogo simples em Python chamado "Número Secreto", utilizando apenas variáveis e estruturas de decisão (if, elif, else).

Instruções
Descrição do Jogo:

O programa deve escolher um número secreto fixo (você pode definir o número no código, por exemplo, numero_secreto = 7).
O jogador deverá adivinhar qual é o número secreto, digitando sua tentativa no console.
Regras:

Se o jogador acertar o número, o programa deve exibir uma mensagem de parabéns: "Parabéns, você acertou o número secreto!".
Se o jogador errar, o programa deve informar se o número digitado foi maior ou menor que o número secreto.
Exemplo:
Entrada do jogador: 5
Saída do programa: "Errou! O número secreto é maior que 5."
O jogador terá apenas uma tentativa nesta fase do jogo.
Requisitos Técnicos:

Use apenas variáveis para armazenar valores e estruturas de decisão (if, elif, else).
Não utilize laços de repetição nesta etapa.
Dicas:

Para capturar a entrada do jogador, utilize a função input().
Não se esqueça de converter a entrada do jogador para o tipo correto (número).
Exemplo de Execução:

Tente adivinhar o número secreto: 5
Errou! O número secreto é maior que 5.
Entrega:

Salve o código em um arquivo chamado numero_secreto.py.
Submeta o arquivo na plataforma Teams

'''

print('*' * 30)
print('\nJogo - Adivinhe o número!\n')
print('*' * 30)

numero_secreto = 7

print('Vamos começar o jogo!\nTente adivinhar qual é o número inteiro secreto!\n')
print('*' * 30)

inp_player = int(input('Digite um número inteiro:'))

if inp_player < numero_secreto:
    print(f'Errou! O número secreto é maior que {inp_player}.')
elif inp_player > numero_secreto:
    print(f'Errou! O número secreto é menor que {inp_player}.')
else:
    print('Parabéns! Você acertou!')
