# disease_profiles.py
# Disease transformation rules for the liver twin

def apply_hepatitis(liver):
    """
    Apply hepatitis disease state to a liver twin
    """

    # Hepatocyte damage → enzyme leakage
    liver.ALT = 180
    liver.AST = 160
    liver.bilirubin = 2.5
    liver.albumin = 3.0

    # Reduced metabolic capacity
    liver.CYP3A4 = 40
    liver.CYP2D6 = 60
    liver.CYP2C9 = 55
    liver.CYP2C19 = 50

    # Functional state
    liver.inflammation = "high"
    liver.oxidative_stress = "high"

    # Overall clearance reduction
    liver.clearance_capacity = 50
