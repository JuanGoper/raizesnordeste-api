#Camada de schemas, para organização dos dados em estrutura lógica

from pydantic import BaseModel, Field

#Valores que serão aceitos e depois exibidos no swagger
EMAIL = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"  #validação de formato de emails

class Saida(BaseModel): #Saída a partir dos dados do banco de dados
    model_config = {"from_attributes": True}

#Classes de dados de usuários
class RegistroIn(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    email: str = Field(pattern=EMAIL, max_length=160)
    senha: str = Field(min_length=8, max_length=72)
    aceiteTermos: bool
    consentimentoFidelidade: bool = False

class LoginIn(BaseModel):
    email: str
    senha: str

class TokenOut(BaseModel):
    accessToken: str
    tokenType: str = "Bearer"

class UsuarioOut(Saida): #Não retorna senha
    id: int
    nome: str
    email: str
    perfil: str
    pontos: int