import pickle
from animais import carregar_animais
from tutores import carregar_tutores
#from veterinarios import carregar_veterinarios

ARQUIVO = "dados_consultas.pkl"

def carregar_consultas():
    try:
        with open(ARQUIVO, "rb") as arquivo:
            return pickle.load(arquivo)
    except FileNotFoundError:
        return []
    
def salvar_consultas(consultas):
    with open(ARQUIVO, "wb") as arquivo:
        pickle.dump(consultas, arquivo)

def gerar_id(consultas):
    if len(consultas) == 0:
        return 1
    else:
        return consultas[-1]["id"] + 1
    
def mostrar_tutores():
    tutores = carregar_tutores()
    print("\n CLIENTES:")
    for tutor in tutores:
        print(f'{tutor["id"]} - {tutor["nome"]}')

def mostrar_animais():
    animais = carregar_animais()
    print("\nANIMAIS:")
    for animal in animais:
        print(f'{animal["id_animal"]} - {animal["nome"]}')

"""def mostrar_vets():
    veterinarios = carregar_veterinarios()
    print("\nVETERINARIOS:")
    for veterinario in veterinarios:
        print(f"{veterinario["id"]} - {veterinario["nome"]}")"""

def buscar_nome_tutor(id_tutor):
    tutores = carregar_tutores()
    for tutor in tutores:
        if tutor["id_tutor"] == id_tutor:
            return tutor["nome_tutor"]
    return "Tutor não encontrado"
    
def buscar_nome_animal(id_animal):
    animais = carregar_animais()
    for animal in animais:
        if animal["id"] == id_animal:
            return animal["nome"]
    return "Animal não encontrado"
    
"""def buscar_nome_veterinario(id_veterinario):
    veterinarios = carregar_veterinarios["nome"]
    for veterinario in veterinarios:
        if veterinario["id"] == id_veterinarios:
            return veterinario["nome"]
        return "Veterinario não encontrado"""

def cadastrar_consulta(consultas):
    mostrar_tutores()
    mostrar_animais()
    #mostrar_vets()
    consulta = {
        "id": gerar_id(consultas),
        "id_tutor": int(input("ID do tutor")),
        "id_animal": int(input("ID do animal: ")),
        "id_veterinario": int(input("ID do veterinário: ")),
        "data": input("Data da consulta: "),
        "hora": input("Hora da consulta: "),
        "tipo": input("Tipo da consulta: "),
        "status": "Agendada"
    }
    consultas.append(consulta)
    salvar_consultas(consultas)
    print("Consulta agendada com sucesso")

def listar_consultas(consultas):
    for consulta in consultas:
        nome_tutor = buscar_nome_tutor(
            consulta["id_tutor"]
        )
        nome_animal = buscar_nome_animal(
            consulta["id_animal"]
        )
        """nome_veterinario = buscar_nome_veterinario(
            consulta["id_veterinario"]
        )"""
        print(f"""
Consulta: {consulta["id"]}
Cliente: {nome_tutor}
Animal: {nome_animal}
Data: {consulta["data"]}
Hora: {consulta["hora"]}
Tipo: {consulta["tipo"]}
Status: {consulta["status"]}
""") #Veterinário: {nome_veterinario}
if __name__ == "__main__":
    consultas = carregar_consultas()
    cadastrar_consulta(consultas)

def adicionar_consulta(
    id_tutor,
    id_animal,
    data,
    hora,
    tipo
):
    consultas = carregar_consultas()
    consulta = {
        "id": gerar_id(consultas),
        "id_tutor": int(id_tutor),
        "id_animal": int(id_animal),
        "data": data,
        "hora": hora,
        "tipo": tipo,
        "status": "Agendada"
    }
    consultas.append(consulta)
    salvar_consultas(consultas)

