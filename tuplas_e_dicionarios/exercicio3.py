agenda = {
    "Ana": "11 91234-5678",
    "Bruno": "11 98765-4321",
    "Carla": "11 99999-0000"
}

nome = input("Digite o nome do contato: ")

telefone = agenda.get(nome, "Contato não encontrado")
print(telefone)