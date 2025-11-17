"""Agent API routes: sessions, runs, tools."""
from typing import Any
from uuid import uuid4
from types import SimpleNamespace

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from h_fastapi.api.schemas import (
    CreateSessionIn,
    SessionOut,
    CreateRunIn,
    RunOut,
)
from h_fastapi.core.database import get_db
from h_fastapi.models.sdk_models import AgentSession, AgentRun, ToolRecord
from h_fastapi.core.tools import registry
from h_fastapi.services.sdk_service import SDKService
from h_fastapi.core.logging import logger

router = APIRouter(prefix="/agent", tags=["agent"])


def _maybe_start_processing(run_id: str, assistant_id: str, input_content: str):
    """Attempt to run the SDKService process in the background if available.

    This is best-effort: if the OpenAI Agent SDK isn't configured, we log and
    leave the run record for manual processing.
    """
    try:
        assistant = SimpleNamespace(id=assistant_id)
        svc = SDKService(assistant)
        # NOTE: SDKService.process_message is async; here, to keep the
        # background invocation simple we schedule it via the event loop using
        # create_task in a running app context. In this file we only call it
        # from a background thread via uv run which should have an event loop.
        import asyncio

        async def _call():
            try:
                await svc.process_message(input_content, trace_id=run_id)
            except Exception:
                logger.exception("sdk_processing_failed", run_id=run_id)

        asyncio.create_task(_call())
    except Exception:
        logger.exception("sdk_background_start_failed", run_id=run_id)


@router.post("/sessions", response_model=SessionOut)
def create_session(payload: CreateSessionIn, db: Session = Depends(get_db)) -> Any:
    """Create a new agent session (DB record)."""
    thread_id = str(uuid4())
    session = AgentSession(
        assistant_id=payload.assistant_id,
        thread_id=thread_id,
        status="active",
    )
    db.add(session)
    db.commit()
    db.refresh(session)
    return SessionOut(
        id=session.id,
        assistant_id=session.assistant_id,
        thread_id=session.thread_id,
        status=session.status,
    )


@router.post("/sessions/{session_id}/runs", response_model=RunOut)
def start_run(
    session_id: int,
    payload: CreateRunIn,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
) -> Any:
    """Create a run for a session and trigger SDK processing in background."""
    session = db.get(AgentSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    run_id = str(uuid4())
    run = AgentRun(
        session_id=session.id,
        run_id=run_id,
        status="pending",
        input_content=payload.input_content,
    )
    db.add(run)
    db.commit()
    db.refresh(run)

    # Start background processing (best-effort)
    background_tasks.add_task(_maybe_start_processing, run_id, session.assistant_id, payload.input_content)

    return RunOut(
        id=run.id,
        run_id=run.run_id,
        status=run.status,
        input_content=run.input_content,
        output_content=run.output_content,
        started_at=run.started_at.isoformat() if run.started_at else None,
        completed_at=run.completed_at.isoformat() if run.completed_at else None,
    )


@router.get("/runs/{run_id}", response_model=RunOut)
def get_run(run_id: str, db: Session = Depends(get_db)) -> Any:
    """Get a run's status and contents by run_id."""
    run = db.query(AgentRun).filter(AgentRun.run_id == run_id).one_or_none()
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")

    return RunOut(
        id=run.id,
        run_id=run.run_id,
        status=run.status,
        input_content=run.input_content,
        output_content=run.output_content,
        started_at=run.started_at.isoformat() if run.started_at else None,
        completed_at=run.completed_at.isoformat() if run.completed_at else None,
    )


@router.get("/tools")
def list_tools():
    """List registered tool specifications."""
    return registry.get_tool_specs()
