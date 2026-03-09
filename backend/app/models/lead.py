from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
from enum import Enum
import uuid


class LeadStatus(str, Enum):
    """
    États du pipeline de prospection.
    Hérite de 'str' ET 'Enum' — c'est important.
    Pourquoi 'str' ? Pour que PostgreSQL stocke "new" et non "LeadStatus.new".
    Sans 'str', SQLModel ne sait pas comment sérialiser l'Enum en base.
    """
    NEW = "new"
    CONTACTED = "contacted"
    DISCUSSING = "discussing"
    CONVERTED = "converted"
    ARCHIVED = "archived"
    BLACKLISTED = "blacklisted"


class PreferredChannel(str, Enum):
    """Canal de contact privilégié pour ce lead."""
    EMAIL = "email"
    WHATSAPP = "whatsapp"
    PHONE = "phone"


class Lead(SQLModel, table=True):
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True
    )

    name: str = Field(index=True)
    city: str = Field(index=True)
    sector: str = Field(index=True)
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    website: Optional[str] = None

    google_rating: Optional[float] = None
    google_reviews_count: Optional[int] = None
    google_place_id: Optional[str] = None

    has_website: bool = Field(default=False)
    score: Optional[int] = Field(default=None)

    # Les deux champs avec Enum
    status: LeadStatus = Field(default=LeadStatus.NEW, index=True)
    preferred_channel: PreferredChannel = Field(default=PreferredChannel.EMAIL)

    tags: Optional[str] = None
    notes: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_contacted_at: Optional[datetime] = None