from fastapi import HTTPException
from app.config import settings
from app.logger import log_audit_event, app_logger


def verify_api_key(api_key, client_ip, question=""):
    """
    Checks if the provided API key is correct.
    Logs the failure and raises a 401 error if the key is wrong.
    """
    if api_key != settings.api_key:
        app_logger.warning("Failed authentication attempt from IP: " + client_ip)

        log_audit_event(
            client_ip=client_ip,
            question=question,
            auth_status="Failed",
            action="Authentication",
            http_status=401,
            errors="Invalid API Key"
        )

        raise HTTPException(status_code=401, detail="Unauthorized")

    return True
