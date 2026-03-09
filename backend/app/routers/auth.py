from fastapi import APIRouter
from pydantic import BaseModel, EmailStr
from app.services.auth_service import send_otp, verify_otp

router = APIRouter(prefix="/auth", tags=["Authentication"])


class EmailRequest(BaseModel):
    """Corps de la requête pour demander un OTP."""
    email: EmailStr  # EmailStr valide le format automatiquement


class OTPVerifyRequest(BaseModel):
    """Corps de la requête pour vérifier le code OTP."""
    email: EmailStr
    token: str


@router.post("/send-otp")
def request_otp(body: EmailRequest):
    """
    Étape 1 du login — l'utilisateur saisit son email.
    Supabase envoie un code à 6 chiffres valable 10 minutes.
    """
    return send_otp(body.email)


@router.post("/verify-otp")
def verify_otp_code(body: OTPVerifyRequest):
    """
    Étape 2 du login — l'utilisateur saisit le code reçu.
    Retourne un access_token si le code est valide.
    Ce token sera stocké côté frontend pour les requêtes suivantes.
    """
    return verify_otp(body.email, body.token)