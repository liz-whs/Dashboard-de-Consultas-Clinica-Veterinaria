import pickle

ARQUIVO = "dados_animais.pkl"

#Arquivo p/ pickle
def carregar_animais():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_animais(animais):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(animais, arquivo)

#Funções

def gerar_id(animais):
    if len(animais) == 0:
        return 1
    else:
        return animais[-1]["id_animal"] + 1
    
def cadastrar_animal(animais):
    animal = {
        "id_animal": gerar_id(animais),
        "nome": input("Nome do animal: "),
        "especie": input("Especie do animal: "),
        "raca": input("Raça do animal: "),
        "idade": input("Idade do animal: "),
        "peso": input("Peso do animal: "),
        "sexo": input("Sexo do animal: "),
        "id_tutor": int(input("ID do tutor: ")),
    }
    animais.append(animal)
    salvar_animais(animais)
    print("Animal cadastrado com sucesso!")

def listar_animais(animais):
    if len(animais) == 0:
        print("Nenhum animal cadastrado")
        return
    for animal in animais:
        print(f"""
ID: {animal["id_animal"]}
Nome: {animal["nome"]}
Espécie: {animal["especie"]}
Raça: {animal["raca"]}
Idade: {animal["idade"]}
Peso: {animal["peso"]}
Sexo: {animal["sexo"]}
ID Tutor: {animal["id_tutor"]}
-------------------------
""")

def buscar_animal(animais):
    nome = input("Digite o nome do animal: ")
    for animal in animais:
        if animal["nome"].lower() == nome.lower():   
            print(f"""
ID: {animal["id_animal"]}
Nome: {animal["nome"]}
Espécie: {animal["especie"]}
Raça: {animal["raca"]}
Idade: {animal["idade"]}
Peso: {animal["peso"]}
Sexo: {animal["sexo"]}
ID Tutor: {animal["id_tutor"]}
""")
            return
    print("Animal não encontrado.")

def editar_animal(animais):
    id_animal = int(input("Digite o ID do animal: "))
    for animal in animais:
        if animal["id_animal"] == id_animal:
            animal["nome"] = input("Novo nome: ")
            animal["especie"] = input("Nova espécie:")
            animal["raca"] = input("Nova raça: ")
            animal["idade"] = input("Nova idade: ")
            animal["peso"] = input("Novo peso: ")
            animal["sexo"] = input("Novo sexo: ")
            animal["id_tutor"] = input("Novo ID do tutor: ")
            salvar_animais(animais)
            print("Animal atualizado com sucesso!")
            return
    print("Animal não encontrado.")

def excluir_animal(animais):
    id_animal = int(input("Digite o ID do animal: "))
    for animal in animais:
        if animal["id_animal"] == id_animal:
            animais.remove(animal)
            salvar_animais(animais)
            print("Animal removido com sucesso!")
            return
    print("Animal não encontrado.")

def menu_animais():
    animais = carregar_animais()
    while True:
        print("""
1 - Cadastrar animal
2 - Listar animais
3 - Buscar animal
4 - Editar animal
5 - Excluir animal
0 - Sair
""")
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            cadastrar_animal(animais)
        elif opcao == '2':
            listar_animais(animais)
        elif opcao == '3':
            buscar_animal(animais)
        elif opcao == '4':
            editar_animal(animais)
        elif opcao == '5':
            excluir_animal(animais)
        elif opcao == '0':
            break
if __name__ == "__main__":
    menu_animais()