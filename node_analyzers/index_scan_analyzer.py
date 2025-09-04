from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer


class IndexScanAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return 'Index Scan'

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Index Scan IN PROCESS")
        issues = []
        index_name = node.get('Index Name')
        if index_name and 'Filter' in node:
            issues.append(AnalysisIssue(
                type='INDEX_FILTER',
                message='Используется фильтр после индекса',
                recommendation='Попробуйте включить условия фильтра в индекс'
            ))
        return issues