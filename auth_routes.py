from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "You have accessed the auth routes" }, 200

@auth_router.post("/register")
async def register(name: str, email: str, password: str):
    # Abrir nova sessão de banco de dados
    Session = sessionmaker()
    session = Session()

    # Saber se o utilizador já existe registado
    user = session.query(User).filter_by(email=email).first()
    if user:
        return { "message": "An user with this email already exists" }, 400
    else:
        # Criar novo utilizador
        new_user = User(name=name, email=email, password=password)
        session.add(new_user)
        session.commit()
        return { "message": "User registered successfully" }, 201

# Erros de segurança no codigo
# - Parâmetro da função um User e não " dados do utilizador"
# - Falta o HTTP Code Status
# - Password não está criptografada
# - Não há fecho da sessão
# - Não há garantia que o commit seja completado executado