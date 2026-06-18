import os

restaurantes = [{"nome": "Pizzaria do Zé", "categoria": "Pizzaria", "ativo": True}, 
                {"nome": "Churrascaria do João", "categoria": "Churrascaria", "ativo": False}, 
                {"nome": "Sushi House", "categoria": "Japonesa", "ativo": False}, 
                {"nome": "Hamburgueria do Carlos", "categoria": "Hamburgueria", "ativo": False}, 
                {"nome": "Lanchonete do João", "categoria": "Lanchonete", "ativo": False}]



def exibir_nome_do_programa():
    print('''

░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░\n
      ''')

def exibir_menu():
    print('1. Cadastrar um Restaurante')
    print('2. Listar Restaurantes Cadastrados')
    print('3. Alterar Status do Restaurante')
    print('4. Sair\n')

def finalizar_app():
    exibir_subtitulo('Saindo do programa...')

def voltar_ao_menu():
    input('\nPressione Enter para voltar ao menu...')
    main()

def opcao_invalida():
    print('Opção inválida, tente novamente.\n')
    voltar_ao_menu()

def exibir_subtitulo(texto):
    os.system('cls' if os.name == 'nt' else 'clear')
    print(texto + '\n')

def cadastrar_restaurante():
    exibir_subtitulo('Cadastrar Restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante a ser cadastrado: ')
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ')
    dados_restaurante = {"nome": nome_do_restaurante,
    "categoria": categoria,"ativo": False}
    restaurantes.append(dados_restaurante)
    print(f'Restaurante {nome_do_restaurante} cadastrado com sucesso!\n')
    voltar_ao_menu()

def listar_restaurantes():
    exibir_subtitulo('Listar Restaurantes')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = restaurante['ativo']
        print(f'- {nome_restaurante} | Categoria: {categoria} | Ativo: {"Sim" if ativo else "Não"}')
    print('')
    voltar_ao_menu()

def alterar_status_restaurante():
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
    os.system('cls' if os.name == 'nt' else 'clear')
    exibir_nome_do_programa()
    exibir_menu()
    escolher_opcao()

if __name__ == '__main__':
    main()