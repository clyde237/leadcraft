from fastapi import FastAPI
from app.config import settings
from app.database import create_db_and_tables

# Import explicite de tous les modèles — indispensable pour que
# SQLModel les enregistre dans ses métadonnées avant de créer les tables
from app.models.lead import Lead  # noqa: F401
from app.models.user import User          # noqa: F401
from app.models.lead_action import LeadAction   # noqa: F401
from app.models.email_thread import EmailThread  # noqa: F401
from app.models.template import Template  # noqa: F401

# Routeurs
from app.routers import auth
app = FastAPI(
    title=settings.app_name,
    description="API de prospection B2B pour le marché camerounais",
    version="0.1.0"
)

app.include_router(auth.router)

@app.on_event("startup")
def on_startup():
    """
    Exécuté automatiquement au démarrage du serveur.
    Crée les tables en base si elles n'existent pas.
    """
    create_db_and_tables()

@app.get("/")
def root():
    return {"message": f"{settings.app_name} API is running 🚀"}

@app.get("/health")
def health_check():
    return {"status": "ok", "env": settings.app_env}