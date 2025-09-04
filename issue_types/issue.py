from dataclasses import dataclass
from typing import Any, List, Optional

@dataclass
class AnalysisIssue:
    type: str
    message: str
    recommendation: str
    # другие поля по необходимости