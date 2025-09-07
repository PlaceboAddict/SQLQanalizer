from abc import ABC, abstractmethod
from typing import Dict, Any, List
from issue_types import AnalysisIssue
from magic_strings import *


class NodeAnalyzer(ABC):
    @abstractmethod
    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        """Анализирует узел и возвращает список проблем"""
        pass

    def should_analyze(self, node: Dict[str, Any]) -> bool:
        """Проверяет, должен ли этот анализатор обрабатывать данный узел"""
        return node.get(PLAN_NODE_TYPE) == self.node_type

    @property
    @abstractmethod
    def node_type(self) -> str:
        """Тип узла, который анализирует этот класс"""
        pass