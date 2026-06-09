"""
Módulo de Cadastro de Clientes: o módulo tem como objetivo realizar o gerenciamento 
das informações dos tutores dos animais atendidos pela clínica veterinária.
cadastro de novos clientes
atualização de informações
exclusão de registros 
busca de clientes específicos 
listagem completa dos clientes cadastrados.
O sistema armazena dados importantes como nome, 
CPF, telefone, e-mail, endereço e os animais vinculados ao cliente, 
"""
import random
import pickle

ARQUIVO = "dados_tutores.pkl"

#Arquivo p/ pickle
def carregar_tutores():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_tutores(tutores):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(tutores, arquivo)


def cadastrar_tutor(tutores):

    nome = input("Insira o nome do tutor: ")
    cpf = input("Insira o CPF do tutor: ")
    telefone = input("Insira o telefone do tutor: ")
    email = input("Insira o e-mail do tutor: ")
    endereco = input("Insira o endereço do tutor: ")
    id_tutor = random.randint(1000, 3000)

    animais = []
    qtd = int(input("Quantos animais deseja vincular? "))

    for i in range(qtd):
        nome_animal = input("Insira o nome do animal: ")
        animais.append(nome_animal)

    tutor = {
        "id": id_tutor,
        "nome": nome,
        "cpf": cpf,
        "telefone": telefone,
        "email": email,
        "endereco": endereco,
        "animais": animais
    }
    tutores.append(tutor)
    salvar_tutores(tutores)
    print("Cliente cadastrado com sucesso!")
    print("ID do cliente:", id_tutor)



def listar_tutor(tutores):
    if len(tutores) == 0:
        print("Nenhum tutor encontrado.")
    else:
        for tutor in tutores:
            print("\n----------------")
            print("ID:", tutor["id"])
            print("Nome:", tutor["nome"])
            print("CPF:", tutor["cpf"])
            print("Telefone:", tutor["telefone"])
            print("E-mail:", tutor["email"])
            print("Endereço:", tutor["endereco"])
            print("Animais:", tutor["animais"])



def buscar_tutor(tutores):
    id_tutor = int(input("insira o ID: "))
    for tutor in tutores:
            if tutor["id"] == id_tutor:
                print("\nTutor encontrado!")
                print(tutor)
                return
    else:
        print("Tutor não encontrado.")



def editar_tutor(tutores):
    id = int(input("insira o ID: "))
    for tutor in tutores:
        if tutor["id"] == id:
            tutor["telefone"] = input("Novo telefone: ")
            tutor["email"] = input("Novo e-mail: ")
            salvar_tutores(tutores)
            print("Tutor atualizado!")
            return
    print("Tutor não encontrado.")



def excluir_tutor(tutores):
    id = int(input("Insira o ID: "))
    for tutor in tutores:
        if tutor["id"] == id:
            tutores.remove(tutor)
            salvar_tutores(tutores)
            print("Tutor removido!")
            return
    else:
        print("Tutor não encontrado.")


def menu_tutor():
    tutores = carregar_tutores()
    while True:
        print("""
1 - Cadastrar tutor
2 - Listar tutores
3 - Buscar tutor
4 - Editar tutor
5 - Excluir tutor
0 - Sair
""")
        opcao = input("Escolha: ")
        if opcao == "1":
            cadastrar_tutor(tutores)
        elif opcao == "2":
            listar_tutor(tutores)
        elif opcao == "3":
            buscar_tutor(tutores)
        elif opcao == "4":
            editar_tutor(tutores)
        elif opcao == "5":
            excluir_tutor(tutores)
        elif opcao == "0":
            print("Sistema encerrado.")
            break
        else:
            print("Opção inválida.")
if __name__ == "__main__":
    menu_tutor()