import json
from typing import Dict, Any, List
from issue_types import AnalysisIssue
from node_analyzers import get_all_analyzers
from magic_strings import *


class ExplainAnalyzer:
    def __init__(self, json_file_path: str):
        self.json_file_path = json_file_path
        self.plan_data = None
        self.issues: List[AnalysisIssue] = []
        self.analyzers = get_all_analyzers()

    def load_and_parse(self) -> bool:
        """Загрузка и парсинг JSON файла"""
        try:
            with open(self.json_file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                self.plan_data = data.get(JSON_PLAN, data)
                return True
        except Exception as e:
            print(f"Ошибка при чтении файла: {e}")
            return False

    def analyze_plan(self, node: Dict[str, Any], level: int = 0):
        """Рекурсивный анализ плана выполнения"""
        if not node:
            return

        # Проходим по всем анализаторам
        for analyzer in self.analyzers:
            if analyzer.should_analyze(node):
                issues = analyzer.analyze(node, level)
                self.issues.extend(issues)

        # Рекурсивный анализ дочерних узлов
        if PLAN_PLANS in node:
            for child in node[PLAN_PLANS]:
                self.analyze_plan(child, level + 1)

    def generate_recommendations(self) -> List[str]:
        """Генерация итоговых рекомендаций"""
        if not self.issues:
            return ["План выполнения выглядит оптимальным. Серьезных проблем не обнаружено."]

        recommendations = []
        for issue in self.issues:
            recommendations.append(f"Проблема: {issue.message}")
            recommendations.append(f"Рекомендация: {issue.recommendation}")
            recommendations.append("---")

        return recommendations