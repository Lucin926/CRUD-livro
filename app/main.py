from fastapi import FastAPI, HTTPException
from uuid import uuid4
from typing import List
from schemas import Criarlivro, Livro, Criaravaliacao, Avaliacao
from banco import livros, avaliacoes

app = FastAPI (title="API de criação e avaliações de livro")

@app.post("/livros", response_model= Livro) # O "response_model = Livro" retorna o formado de dadods, como os dados irão retornar, "Livro" tem id, descrição, autor, tiulo, então consequetimento o formato de dado irá retrnar assim na API
async def criar_livro(livro: Criarlivro): # (livro: ) parametro da função que recebe dados
    novo_livro = {
        "id": str(uuid4()),
        "titulo": livro.titulo,
        "autor": livro.autor,
        "descricao": livro.descricao
    }

    livros.append(novo_livro)
    return novo_livro

@app.get("/livros", response_model= List[Livro]) # Já esse "response_model= List[Livro]" serve pra listar todos os curso, que no casdo será uma losta de cursos inteiros
async def listalivros():
    return livros

@app.get("/livros/{livro_id}", response_model= Livro) # O "response_model = Livro" retorna o formado de dadods, como os dados irão retornar, "Livro" tem id, descrição, autor, tiulo, então consequetimento o formato de dado irá retrnar assim na API
async def listalivrounico(livro_id: str): # (livro_id )parametro da função que recebe dados
    for livro in livros:
        if livro["id"] == livro_id:
            return livro
        raise HTTPException (status_code= 404, detail = "Livro não encontrado")

@app.delete("/livros/{livro_id}")
async def deletar_livro(livro_id: str):
    for index, livro in enumerate(livros):
        if livro["id"] == livro_id: # verifica se o id do livro atual é igual ao id recebido na URL
            livros.pop(index)
            return {"Mensagem": "Livro deletado com sucesso"}
        raise HTTPException (status_code=404, detail= "Livro não encontrado")
    







if __name__ == "__main__":
    import uvicorn 

    uvicorn.run("main:app", host="0.0.0.0", port=8000)