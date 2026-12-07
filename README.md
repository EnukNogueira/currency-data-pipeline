# Currency Data Pipeline

Montei uma API em Python pra entender o caminho de uma cotação: buscar os dados em uma API externa, ler o JSON e devolver só a informação que interessa.

O [código](projeto_dolar.py) consulta até 30 registros de USD/BRL na AwesomeAPI. Em vez de retornar a lista inteira, ele procura uma **cotação de compra** (`bid`) igual à que você digitou e devolve a primeira data encontrada. Se não houver uma correspondência exata, devolve uma mensagem dizendo que não encontrou o valor.

## Testar no computador

Com Python instalado, rode estes comandos na raiz do repositório:

```bash
python -m pip install fastapi requests uvicorn
python -m uvicorn projeto_dolar:app --reload
```

Abra [a documentação interativa](http://127.0.0.1:8000/docs) e experimente `GET /cotacao-dolar` passando um valor em `pesquisa`. Por exemplo: `/cotacao-dolar?pesquisa=5.72`. Esse valor é só um exemplo: o resultado depende do que a AwesomeAPI devolver na hora.

A consulta precisa de conexão com a internet. A aplicação não guarda histórico próprio nem faz uma busca por valores aproximados.

**Enuk Nogueira** · [LinkedIn](https://www.linkedin.com/in/enuknogueira/)
