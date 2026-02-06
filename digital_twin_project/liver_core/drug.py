class Drug:
    def __init__(
        self,
        name,
        dose_mg,
        intrinsic_clearance,
        hepatotoxicity_score
    ):
        """
        intrinsic_clearance: baseline liver clearance (0–100)
        hepatotoxicity_score: inherent liver toxicity (0–100)
        """
        self.name = name
        self.dose_mg = dose_mg
        self.intrinsic_clearance = intrinsic_clearance
        self.hepatotoxicity_score = hepatotoxicity_score

    def summary(self):
        print(f"\nDrug: {self.name}")
        print(f"Dose: {self.dose_mg} mg")
        print(f"Intrinsic Clearance: {self.intrinsic_clearance}")
        print(f"Hepatotoxicity Score: {self.hepatotoxicity_score}")
