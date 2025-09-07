from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer
from magic_strings import *


class SeqScanAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return NODE_TYPE_SEQ_SCAN

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Seq Scan IN PROCESS")
        issues = []
        if node.get(PLAN_RELATION_NAME):
            cost = node.get(PLAN_TOTAL_COST, 0)
            rows = node.get(PLAN_PLAN_ROWS, 0)

            if cost > 1000 and rows > 10000:
                issues.append(AnalysisIssue(
                    type='SEQ_SCAN',
                    message=f'Высокая стоимость последовательного сканирования таблицы {node.get(PLAN_RELATION_NAME)}',
                    recommendation='Рассмотрите добавление индексов или оптимизацию условий WHERE'
                ))
        return issues