"""Test defect detection."""
import pytest
from src.detection.defect_detector import DefectDetector

def test_detector():
    detector = DefectDetector()
    assert detector.confidence_threshold == 0.5

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
