from typing import Optional
from pydantic import BaseModel, ConfigDict
from sqlalchemy import true

class STaskAdd(BaseModel):
    name: str
    description: str | None

class STask(STaskAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)

class STasskId(BaseModel):
    ok: bool = True
    task_id: int 