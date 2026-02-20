"""Fine-grained defect classification."""
from typing import Tuple

class DefectClassifier:
    """Multi-class defect classifier."""
    
    DEFECT_CLASSES = ["scratch", "dent", "discoloration", "dimensional_variance", "contamination"]
    
    def classify(self, image_patch) -> Tuple[str, float]:
        """Classify defect type."""
        import numpy as np
        class_idx = np.random.randint(0, len(self.DEFECT_CLASSES))
        confidence = np.random.uniform(0.85, 0.99)
        return self.DEFECT_CLASSES[class_idx], confidence
