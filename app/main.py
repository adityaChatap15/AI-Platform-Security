from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.routes import router
from app.logger import app_logger

# Create the FastAPI application
app = FastAPI(
    title="Secure AI Security Assistant API",
    description="A secure API for managing vulnerability queries and generating AI reports.",
    version="1.0.0"
)


# Handle any unexpected errors that are not caught elsewhere
@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    """
    Catches all unhandled errors and returns a safe 500 response.
    This prevents internal error details from leaking to the user.
    """
    app_logger.error("Unhandled exception: " + str(exc), exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"success": False, "response": "Internal Server Error"}
    )


# Handle request validation errors (e.g. missing or invalid fields)
@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Returns a clean 422 response when the request data is invalid.
    """
    app_logger.warning("Validation error: " + str(exc.errors()))
    return JSONResponse(
        status_code=422,
        content={"success": False, "response": "Validation Error", "details": exc.errors()}
    )


# Register all the routes defined in routes.py
app.include_router(router)


# Run the server when this file is executed directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
