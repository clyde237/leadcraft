from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
import uuid


class User(SQLModel, table=True):
    """
    Table utilisateur — un seul utilisateur pour le MVP.
    On la crée quand même proprement pour préparer l'évolution SaaS.
    L'authentification réelle sera gérée par Supabase Auth,
    mais on garde une table locale pour stocker les préférences
    et faire le lien avec les leads.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True
    )

    email: str = Field(unique=True, index=True)
    # unique=True → PostgreSQL refusera deux users avec le même email

    full_name: Optional[str] = None

    # Préférences
    preferred_language: str = Field(default="fr")  # fr | en
    timezone: str = Field(default="Africa/Douala")

    # Supabase nous donne un ID unique pour chaque user authentifié
    # On le stocke pour faire le lien entre notre table et Supabase Auth
    supabase_uid: Optional[str] = Field(default=None, unique=True)

    is_active: bool = Field(default=True)

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)