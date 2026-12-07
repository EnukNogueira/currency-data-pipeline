from math import isfinite

import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()

URL_COTACOES = "https://economia.awesomeapi.com.br/json/daily/USD-BRL/30"
TEMPO_LIMITE = 5


@app.get("/Bem-vindo")
def bem_vindo():
    return {"Início": "Bem-vindo à API de cotação do dólar!"}


@app.get("/cotacao-dolar")
def obter_cotacao_dolar(pesquisa: float):
    try:
        resposta = requests.get(URL_COTACOES, timeout=TEMPO_LIMITE)
        resposta.raise_for_status()
    except requests.Timeout as erro:
        raise HTTPException(
            status_code=504, detail="A fonte de cotações demorou para responder."
        ) from erro
    except requests.RequestException as erro:
        raise HTTPException(
            status_code=502, detail="Não foi possível consultar a fonte de cotações."
        ) from erro

    try:
        cotacoes = resposta.json()
    except ValueError as erro:
        raise HTTPException(
            status_code=502, detail="A fonte de cotações retornou dados inválidos."
        ) from erro

    if not isinstance(cotacoes, list):
        raise HTTPException(
            status_code=502, detail="A fonte de cotações retornou dados inválidos."
        )

    encontrou_cotacao_valida = False
    for item in cotacoes:
        if not isinstance(item, dict):
            continue

        valor_original = item.get("bid")
        if isinstance(valor_original, bool):
            continue
        try:
            valor = float(valor_original)
        except (TypeError, ValueError, OverflowError):
            continue
        if not isfinite(valor):
            continue

        encontrou_cotacao_valida = True
        if valor == pesquisa:
            data = item.get("create_date") or item.get("timestamp") or "desconhecida"
            return {
                "data_encontrada": data,
                "valor_encontrado": f"O valor do dólar nessa data foi: {valor_original}",
            }

    if cotacoes and not encontrou_cotacao_valida:
        raise HTTPException(
            status_code=502, detail="A fonte de cotações retornou dados inválidos."
        )

    return {"ERRO": "Valor não encontrado na cotação do dólar."}
