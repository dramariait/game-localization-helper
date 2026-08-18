import mysql.connector

from dotenv import load_dotenv
import os

load_dotenv()
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_PASSWORD"),
    database="localizationhub"
)

cursor = conexao.cursor()


def buscar_termo(termo):
    cursor.execute("""
        SELECT Glossary.*, Projects.project_name
        FROM Glossary
        JOIN Projects
        ON Glossary.project_id = Projects.project_id
        WHERE Glossary.termo_original LIKE %s
           OR Glossary.traducao LIKE %s
           OR Glossary.contexto LIKE %s
    """, (f"%{termo}%", f"%{termo}%", f"%{termo}%"))

    resultados = cursor.fetchall()

    if resultados:
        print("Resultados encontrados:", len(resultados))

        for linha in resultados:
            print("Termo:", linha[2])
            print("Tradução:", linha[3])
            print("Idioma:", linha[4], "→", linha[5])
            print("Contexto:", linha[6])
            print("Projeto:", linha[7])
            print()
    else:
        print("Nenhum resultado encontrado.")

def tarefas_traducao():
    cursor.execute("""
        SELECT Projects.project_name,
               TranslationTasks.idioma_origem,
               TranslationTasks.idioma_destino,
               TranslationTasks.status,
               TranslationTasks.prazo
        FROM TranslationTasks
        JOIN Projects
        ON TranslationTasks.project_id = Projects.project_id
    """)

    resultados = cursor.fetchall()

    for linha in resultados:
        print("Projeto:", linha[0])
        print("Idioma:", linha[1], "→", linha[2])
        print("Status:", linha[3])
        print("Prazo:", linha[4])
        print()

print("================================")
print("       LOCALIZATION HUB")
print("================================")

while True:
    opcao = input("1 - Buscar termo\n2 - Ver tarefas\n3 - Sair\n")

    if opcao == "1":
        termo = input("🔎 Digite um termo para buscar: ")
        buscar_termo(termo)

    elif opcao == "2":
        tarefas_traducao()

    elif opcao == "3":
        break

    else:
        print("Opção inválida.")


cursor.close()
conexao.close()