import json
import os

FILE_PATH = "progresso.json"


def salvar_dados(usuario_obj):
    dados = {
        "nome": usuario_obj.nome,
        "cargo": usuario_obj.cargo_alvo,
        "horas": usuario_obj.horas_estudadas,
        "pontuacao": usuario_obj.pontuacao_geral
    }
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
        print("\n Progresso salvo com sucesso")


def carregar_dados():
    if not os.path.exists(FILE_PATH):
        return None
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)
