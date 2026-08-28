import mysql.connector

from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()


def conectar_banco():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("DB_PASSWORD"),
            database="localizationhub"
        )

        return conexao

    except mysql.connector.Error:
        print("Erro ao conectar ao banco de dados.")
        return None


def projeto_existe(project_id):
    conexao = conectar_banco()

    if conexao is None:
        return False

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT project_id
        FROM Projects
        WHERE project_id = %s
    """, (project_id,))

    projeto = cursor.fetchone()

    cursor.close()
    conexao.close()

    return projeto is not None


def termo_existe(glossary_id):
    conexao = conectar_banco()

    if conexao is None:
        return False

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT glossary_id
        FROM Glossary
        WHERE glossary_id = %s
    """, (glossary_id,))

    termo = cursor.fetchone()

    cursor.close()
    conexao.close()

    return termo is not None


def buscar_termo(termo):
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT *
        FROM vw_glossary_completo
        WHERE termo_original LIKE %s
           OR traducao LIKE %s
           OR contexto LIKE %s
    """, (f"%{termo}%", f"%{termo}%", f"%{termo}%"))

    resultados = cursor.fetchall()

    if resultados:
        print("Resultados encontrados:", len(resultados))

        for linha in resultados:
            print("Termo:", linha[0])
            print("Tradução:", linha[1])
            print("Idioma:", linha[2], "→", linha[3])
            print("Contexto:", linha[4])
            print("Projeto:", linha[5])
            print()
    else:
        print("Nenhum resultado encontrado.")

    cursor.close()
    conexao.close()


def tarefas_traducao():
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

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

    cursor.close()
    conexao.close()


def listar_projeto(nome_projeto):
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT *
        FROM vw_glossary_completo
        WHERE project_name LIKE %s
    """, (f"%{nome_projeto}%",))

    resultados = cursor.fetchall()

    if resultados:
        print("Termos encontrados:", len(resultados))

        for linha in resultados:
            print("Termo:", linha[0])
            print("Tradução:", linha[1])
            print("Idioma:", linha[2], "→", linha[3])
            print("Contexto:", linha[4])
            print("Projeto:", linha[5])
            print()
    else:
        print("Nenhum termo encontrado nesse projeto.")

    cursor.close()
    conexao.close()


def exportar_glossario():
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM vw_glossary_completo")

    resultados = cursor.fetchall()

    colunas = [
        "termo_original",
        "traducao",
        "idioma_origem",
        "idioma_destino",
        "contexto",
        "projeto"
    ]

    df = pd.DataFrame(resultados, columns=colunas)

    df.to_csv("glossario.csv", index=False)

    print("Glossário exportado com sucesso!")

    cursor.close()
    conexao.close()


def adicionar_termo(project_id, termo_original, traducao, idioma_origem, idioma_destino, contexto):
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO Glossary (
            project_id,
            termo_original,
            traducao,
            idioma_origem,
            idioma_destino,
            contexto
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        project_id,
        termo_original,
        traducao,
        idioma_origem,
        idioma_destino,
        contexto
    ))

    conexao.commit()

    print("Termo adicionado com sucesso!")

    cursor.close()
    conexao.close()


def atualizar_termo(glossary_id, termo_original, traducao, idioma_origem, idioma_destino, contexto):
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE Glossary
        SET termo_original = %s,
            traducao = %s,
            idioma_origem = %s,
            idioma_destino = %s,
            contexto = %s
        WHERE glossary_id = %s
    """, (
        termo_original,
        traducao,
        idioma_origem,
        idioma_destino,
        contexto,
        glossary_id
    ))

    conexao.commit()

    print("Termo atualizado com sucesso!")

    cursor.close()
    conexao.close()


def excluir_termo(glossary_id):
    conexao = conectar_banco()

    if conexao is None:
        return

    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM Glossary
        WHERE glossary_id = %s
    """, (glossary_id,))

    conexao.commit()

    print("Termo excluído com sucesso!")

    cursor.close()
    conexao.close()