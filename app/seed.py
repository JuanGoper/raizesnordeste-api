#Arquivo de fonte de dados de demonstração para a API

from app import infra
from app.domain import Usuario, agora

def criar_dados_iniciais(db):
    if db.query(Usuario).first():
        return  #Se já houverem dados no banco de dados

    equipe = [("Administrador Matriz", "admin@raizes.com", "Admin@123", "ADMIN"),
              ("Gerente Fortaleza", "gerente@raizes.com", "Gerente@123", "GERENTE"),
              ("Atendente Balcão", "atendente@raizes.com", "Atend@123", "ATENDENTE"),
              ("Cozinha Fortaleza", "cozinha@raizes.com", "Cozinha@123", "COZINHA"),
              ("Cliente Demo", "cliente@raizes.com", "Cliente@123", "CLIENTE")]
    for nome, email, senha, perfil in equipe:
        db.add(Usuario(nome=nome, email=email, senhaHash=infra.gerar_hash(senha), perfil=perfil,
                       aceitouTermos=True, dataAceite=agora(),
                       consentimentoFidelidade=(perfil == "CLIENTE"), dataConsentimento=agora()))