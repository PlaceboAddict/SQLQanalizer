from typing import Dict, Any, List
from issue_types import AnalysisIssue
from .node_analyzer import NodeAnalyzer
from magic_strings import *


class IndexScanAnalyzer(NodeAnalyzer):
    @property
    def node_type(self) -> str:
        return NODE_TYPE_INDEX_SCAN

    def analyze(self, node: Dict[str, Any], level: int = 0) -> List[AnalysisIssue]:
        print("Index Scan IN PROCESS")
        issues = []
        index_name = node.get(PLAN_INDEX_NAME)
        if index_name and PLAN_FILTER in node:
            issues.append(AnalysisIssue(
                type='INDEX_FILTER',
                message='Используется фильтр после индекса',
                recommendation='Попробуйте включить условия фильтра в индекс'
            ))
        return issues