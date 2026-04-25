def detect_ood(normalized_reads, threshold=3.0):
    """
    Dummy Mahalanobis Out-Of-Distribution detection.
    If the spectral reading deviates too much from expected clusters,
    return True to flag it as inconclusive.
    """
    # Simulate a check where reading is too far from mean
    # Real implementation would compute Mahalanobis distance against training set mean/covariance
    if sum(normalized_reads) > 7.5 or sum(normalized_reads) < 0.5:
        return True
    return False
