def calculate_risk(confidence: float, is_structural: bool) -> float:
    """
    Calculates risk based on confidence and structural status.
    If it's structural, risk is the maximum (1.0).
    Otherwise, risk decreases as confidence increases.
    """
    if is_structural:
        return 1.0
    return 1.0 - confidence
