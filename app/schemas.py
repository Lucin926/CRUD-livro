from pydantic import BaseModel, Field

class Criarlivro (BaseModel):
    titulo: str
    autor: str
    descricao: str

class Livro (Criarlivro):
    id: str

class Criaravaliacao (BaseModel):
    livro_id: str
    nota: int = Field (ge= 1, le=10)
    comentario: str

class Avaliacao (BaseModel):
    id: str
    livro_id: str
    nota: int
    comentario: str