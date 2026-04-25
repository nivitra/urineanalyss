import json
from ..ml.ood import detect_ood
from ..ml.classifier import classify

def process_reading(reading_payload):
    normalized = reading_payload.get("normalized_reads")

    # Run Mahalanobis OOD detection
    if detect_ood(normalized):
        return {"status": "inconclusive", "reason": "out_of_distribution"}

    # Run Random Forest classification
    result = classify(normalized)
    return {"status": "success", "results": result}
