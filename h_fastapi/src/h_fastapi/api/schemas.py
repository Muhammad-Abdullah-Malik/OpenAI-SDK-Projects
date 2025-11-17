from typing import Optional
from pydantic import BaseModel


class CreateSessionIn(BaseModel):
    assistant_id: str


class SessionOut(BaseModel):
    id: int
    assistant_id: str
    thread_id: str
    status: str


class CreateRunIn(BaseModel):
    input_content: str
    trace_id: Optional[str] = None


class RunOut(BaseModel):
    id: int
    run_id: str
    status: str
    input_content: Optional[str]
    output_content: Optional[str]
    started_at: Optional[str]
    completed_at: Optional[str]
