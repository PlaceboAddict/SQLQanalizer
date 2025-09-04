from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer


class SeqScanAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return 'Seq Scan'

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Seq Scan IN PROCESS")
        issues = []
        if node.get('Relation Name'):
            cost = node.get('Total Cost', 0)
            rows = node.get('Plan Rows', 0)

            if cost > 1000 and rows > 10000:
                issues.append(AnalysisIssue(
                    type='SEQ_SCAN',
                    message=f'Высокая стоимость последовательного сканирования таблицы {node.get("Relation Name")}',
                    recommendation='Рассмотрите добавление индексов или оптимизацию условий WHERE'
                ))
        return issues