from pydantic import BaseModel

class FieldError(BaseModel):
    field: str
    message: str


class ProblemDetail(BaseModel):
    type: str = "about:blank"
    title: str
    status: str
    detail: str | None=None
    instance: str | None=None
    request_id: str | None=None
    errors: list[FieldError] | None=None
