import random
tentativas=0
acao=''

while acao!='n':
    tentativas+=1
    alea=int(random.randrange(1,100,1))
    print('SEJA BEM VINDO AO ADIVIDADEREMEMENTE\n nele você tem que adivinhar números\n')
    
    num = int(input('Digite um número de 1 a 100: '))
    if num<1 or num>100 or not num:
        print('número invalido!')
    elif num==alea:
        print(f'Você ganhou! \ntentativas({tentativas})\n')
    else:
        print(f'Você perdeu! O número era {alea}\ntentativas({tentativas})\n')

    acao=input('Deseja jogar novamente?(digite \'n\' para parar): ')
