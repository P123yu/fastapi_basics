from pydantic import BaseModel

class QueryParams(BaseModel):
    page: int = 1
    limit: int = 10
    search: str | None = None
    filter: str | None = None
