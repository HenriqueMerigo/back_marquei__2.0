from flask import Flask, Blueprint, app, request, jsonify
from datetime import datetime
from funcionario.service.create_funcionario import cria_funcionario
from log import logging

agora = datetime.now()

@app.route("/create_funcionario", methods=["POST"])
def create_funcionario():
    data = agora
    ds_nome = data.get("ds_nome")
    dt_nascimento = data.get("dt_nascimento")

    logging("Valores recebidos com sucesso.")
    logging(f"ds_nome: {ds_nome}, dt_nascimento: {dt_nascimento}")

    if not ds_nome:
        logging("Erro: ds_nome é obrigatório.")
        return jsonify({"error": "ds_nome precisa ter um valor"}), 400
    if not dt_nascimento:
        logging("Erro: dt_nascimento é obrigatório.")
        return jsonify({"error": "dt_nascimento precisa ter um valor"}), 400

    logging("Valores validados com sucesso.")

    try:
        cria_funcionario(ds_nome, dt_nascimento)
        logging("Funcionario criado com sucesso.")
        return jsonify({"message": "Funcionario created successfully"}), 201
    
    except Exception as e:
        logging(f"Erro ao criar funcionario: {str(e)}")
        return jsonify({"error": str(e)}), 500