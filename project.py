import random

def roll_dice():
    side = int(input ('Quantos lados o dado terá? (Opções: 6, 12, 20): '))
    if side != 6 and side != 12 and side != 20:
        print('[ERRO] Opção inválida! Retornando ao menu.')
        return
    input('Pressione ENTER para jogar o dado.')
    result = random.randint(1, side)
    print(f'O dado caiu em: {result}')

def menu(): 
    print('Bem vindo ao simulador de Dado!')

    while True:
        print('--- MENU ---')
        print('[1] Jogar dado')
        print('[2] Sair')

        option = input('Escolha uma opção: ')
        
        if option == '1':
            roll_dice()
            while True:
                print('Deseja jogar novamente?')
                print('[1] Sim')
                print('[2] Voltar ao menu inicial')

                again = input('Escolha uma opção: ')
         
                if again == '1':
                    roll_dice()
                elif again == '2':
                    break
                else:
                    print('[ERRO] Opção inválida! Retornando ao menu.')
                    break

        elif option == '2':
            print('Jogo encerrado!')
        else:
            print('[ERRO] Opção inválida!')

menu()
        