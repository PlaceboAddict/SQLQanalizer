from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer
from magic_strings import *

class SortAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return NODE_TYPE_SORT

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Sort Analyzer IN PROCESS")
        issues = []
        sort_key = node.get(PLAN_SORT_KEY)
        if sort_key and node.get(PLAN_PLAN_ROWS, 0) > 1000:
            issues.append(AnalysisIssue(
                type='SORT',
                message=f'Сортировка большого количества строк ({node.get("Plan Rows", 0)})',
                recommendation='Рассмотрите использование индекса для избежания сортировки'
            ))
        return issues