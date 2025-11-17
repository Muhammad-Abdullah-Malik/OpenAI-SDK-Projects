"""
Tools infrastructure for OpenAI Agent SDK.
"""
from typing import Dict, List, Optional, Any, Callable
import structlog
from pydantic import BaseModel

logger = structlog.get_logger(__name__)

class Tool(BaseModel):
    """Base model for SDK tools."""
    name: str
    description: str
    parameters: Dict[str, Any]
    handler: Optional[Callable] = None
    
    def get_spec(self) -> Dict[str, Any]:
        """Get the OpenAI tool specification."""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters
            }
        }

class ToolRegistry:
    """Registry for managing available tools."""
    
    def __init__(self):
        """Initialize the tool registry."""
        self._tools: Dict[str, Tool] = {}
        
    def register(self, tool: Tool) -> None:
        """Register a new tool."""
        self._tools[tool.name] = tool
        logger.info("tool_registered", tool_name=tool.name)
        
    def get_tool(self, name: str) -> Optional[Tool]:
        """Get a tool by name."""
        return self._tools.get(name)
        
    def list_tools(self) -> List[Tool]:
        """List all registered tools."""
        return list(self._tools.values())
        
    def get_tool_specs(self) -> List[Dict[str, Any]]:
        """Get OpenAI tool specifications for all registered tools."""
        return [tool.get_spec() for tool in self._tools.values()]

# Global tool registry instance
registry = ToolRegistry()

def register_tool(
    name: str,
    description: str,
    parameters: Dict[str, Any],
    handler: Optional[Callable] = None
) -> Tool:
    """Register a new tool with the global registry."""
    tool = Tool(
        name=name,
        description=description,
        parameters=parameters,
        handler=handler
    )
    registry.register(tool)
    return tool