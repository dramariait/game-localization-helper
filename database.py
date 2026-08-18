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

print("================================")
print("       LOCALIZATION HUB")
print("================================")

while True:
    termo = input("🔎 Digite um termo para buscar (ou 'sair'): ")

    if termo.lower() == "sair":
        break

    buscar_termo(termo)
    
cursor.close()
conexao.close()