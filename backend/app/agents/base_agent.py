
from abc import ABC, abstractmethod

from app.agents.contracts import AgentResult, ResearchInput


class BaseAgent(ABC):

    @abstractmethod
    def analyze(self, data: ResearchInput) -> AgentResult:
        """
        Every agent receives validated research input
        and returns a standardized result.
        """
        raise NotImplementedError
