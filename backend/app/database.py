from sqlmodel import create_engine, Session, SQLModel
from app.config import settings

# Le moteur de connexion — c'est lui qui parle à PostgreSQL
# echo=True affiche les requêtes SQL dans le terminal (utile en dev pour voir ce qui se passe)
engine = create_engine(
    settings.database_url,
    echo=True if settings.app_env == "development" else False
)

def create_db_and_tables():
    """Crée toutes les tables en base si elles n'existent pas encore."""
    SQLModel.metadata.create_all(engine)

def get_session():
    """
    Générateur de session — utilisé par FastAPI pour injecter
    une session DB dans chaque endpoint (pattern Dependency Injection).
    La session se ferme automatiquement après chaque requête.
    """
    with Session(engine) as session:
        yield session