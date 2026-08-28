import database

print("Localization Hub iniciado!")

while True:
    print()
    print("================================")
    print("       LOCALIZATION HUB")
    print("================================")
    print("1 - Buscar termo")
    print("2 - Ver tarefas")
    print("3 - Listar projeto")
    print("4 - Exportar glossário")
    print("5 - Adicionar termo")
    print("6 - Atualizar termo")
    print("7 - Excluir termo")
    print("8 - Sair")  
    print()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        termo = input("🔎 Digite um termo para buscar: ")
        database.buscar_termo(termo)

    elif opcao == "2":
        database.tarefas_traducao()

    elif opcao == "3":
        nome_projeto = input("📁 Digite o nome do projeto: ")
        database.listar_projeto(nome_projeto)

    elif opcao == "4":
        database.exportar_glossario()

    elif opcao == "5":
        project_id = int(input("ID do projeto: "))

        if database.projeto_existe(project_id):
            termo_original = input("Termo original: ")
            traducao = input("Tradução: ")
            idioma_origem = input("Idioma de origem: ")
            idioma_destino = input("Idioma de destino: ")
            contexto = input("Contexto: ")

            database.adicionar_termo(
                project_id,
                termo_original,
                traducao,
                idioma_origem,
                idioma_destino,
                contexto
            )
        else:
            print("Projeto não encontrado. Termo não foi adicionado.")

    elif opcao == "6":
        glossary_id = int(input("ID do termo que deseja atualizar: "))

        if database.termo_existe(glossary_id):
            termo_original = input("Novo termo original: ")
            traducao = input("Nova tradução: ")
            idioma_origem = input("Novo idioma de origem: ")
            idioma_destino = input("Novo idioma de destino: ")
            contexto = input("Novo contexto: ")

            database.atualizar_termo(
                glossary_id,
                termo_original,
                traducao,
                idioma_origem,
                idioma_destino,
                contexto
            )
        else:
            print("Termo não encontrado. Nada foi atualizado.")

    elif opcao == "7":
        glossary_id = int(input("ID do termo que deseja excluir: "))

        if database.termo_existe(glossary_id):
            database.excluir_termo(glossary_id)
        else:
            print("Termo não encontrado. Nada foi excluído.")

    elif opcao == "8":
        break

    else:
        print("Opção inválida.")
        