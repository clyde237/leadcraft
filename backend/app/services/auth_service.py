from supabase import create_client, Client
from app.config import settings

# Client Supabase — instance unique réutilisable
# On utilise la service_key ici (côté backend/serveur)
# La anon_key sera utilisée côté frontend (SvelteKit)
supabase: Client = create_client(
    settings.supabase_url,
    settings.supabase_service_key
)


def send_otp(email: str) -> dict:
    """
    Envoie un code OTP 6 chiffres à l'email donné.
    Supabase gère l'envoi du mail automatiquement.
    """
    response = supabase.auth.sign_in_with_otp({"email": email})
    return {"message": f"Code OTP envoyé à {email}"}


def verify_otp(email: str, token: str) -> dict:
    """
    Vérifie le code OTP saisi par l'utilisateur.
    Si correct → Supabase retourne une session avec access_token.
    C'est ce token qu'on enverra dans chaque requête protégée.
    """
    response = supabase.auth.verify_otp({
        "email": email,
        "token": token,
        "type": "email"
    })
    return response