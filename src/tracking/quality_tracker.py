"""Quality metrics tracking."""
from typing import List, Dict
from dataclasses import dataclass
from datetime import datetime

@dataclass
class InspectionResult:
    """Single inspection result."""
    timestamp: datetime
    product_id: str
    defects_found: int
    passed: bool

class QualityTracker:
    """Track quality metrics across production."""
    
    def __init__(self):
        self.results: List[InspectionResult] = []
    
    def log_inspection(self, product_id: str, defect_count: int):
        """Log inspection result."""
        result = InspectionResult(
            timestamp=datetime.now(),
            product_id=product_id,
            defects_found=defect_count,
            passed=defect_count == 0
        )
        self.results.append(result)
    
    def get_defect_rate(self) -> float:
        """Get overall defect rate."""
        if not self.results:
            return 0.0
        defective = sum(1 for r in self.results if not r.passed)
        return defective / len(self.results)
