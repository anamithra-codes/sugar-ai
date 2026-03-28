from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class BaseLLMProvider(ABC):
    #Abstract base class defining the standard interface for all BYOM (Bring Your Own Model) adapters in Sugar-AI.    
    @abstractmethod
    async def generate_response(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> str:
        # sends a prompt to the configured model.
        pass