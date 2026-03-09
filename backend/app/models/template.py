from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
from enum import Enum
import uuid


class TemplateType(str, Enum):
    WEBSITE_VITRINE = "website_vitrine"
    PWA = "pwa"
    ECOMMERCE = "ecommerce"
    CUSTOM = "custom"


class Template(SQLModel, table=True):
    """
    Templates d'offres pour la génération IA.
    L'IA s'en sert comme point de départ et les personnalise
    selon le contexte du lead (secteur, ville, avis...).
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True
    )

    user_id: str = Field(foreign_key="user.id")

    name: str                           # Ex: "Offre site vitrine restaurant"
    template_type: TemplateType = Field(default=TemplateType.WEBSITE_VITRINE)
    language: str = Field(default="fr")

    subject_template: str               # Objet email avec variables — ex: "Boostez {name}"
    body_template: str                  # Corps avec variables — ex: "Bonjour, avec {reviews} avis..."

    # Performance — l'IA apprendra des meilleurs templates (S5)
    times_used: int = Field(default=0)
    times_replied: int = Field(default=0)

    is_active: bool = Field(default=True)

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)