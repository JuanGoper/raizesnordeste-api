#Camada de rotas da API (endpoints), validação de dados, conferência de perfil e início nos serviços

import jwt
from fastapi import APIRouter, Depends, Query
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from app import infra, schemas, services
from app.domain import Usuario

#Autenticação por token JWT
bearer = HTTPBearer(auto_error=False)

def usuario_logado(credenciais=Depends(bearer), db: Session = Depends(infra.get_db)):
    if credenciais is None:
        raise services.erro(401, "Token de acesso não informado.")
    try:
        dados = infra.ler_token(credenciais.credentials)
    except jwt.PyJWTError:
        raise services.erro(401, "Token inválido ou expirado.")
    usuario = db.get(Usuario, int(dados["sub"]))
    if usuario is None or not usuario.ativo:
        raise services.erro(401, "Usuário inexistente ou inativo.")
    return usuario

def checar_perfil(usuario, *perfis):
    if usuario.perfil not in perfis:
        raise services.erro(403, "Seu perfil não tem permissão para esta operação.")

#/auth
auth = APIRouter(prefix="/auth", tags=["Auth"])

@auth.post("/registro", response_model=schemas.UsuarioOut, status_code=201, summary="Cadastra um CLIENTE (exige aceite dos termos)")
def registro(dados: schemas.RegistroIn, db: Session = Depends(infra.get_db)):
    return services.criar_usuario(db, dados)

@auth.post("/login", response_model=schemas.TokenOut, summary="Faz login e devolve o token JWT")
def login(dados: schemas.LoginIn, db: Session = Depends(infra.get_db)):
    return {"accessToken": services.fazer_login(db, dados), "tokenType": "Bearer"}

#/usuarios
usuarios = APIRouter(prefix="/usuarios", tags=["Usuários"])

@usuarios.get("/me", response_model=schemas.UsuarioOut, summary="Dados do usuário logado")
def meus_dados(usuario=Depends(usuario_logado)):
    return usuario

TODAS = [auth, usuarios]