from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
from enum import Enum
import uuid


class EmailStatus(str, Enum):
    """Cycle de vie d'un email envoyé."""
    DRAFT = "draft"
    SENT = "sent"
    DELIVERED = "delivered"
    OPENED = "opened"
    REPLIED = "replied"
    BOUNCED = "bounced"      # Email invalide — adresse inexistante
    UNSUBSCRIBED = "unsubscribed"


class EmailThread(SQLModel, table=True):
    """
    Représente un email envoyé à un lead.
    'Thread' parce qu'on stockera aussi les réponses liées.
    Le pixel de tracking (S6) mettra à jour 'opened_at' automatiquement.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True
    )

    lead_id: str = Field(foreign_key="lead.id", index=True)
    user_id: str = Field(foreign_key="user.id")

    subject: str
    body: str                           # Corps de l'email en HTML
    status: EmailStatus = Field(default=EmailStatus.DRAFT)

    # Tracking
    tracking_pixel_id: Optional[str] = None  # ID unique du pixel d'ouverture
    opened_at: Optional[datetime] = None
    replied_at: Optional[datetime] = None

    # Relances automatiques (S6 — APScheduler)
    follow_up_1_sent_at: Optional[datetime] = None   # J+3
    follow_up_2_sent_at: Optional[datetime] = None   # J+7

    sent_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)