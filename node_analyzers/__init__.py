from .seq_scan_analyzer import SeqScanAnalyzer
from .index_scan_analyzer import IndexScanAnalyzer
from .sort_analyzer import SortAnalyzer
from .node_analyzer import NodeAnalyzer

# Регистрируем все анализаторы
def get_all_analyzers():
    return [
        SeqScanAnalyzer(),
        IndexScanAnalyzer(),
        SortAnalyzer()
    ]