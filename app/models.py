from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    """
    The data we expect the user to send when calling /ask.
    Both fields are required.
    """
    question: str = Field(
        ...,
        min_length=5,
        max_length=500,
        description="The security question to ask. Must be between 5 and 500 characters."
    )
    api_key: str = Field(
        ...,
        description="Authentication API key."
    )


class AskResponse(BaseModel):
    """
    The standard response we send back to the user.
    """
    success: bool
    response: str
