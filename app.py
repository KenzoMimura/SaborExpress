import os

restaurantes = [{"nome": "Pizzaria do Zé", "categoria": "Pizzaria", "ativo": True}, 
                {"nome": "Churrascaria do João", "categoria": "Churrascaria", "ativo": False}, 
                {"nome": "Sushi House", "categoria": "Japonesa", "ativo": False}, 
                {"nome": "Hamburgueria do Carlos", "categoria": "Hamburgueria", "ativo": False}, 
                {"nome": "Lanchonete do João", "categoria": "Lanchonete", "ativo": False}]



def exibir_nome_do_programa():
    '''Essa função é responsável por exibir o nome do programa de forma estilizada, utilizando caracteres ASCII para criar um design visualmente atraente. O nome do programa é "Gerenciador de Restaurantes" e é exibido em letras maiúsculas com um estilo de arte ASCII.'''
    print('''

░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░\n
      ''')

def exibir_menu():
    ''' Essa função é responsável por exibir o menu principal do programa, apresentando as opções disponíveis para o usuário. O menu é exibido com uma formatação clara e organizada para facilitar a leitura.'''
    print('1. Cadastrar um Restaurante')
    print('2. Listar Restaurantes Cadastrados')
    print('3. Alterar Status do Restaurante')
    print('4. Sair\n')

def finalizar_app():
    ''' Essa função é responsável por exibir uma mensagem de saída do programa e finalizar a execução. Ela chama a função exibir_subtitulo para mostrar a mensagem formatada antes de encerrar o programa.'''
    exibir_subtitulo('Saindo do programa...')

def voltar_ao_menu():
    '''Essa função é responsável por pausar a execução do programa, aguardando o usuário pressionar a tecla Enter para voltar ao menu principal.'''
    input('\nPressione Enter para voltar ao menu...')
    main()

def opcao_invalida():
    '''Essa função é responsável por exibir uma mensagem de opção inválida e chamar a função voltar_ao_menu para retornar ao menu principal.'''
    print('Opção inválida, tente novamente.\n')
    voltar_ao_menu()

def exibir_subtitulo(texto):
    ''' Essa função é responsável por exibir um subtítulo formatado, limpando a tela antes de exibir o texto. O subtítulo é exibido com linhas acima e abaixo do texto para destacá-lo.'''
    os.system('cls' if os.name == 'nt' else 'clear')
    linha = '-' * (len(texto))
    print(linha)
    print(texto)
    print(linha + '\n')

def cadastrar_restaurante():
    ''' Essa função é responsável por cadastrar um novo restaurante, solicitando o nome e a categoria do restaurante ao usuário. O restaurante é adicionado à lista de restaurantes com o status "ativo" definido como False.'''
    exibir_subtitulo('Cadastrar Restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante a ser cadastrado: ')
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_restaurante = {"nome": nome_do_restaurante,
    "categoria": categoria,"ativo": False}
    restaurantes.append(dados_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!\n')
    voltar_ao_menu()

def listar_restaurantes():
    ''' Essa função é responsável por listar todos os restaurantes cadastrados, exibindo o nome, a categoria e o status de cada restaurante.'''
    exibir_subtitulo('Listar Restaurantes')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = restaurante['ativo']
        print(f'- {nome_restaurante.ljust(25)} | Categoria: {categoria.ljust(25)} | Ativo: {"Sim" if ativo else "Não"}')
    print('')
    voltar_ao_menu()

def alterar_status_restaurante():
    ''' Essa função é responsável por alterar o status de um restaurante, solicitando o nome do restaurante ao usuário. O status é invertido (ativo para inativo e vice-versa).'''
    exibir_subtitulo('Alterar status do restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja alterar o status: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_do_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem_status = f'O Restaurante {nome_do_restaurante} foi ativado com sucesso!' if restaurante['ativo'] else f'O Restaurante {nome_do_restaurante} foi desativado com sucesso!'
            print(mensagem_status)
            break

    if not restaurante_encontrado:
        print(f'Não foi encontrado um restaurante com o nome {nome_do_restaurante}.')

    voltar_ao_menu()

def escolher_opcao():
    ''' Essa função é responsável por solicitar ao usuário que escolha uma opção do menu, validando a entrada e chamando a função correspondente à opção escolhida. Se a opção for inválida, a função opcao_invalida é chamada para exibir uma mensagem de erro e retornar ao menu.'''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Você escolheu a opção {opcao_escolhida}')

        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alterar_status_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    '''Essa função é a função principal do programa, responsável por iniciar a execução do aplicativo. Ela limpa a tela, exibe o nome do programa, o menu e solicita ao usuário que escolha uma opção para interagir com o sistema de gerenciamento de restaurantes.'''
    os.system('cls' if os.name == 'nt' else 'clear')
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcao()

if __name__ == '__main__':
    main()