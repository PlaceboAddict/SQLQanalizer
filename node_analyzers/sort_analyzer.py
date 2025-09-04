from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer

class SortAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return 'Sort'

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Sort Analyzer IN PROCESS")
        issues = []
        sort_key = node.get('Sort Key')
        if sort_key and node.get('Plan Rows', 0) > 1000:
            issues.append(AnalysisIssue(
                type='SORT',
                message=f'Сортировка большого количества строк ({node.get("Plan Rows", 0)})',
                recommendation='Рассмотрите использование индекса для избежания сортировки'
            ))
        return issues