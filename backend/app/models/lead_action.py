from datetime import datetime
from typing import Optional
from sqlmodel import Field, SQLModel
from enum import Enum
import uuid


class ActionType(str, Enum):
    """
    Chaque type d'action possible sur un lead.
    Cet historique permet de voir d'un coup d'oeil
    tout ce qui s'est passé avec une entreprise.
    """
    EMAIL_SENT = "email_sent"
    EMAIL_OPENED = "email_opened"
    EMAIL_REPLIED = "email_replied"
    WHATSAPP_SENT = "whatsapp_sent"
    WHATSAPP_REPLIED = "whatsapp_replied"
    STATUS_CHANGED = "status_changed"
    NOTE_ADDED = "note_added"
    CALL_MADE = "call_made"
    OFFER_GENERATED = "offer_generated"


class LeadAction(SQLModel, table=True):
    """
    Historique immuable — on n'efface jamais une action, on en ajoute.
    Chaque ligne représente un événement qui s'est produit sur un lead.
    """
    id: Optional[str] = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True
    )

    # Clé étrangère vers Lead
    # C'est le lien concret entre une action et son lead parent
    lead_id: str = Field(foreign_key="lead.id", index=True)

    # Clé étrangère vers User (qui a fait cette action ?)
    user_id: str = Field(foreign_key="user.id")

    action_type: ActionType

    # Données contextuelles de l'action — flexible selon le type
    # Ex: pour STATUS_CHANGED → "new → contacted"
    # Ex: pour NOTE_ADDED → le texte de la note
    description: Optional[str] = None

    # Métadonnées supplémentaires en JSON libre
    # Ex: {"subject": "Objet email", "opened_at": "2026-03-09"}
    extra_data: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)