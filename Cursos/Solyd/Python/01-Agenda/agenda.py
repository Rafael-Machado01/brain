AGENDA = {}

AGENDA["Rafael"] = {
    "telefone": "99740-2328",
    "email": "rafael.machado.ampudiabr@gmail.com",
    "endereço": "Rua Tres de Maio 756"
}

def show_contacts():
    for contact in AGENDA:
       search_contact(contact)

def search_contact(contact):
    print("Nome:", contact)
    print("Telefone:", AGENDA[contact]["telefone"])
    print("Email:", AGENDA[contact]["email"])
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

def insert_contact(contact):
    telefone = input("Digite o telefone do contato")
    email = input("Digite o email do contato")
    AGENDA[contact] = {"telefone": telefone, "email": email}
    print("Contato inserido com sucesso!")

def remove_contact(contact):
    try:
        AGENDA.pop(contact)
        print("Contato removido com sucesso!")
    except:
        print("Contato inexistente!")
def menu():
    print("-------------------------------------------")
    print('1 - Mostrar todos os contatos')
    print("2 - Mostrar contato especifico")
    print("3 - Incluir contato")
    print("4 - Editar contato")
    print("5 - Excluir contato")
    print("6 - Sair")
    print("-------------------------------------------")
while True:
    menu()
    op = input("Escolha uma opção:")
    if op == "1":
        show_contacts()
    elif op == "2":
        search_contact(input("Digite o nome do contato: "))
    elif op == "3":
        insert_contact(input("Digite o nome do contato: "))
    elif op == "4":
        insert_contact(input("Digite o nome do contato : "))
    elif op == "5":
        remove_contact(input("Digite o nome do contato: "))
    elif op == "6":
        break
    else:
        print("Opção invalida!")