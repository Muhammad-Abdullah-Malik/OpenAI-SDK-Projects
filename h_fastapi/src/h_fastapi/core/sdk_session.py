"""
Session management for OpenAI Agent SDK.
"""
from typing import Dict, Optional
import structlog
from openai.types.beta import Assistant, Thread
from openai.types.beta.threads import Run

from h_fastapi.core.config import settings

logger = structlog.get_logger(__name__)

class SDKSession:
    """Manages an OpenAI Agent SDK session."""
    
    def __init__(self, assistant: Assistant):
        """Initialize a new SDK session."""
        self.assistant = assistant
        self.thread: Optional[Thread] = None
        self.current_run: Optional[Run] = None
        self.metadata: Dict = {}
        
    @classmethod
    async def create(cls, assistant: Assistant) -> "SDKSession":
        """Create a new session with a thread."""
        session = cls(assistant)
        await session.initialize()
        return session
        
    async def initialize(self):
        """Initialize the session by creating a new thread."""
        self.thread = await Thread.create()
        logger.info(
            "session_initialized",
            assistant_id=self.assistant.id,
            thread_id=self.thread.id
        )
        
    async def start_run(self, **run_params) -> Run:
        """Start a new run in the current thread."""
        if not self.thread:
            raise RuntimeError("Session not initialized. Call initialize() first.")
            
        self.current_run = await self.thread.create_run(
            assistant_id=self.assistant.id,
            **run_params
        )
        
        logger.info(
            "run_started",
            assistant_id=self.assistant.id,
            thread_id=self.thread.id,
            run_id=self.current_run.id
        )
        return self.current_run
        
    async def wait_for_completion(self) -> Run:
        """Wait for the current run to complete."""
        if not self.current_run:
            raise RuntimeError("No active run. Call start_run() first.")
            
        final_run = await self.current_run.wait()
        logger.info(
            "run_completed",
            assistant_id=self.assistant.id,
            thread_id=self.thread.id,
            run_id=final_run.id,
            status=final_run.status
        )
        return final_run
        
    async def add_message(self, content: str) -> None:
        """Add a message to the thread."""
        if not self.thread:
            raise RuntimeError("Session not initialized. Call initialize() first.")
            
        await self.thread.messages.create(content=content)
        logger.debug(
            "message_added",
            assistant_id=self.assistant.id,
            thread_id=self.thread.id,
            content=content
        )