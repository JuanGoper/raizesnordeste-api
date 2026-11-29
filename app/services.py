#Camada de aplicação, com as regras de cada oepração da API (dados, caminhos, comunicação com o banco, erros

from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import infra
from app.domain import LogAuditoria, Usuario, agora


def erro(status, mensagem):
    return HTTPException(status_code=status, detail=mensagem)

def registrar_log(db, usuario_id, acao, entidade, entidade_id=None, detalhes=None): #Consulta para auditoria, sem retenção de dados pessoais
    db.add(LogAuditoria(usuarioId=usuario_id, acao=acao, entidade=entidade, entidadeId=entidade_id, detalhes=detalhes))

#FUnções de usuário com atendimento a LGPD
def criar_usuario(db: Session, dados):
    if not dados.aceiteTermos:
        raise erro(422, "É necessário aceitar os termos de uso e a política de privacidade (LGPD).")
    email = dados.email.strip().lower()
    if db.query(Usuario).filter(Usuario.email == email).first():
        raise erro(409, "Já existe um usuário com este e-mail.")
    usuario = Usuario(nome=dados.nome.strip(), email=email, senhaHash=infra.gerar_hash(dados.senha),
                      perfil="CLIENTE",  # o cadastro público só cria CLIENTE; a equipe vem do seed
                      aceitouTermos=True, dataAceite=agora(),
                      consentimentoFidelidade=dados.consentimentoFidelidade, dataConsentimento=agora())
    db.add(usuario)
    db.flush()
    registrar_log(db, usuario.id, "USUARIO_CRIADO", "usuario", usuario.id)
    db.commit()
    return usuario

def fazer_login(db: Session, dados):
    usuario = db.query(Usuario).filter(Usuario.email == dados.email.strip().lower()).first()
    if usuario is None or not usuario.ativo or not infra.senha_confere(dados.senha, usuario.senhaHash):
        raise erro(401, "E-mail ou senha inválidos.")
    registrar_log(db, usuario.id, "LOGIN", "usuario", usuario.id)
    db.commit()
    return infra.criar_token(usuario.id)