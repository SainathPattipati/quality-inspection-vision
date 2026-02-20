"""Example: Batch inspection of products."""
from src.detection.defect_detector import DefectDetector
from src.classification.defect_classifier import DefectClassifier

def main():
    """Demonstrate batch inspection pipeline."""
    print("QUALITY INSPECTION VISION - BATCH PROCESSING")
    
    detector = DefectDetector()
    classifier = DefectClassifier()
    
    for product_id in ["PROD-001", "PROD-002", "PROD-003"]:
        print(f"Inspecting {product_id}...")
        import numpy as np
        mock_image = np.random.randint(0, 256, (480, 640, 3), dtype=np.uint8)
        
        detections = detector.detect(mock_image)
        for detection in detections:
            defect_type, confidence = classifier.classify(mock_image)
            print(f"  - {defect_type.title()}: {confidence:.1%}")

if __name__ == "__main__":
    main()
