"""
OpenAI Agent SDK service integration.
"""
from typing import Optional, List, Dict, Any
import structlog
from openai.types.beta import Assistant
from openai.types.beta.threads import Run
import agents.tracing as agent_tracing

from h_fastapi.core.sdk_session import SDKSession
from h_fastapi.core.tools import registry as tool_registry

logger = structlog.get_logger(__name__)

class SDKService:
    """Service for managing OpenAI Agent SDK operations."""
    
    def __init__(self, assistant: Assistant):
        """Initialize the SDK service."""
        self.assistant = assistant
        self.session: Optional[SDKSession] = None
        
    async def initialize_session(self) -> SDKSession:
        """Initialize a new SDK session."""
        self.session = await SDKSession.create(self.assistant)
        return self.session
        
    async def process_message(
        self,
        content: str,
        trace_id: Optional[str] = None,
        **run_params
    ) -> Run:
        """Process a message using the SDK."""
        if not self.session:
            await self.initialize_session()
            
        # Start tracing if trace_id provided
        trace = None
        if trace_id:
            trace = agent_tracing.trace(
                f"process_message_{trace_id}",
                attributes={
                    "assistant_id": self.assistant.id,
                    "thread_id": self.session.thread.id
                }
            )

        try:
            # Add message to thread
            await self.session.add_message(content)

            # Start run with available tools
            run_params["tools"] = tool_registry.get_tool_specs()
            run = await self.session.start_run(**run_params)

            # Wait for completion
            final_run = await self.session.wait_for_completion()

            if trace:
                trace.set_attribute("status", final_run.status)
                trace.set_attribute("run_id", final_run.id)
                trace.end()

            return final_run

        except Exception as e:
            if trace:
                trace.set_attribute("status", "error")
                trace.set_attribute("error", str(e))
                trace.end()
            raise
            
    async def get_tool_specs(self) -> List[Dict[str, Any]]:
        """Get specifications for all registered tools."""
        return tool_registry.get_tool_specs()