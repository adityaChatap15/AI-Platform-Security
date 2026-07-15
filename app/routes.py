from fastapi import APIRouter, Request, HTTPException
from app.models import AskRequest, AskResponse
from app.auth import verify_api_key
from app.security import is_prompt_injection
from app.services import parse_question_and_execute
from app.ai_service import generate_report
from app.logger import log_audit_event, app_logger

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask_question(request_data: AskRequest, request: Request):
    """
    Main endpoint for the Secure AI Assistant.
    Step 1: Check authentication.
    Step 2: Check for prompt injection.
    Step 3: Run the business logic.
    Step 4: Return the response.
    """
    # Get the IP address of the person making the request
    if request.client:
        client_ip = request.client.host
    else:
        client_ip = "Unknown"

    # Step 1: Check if the API key is correct
    verify_api_key(request_data.api_key, client_ip, request_data.question)

    # Step 2: Check if the question looks like a prompt injection attack
    if is_prompt_injection(request_data.question):
        app_logger.warning("Prompt injection detected from IP: " + client_ip)

        log_audit_event(
            client_ip=client_ip,
            question=request_data.question,
            auth_status="Success",
            action="Blocked - Prompt Injection",
            http_status=400,
            prompt_injection=True
        )

        return AskResponse(success=False, response="Potential prompt injection detected.")

    # Step 3: Run the business logic to answer the question
    try:
        is_report, action_name, result_data = parse_question_and_execute(request_data.question)

        # Step 4: If it is a report request, send data to AI for summarising
        if is_report:
            final_response = generate_report(result_data)
        else:
            final_response = result_data

        # Log that everything worked fine
        log_audit_event(
            client_ip=client_ip,
            question=request_data.question,
            auth_status="Success",
            action=action_name,
            http_status=200
        )

        return AskResponse(success=True, response=final_response)

    except Exception as e:
        app_logger.error("Error processing request: " + str(e), exc_info=True)

        log_audit_event(
            client_ip=client_ip,
            question=request_data.question,
            auth_status="Success",
            action="Error",
            http_status=500,
            errors=str(e)
        )

        raise HTTPException(status_code=500, detail="Internal Server Error")
