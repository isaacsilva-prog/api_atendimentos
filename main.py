from fastapi import FastAPI, HTTPException
import json, os
from datetime import date
from pydantic import BaseModel

app = FastAPI()

class Dados(BaseModel):
    telefone: str
    ticket: str
    atendente: str
    bot: str


@app.post("/cria_campo")
def criar(dados: Dados):
    dadosCampo = {
        "telefone": dados.telefone,
        "ticket": dados.ticket,
        "atendente": dados.atendente,
    }

    nome_arquivo = f"{date.today()}.json"

    # Se o arquivo existir, carrega o conteúdo
    if os.path.exists(nome_arquivo):
        with open(nome_arquivo, "r", encoding="utf-8") as f:
            dados_existentes = json.load(f)
    else:
        dados_existentes = []

    # Adiciona novo registro
    dados_existentes.append(dadosCampo)

    # Salva novamente o arquivo
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        json.dump(dados_existentes, f, ensure_ascii=False, indent=2)

    return {"total": len(dados_existentes), "message": "Dado adicionado com sucesso!"}


@app.get("/buscar_atendimentos")
def buscar(atendente: str):
    nome_arquivo = f"{date.today()}.json"

    # Verifica se o arquivo existe
    if not os.path.exists(nome_arquivo):
        raise HTTPException(status_code=404, detail="Nenhum atendimento encontrado para hoje.")

    with open(nome_arquivo, "r", encoding="utf-8") as f:
        dados_existentes = json.load(f)

    # Filtra os atendimentos pelo nome do atendente
    atendimentos_filtrados = [d for d in dados_existentes if d["atendente"] == atendente]

    # Caso não encontre nenhum
    if not atendimentos_filtrados:
        raise HTTPException(status_code=404, detail=f"Nenhum atendimento encontrado para '{atendente}'.")

    return {
        "atendente": atendente,
        "total": len(atendimentos_filtrados),
        "atendimentos": atendimentos_filtrados
    }
