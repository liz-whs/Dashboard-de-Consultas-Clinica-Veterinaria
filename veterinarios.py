"""
3. Módulo de Cadastro de Veterinários
Controle dos profissionais da clínica.
- Funcionalidades:
Cadastrar veterinário
Editar informações
Excluir cadastro
Buscar veterinário
Listar veterinários
- Informações armazenadas:
Nome
CRMV
Especialidade
Telefone
Horários disponíveis
"""
import pickle

def cadastro():
    veterinarios = []

    while True:
        nome = input("Digite o nome do veterinário: ")

        if nome == "":
            break

        crmv = input("Digite o CRMV do veterinário: ")
        espec = input("Digite a especialidade do veterinário: ")
        tele = input("Digite o telefone do veterinário: ")

        lista_horario = []

        while True:
            hora = input("Digite um horário disponível (ENTER para parar): ")

            if hora == "":
                break

            lista_horario.append(hora)

        dict_vet = {
            "Nome": nome,
            "CRMV": crmv,
            "Especialidade": espec,
            "Telefone": tele,
            "Lista Horários": lista_horario
        }

        veterinarios.append(dict_vet)

    return veterinarios


def listar_veterinarios(veterinarios):
    for vet in veterinarios:
        print("\n-------------------")
        print("Nome:", vet["Nome"])
        print("CRMV:", vet["CRMV"])
        print("Especialidade:", vet["Especialidade"])
        print("Telefone:", vet["Telefone"])
        print("Horários:", vet["Lista Horários"])


def buscar_veterinario(veterinarios):
    nome = input("Digite o nome do veterinário: ")

    for vet in veterinarios:
        if vet["Nome"].lower() == nome.lower():
            print(vet)
            return vet

    print("Veterinário não encontrado.")
    return None


def editar_veterinario(veterinarios):
    nome_busca = input("Digite o nome do veterinário que deseja editar: ")

    for vet in veterinarios:
        if vet["Nome"].lower() == nome_busca.lower():

            print("Veterinário encontrado!")

            novo_tel = input("Novo telefone: ")
            nova_espec = input("Nova especialidade: ")

            vet["Telefone"] = novo_tel
            vet["Especialidade"] = nova_espec

            print("Dados atualizados com sucesso!")
            return

    print("Veterinário não encontrado.")


def editar_horarios(veterinarios):
    nome_busca = input("Digite o nome do veterinário: ")

    for vet in veterinarios:
        if vet["Nome"].lower() == nome_busca.lower():

            while True:
                print("\nHorários atuais:")
                print(vet["Lista Horários"])

                print("\n1 - Adicionar horário")
                print("2 - Remover horário")
                print("3 - Alterar horário")
                print("4 - Sair")

                opcao = input("Escolha uma opção: ")

                if opcao == "1":
                    novo_horario = input("Digite o novo horário: ")
                    vet["Lista Horários"].append(novo_horario)
                    print("Horário adicionado!")

                elif opcao == "2":
                    remover = input("Digite o horário que deseja remover: ")

                    if remover in vet["Lista Horários"]:
                        vet["Lista Horários"].remove(remover)
                        print("Horário removido!")
                    else:
                        print("Horário não encontrado.")

                elif opcao == "3":
                    antigo = input("Digite o horário antigo: ")

                    if antigo in vet["Lista Horários"]:
                        indice = vet["Lista Horários"].index(antigo)
                        novo = input("Digite o novo horário: ")
                        vet["Lista Horários"][indice] = novo
                        print("Horário alterado!")
                    else:
                        print("Horário não encontrado.")

                elif opcao == "4":
                    print("Edição encerrada.")
                    break

                else:
                    print("Opção inválida.")

            return

    print("Veterinário não encontrado.")


def excluir_veterinario(veterinarios):
    nome = input("Digite o nome do veterinário que deseja excluir: ")

    for vet in veterinarios:
        if vet["Nome"].lower() == nome.lower():
            veterinarios.remove(vet)
            print("Veterinário removido com sucesso!")
            return

    print("Veterinário não encontrado.")