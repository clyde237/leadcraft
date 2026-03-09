from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Base de données
    database_url: str

    # Application
    app_name: str = "LeadCraft"
    app_env: str = "development"
    secret_key: str = "changeme"

    # Supabase
    supabase_url: str
    supabase_anon_key: str
    supabase_service_key: str

    class Config:
        env_file = ".env"

# Instance unique réutilisable dans tout le projet
settings = Settings()