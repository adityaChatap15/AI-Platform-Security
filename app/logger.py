import logging
import json
import os
from datetime import datetime

# Make sure the logs folder exists
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

AUDIT_LOG_FILE = os.path.join(LOG_DIR, "audit.log")

# Set up the main application logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
app_logger = logging.getLogger("secure_ai_assistant")

# Set up a separate logger just for audit events
audit_logger = logging.getLogger("audit")
audit_logger.setLevel(logging.INFO)

audit_handler = logging.FileHandler(AUDIT_LOG_FILE)
audit_formatter = logging.Formatter("%(message)s")
audit_handler.setFormatter(audit_formatter)

if not audit_logger.handlers:
    audit_logger.addHandler(audit_handler)


def log_audit_event(client_ip, question, auth_status, action, http_status, errors="None", prompt_injection=False):
    """
    Saves an audit log entry whenever something important happens.
    Never logs sensitive secrets.
    """
    timestamp = datetime.utcnow().isoformat() + "Z"

    audit_entry = {
        "timestamp": timestamp,
        "client_ip": client_ip,
        "question": question,
        "auth_status": auth_status,
        "action": action,
        "http_status": http_status,
        "errors": errors,
        "prompt_injection_attempt": prompt_injection
    }

    audit_logger.info(json.dumps(audit_entry))
