import json
import os
from time import sleep

os.system('cls')

CAMINHO_DADOS = os.path.join(os.path.dirname(__file__), 'dados.json')


def carregar_gastos():
    '''Carrega o arquivo dados.json no fluxo do programa principal'''
    if not os.path.exists(CAMINHO_DADOS):
        salvar_gastos([])

    with open(CAMINHO_DADOS, 'r', encoding='utf-8') as arquivo:
        conteudo = arquivo.read().strip()

        if conteudo == '':
            return []

        return json.loads(conteudo)


def salvar_gastos(lista_de_gastos):
    '''Salva os dados da lista_de_gastos dentro do arquivo JSON'''
    with open(CAMINHO_DADOS, 'w', encoding='utf-8') as arquivo:
        json.dump(lista_de_gastos, arquivo, indent=4, ensure_ascii=False)


def exibir_menu():
    '''Exibe o menu principal do programa'''
    print('> > > Menu Inicial < < <')
    print(
        '1 - Adicionar Gasto\n'
        '2 - Listar gastos\n'
        '3 - Ver total gasto\n'
        '4 - Remover Gasto\n'
        '5 - Editar Gasto\n' \
        '0 - Sair'
    )


def ler_int(mensagem):
    '''Faz o tratamento de um número inteiro'''
    while True:
        try:
            num = int(input(f'{mensagem}'))
            return num
        except ValueError:
            print('Favor insira um número válido1!')


def ler_float(mensagem):
    '''Faz o tratamento de um número Flutuante (Float)'''
    while True:
        try:
            num = float(input(f'{mensagem}'))
            return num
        except ValueError:
            print('Favor insira um valor válido!')


def adicionar_gasto():
    '''Adiciona um gasto e salva esse gasto no arquivo'''
    lista_de_gastos = carregar_gastos()

    print()
    nome = input('Nome do gasto: ').capitalize().strip()
    valor = ler_float(mensagem= 'Valor do gasto: R$')
    categoria = input('Categoria: ').capitalize().strip()
    print('Cadastrado com sucesso!')
    print()

    gastos = {
        'nome': nome,
        'valor': valor,
        'categoria': categoria
    }

    lista_de_gastos.append(gastos)
    salvar_gastos(lista_de_gastos)


def listar_gastos():
    '''Faz a listagem de todos os gastos salvos'''
    lista_de_gastos = carregar_gastos()
    os.system('cls')

    if len(lista_de_gastos) == 0:
        print()
        print('Nenhum gasto para listar')
        print()
        return

    print('> > > GASTOS CADASTRADOS < < <')
    for indice, valores in enumerate(lista_de_gastos):
        print(f"{indice + 1}. {valores['nome']} | R$ {valores['valor']:.2f} | {valores['categoria']}")

    print()


def ver_total_gasto():
    '''Faz a soma de todos os gastos'''
    lista_de_gastos = carregar_gastos()

    if len(lista_de_gastos) == 0:
        print()
        print('Ainda nao tem nenhum gasto cadastrado!')
        print()

    else:
        total = 0
        listar_gastos()
        print()
        for valores in lista_de_gastos:
            total += valores['valor']
        print(f'Total gasto: R$ {total:.2f}')
        print()


def remover_gasto():
    '''Faz a remoção de um gasto salvo'''
    lista_de_gastos = carregar_gastos()
    listar_gastos()

    if len(lista_de_gastos) == 0:
        print('Ainda nao tem nenhum gasto para poder remover')
        print()
    else:
        while True:
            remover = int(input('Qual gasto voce quer remover? '))

            if remover > len(lista_de_gastos) or remover == 0:
                print('Favor escolha um gasto de acordo com o menu!')
                sleep(2)
                listar_gastos()
            else:
                lista_de_gastos.pop(remover - 1)
                salvar_gastos(lista_de_gastos)
                print('Gasto removido com sucesso!')
                print()
                break


def editar_gasto():
    '''Edita um gasto salvo'''
    lista_de_gastos = carregar_gastos()

    if len(lista_de_gastos) == 0:
        print('Ainda não tem nenhum gasto para editar!')
        return
    
    listar_gastos()

    editar = ler_int(mensagem= 'Qual você deseja editar? ')

    while editar < 1 or editar > len(lista_de_gastos):
        print()
        print('Favor escolha um número válido do menu!')
        print()
        editar = ler_int(mensagem= 'Qual você deseja editar? ')

    lista_de_gastos[editar-1]['nome'] = input('Novo nome: ')
    lista_de_gastos[editar-1]['valor'] = ler_float('Novo valor: ')
    lista_de_gastos[editar-1]['categoria'] = input('Nova categoria: ')

    salvar_gastos(lista_de_gastos)

while True:
    '''Linha principal de fluxo do programa'''
    exibir_menu()

    escolha = int(input('Escolha: '))

    if escolha == 0:
        print('Obrigado por utilizar o programa!')
        break

    elif escolha == 1:
        adicionar_gasto()

    elif escolha == 2:
        listar_gastos()

    elif escolha == 3:
        ver_total_gasto()

    elif escolha == 4:
        remover_gasto()

    elif escolha == 5:
        editar_gasto()

    else:
        print('Favor escolha um numero valido do menu!')
