from flask import Flask, jsonify, request
from database import listar_perguntas
from database import (
    listar_perguntas,
    buscar_pergunta,
    registrar_resposta,
    adicionar_xp,
    criar_usuario
)
import database

app = Flask(__name__)


@app.route("/")
def inicio():
    return "Localization Hub API funcionando!"


@app.route("/glossario/<termo>")
def buscar_glossario(termo):
    resultados = database.buscar_termo(termo)

    dados = []

    for linha in resultados:
        dados.append({
            "termo_original": linha[0],
            "traducao": linha[1],
            "idioma_origem": linha[2],
            "idioma_destino": linha[3],
            "contexto": linha[4],
            "projeto": linha[5]
        })

    return jsonify(dados)


@app.route("/glossario")
def listar_glossario():
    resultados = database.listar_glossario()

    dados = []

    for linha in resultados:
        dados.append({
            "termo_original": linha[0],
            "traducao": linha[1],
            "idioma_origem": linha[2],
            "idioma_destino": linha[3],
            "contexto": linha[4],
            "projeto": linha[5]
        })

    return jsonify(dados)

@app.route("/glossario", methods=["POST"])
def adicionar_glossario():
    dados = request.json

    sucesso = database.adicionar_termo(
        dados["project_id"],
        dados["termo_original"],
        dados["traducao"],
        dados["idioma_origem"],
        dados["idioma_destino"],
        dados["contexto"]
    )

    if sucesso:
        return jsonify({"mensagem": "Termo adicionado com sucesso!"})

    return jsonify({"mensagem": "Não foi possível adicionar o termo."}), 500

@app.route("/glossario/<int:glossary_id>", methods=["PUT"])
def atualizar_glossario(glossary_id):
    dados = request.json

    sucesso = database.atualizar_termo(
        glossary_id,
        dados["termo_original"],
        dados["traducao"],
        dados["idioma_origem"],
        dados["idioma_destino"],
        dados["contexto"]
    )

    if sucesso:
        return jsonify({"mensagem": "Termo atualizado com sucesso!"})

    return jsonify({"mensagem": "Não foi possível atualizar o termo."}), 500

@app.route("/glossario/<int:glossary_id>", methods=["DELETE"])
def excluir_glossario(glossary_id):
    sucesso = database.excluir_termo(glossary_id)

    if sucesso:
        return jsonify({"mensagem": "Termo excluído com sucesso!"})

    return jsonify({"mensagem": "Não foi possível excluir o termo."}), 500


@app.route('/perguntas/<int:project_id>', methods=['GET'])
def perguntas(project_id):
    perguntas = listar_perguntas(project_id)

    return jsonify(perguntas)

@app.route("/responder", methods=["POST"])
def responder():
    dados = request.json

    user_id = dados["user_id"]
    criar_usuario(user_id)
    
    question_id = dados["question_id"]
    resposta_escolhida = dados["resposta_escolhida"]

    pergunta = buscar_pergunta(question_id)

    if pergunta is None:
        return jsonify({"mensagem": "Pergunta não encontrada."}), 404

    acertou = resposta_escolhida.upper() == pergunta["resposta_correta"]

    if acertou:
        xp_ganho = pergunta["xp"]
    else:
        xp_ganho = 0

    registrar_resposta(
        user_id,
        question_id,
        resposta_escolhida.upper(),
        acertou,
        xp_ganho
    )

    if acertou:
        adicionar_xp(user_id, xp_ganho)

    return jsonify({
        "acertou": acertou,
        "xp_ganho": xp_ganho
    })

app.run(debug=True)