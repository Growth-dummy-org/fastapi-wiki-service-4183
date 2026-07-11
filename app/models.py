from pydantic import BaseModel


class Wiki(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
