def classify(normalized_reads):
    """
    Dummy Random Forest classifier.
    Takes normalized spectral readings and returns class labels and confidence scores for each pad.
    """
    # Real implementation would load 8x joblib RF models from memory
    return {
        "GLU": {"class": "Negative", "confidence": 0.98},
        "PRO": {"class": "Trace", "confidence": 0.95},
        "KET": {"class": "Negative", "confidence": 0.99},
        "URO": {"class": "Normal", "confidence": 0.97},
        "BIL": {"class": "Negative", "confidence": 0.98},
        "NIT": {"class": "Negative", "confidence": 0.96},
        "LEU": {"class": "Negative", "confidence": 0.94},
        "SG": {"class": "1.015", "confidence": 0.90}
    }
