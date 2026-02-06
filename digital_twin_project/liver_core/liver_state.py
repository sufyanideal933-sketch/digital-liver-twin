# liver_state.py
# Baseline healthy human liver digital twin

class LiverTwin:
    def __init__(self):
        # Core liver biomarkers (healthy adult human)
        self.ALT = 30        # U/L
        self.AST = 25        # U/L
        self.bilirubin = 0.8 # mg/dL
        self.albumin = 4.2   # g/dL

        # Cytochrome P450 enzyme activity (% of normal)
        self.CYP3A4 = 100
        self.CYP2D6 = 100
        self.CYP2C9 = 100
        self.CYP2C19 = 100

        # Liver functional parameters
        self.inflammation = "normal"
        self.oxidative_stress = "normal"

        # Overall hepatic clearance capacity (%)
        self.clearance_capacity = 100

    def summary(self):
        print("\n--- Healthy Human Liver Twin ---")
        print(f"ALT: {self.ALT} U/L")
        print(f"AST: {self.AST} U/L")
        print(f"Bilirubin: {self.bilirubin} mg/dL")
        print(f"Albumin: {self.albumin} g/dL")
        print("\nCYP Enzyme Activity:")
        print(f"  CYP3A4: {self.CYP3A4}%")
        print(f"  CYP2D6: {self.CYP2D6}%")
        print(f"  CYP2C9: {self.CYP2C9}%")
        print(f"  CYP2C19: {self.CYP2C19}%")
        print(f"\nClearance Capacity: {self.clearance_capacity}%")
        print("--------------------------------\n")
    def apply_disease(self, disease_name):
        if disease_name.lower() == "hepatitis":
            from liver_core.disease_profiles import apply_hepatitis
            apply_hepatitis(self)
        else:
            print("Disease not recognized")
    def manual_override(self, **kwargs):
        """
        Manually override liver parameters.
        Example:
        liver.manual_override(ALT=200, CYP3A4=50)
        """

        allowed_params = {
            "ALT", "AST", "bilirubin", "albumin",
            "CYP3A4", "CYP2D6", "CYP2C9", "CYP2C19",
            "clearance_capacity"
        }

        for key, value in kwargs.items():
            if key in allowed_params:
                setattr(self, key, value)
            else:
                print(f"Warning: {key} is not a valid liver parameter")
    def metabolize_drug(self, drug):
        """
        Simulate liver metabolism of a drug
        """

        enzyme_factor = (
            self.CYP3A4 +
            self.CYP2D6 +
            self.CYP2C9 +
            self.CYP2C19
        ) / 400  # normalize

        effective_clearance = (
            drug.intrinsic_clearance *
            enzyme_factor *
            (self.clearance_capacity / 100)
        )

        retained_dose = max(
            drug.dose_mg * (1 - effective_clearance / 100),
            0
        )

        toxicity_index = (
            retained_dose *
            drug.hepatotoxicity_score /
            max(self.albumin, 1)
        )

        return {
            "effective_clearance_%": round(effective_clearance, 2),
            "retained_dose_mg": round(retained_dose, 2),
            "toxicity_index": round(toxicity_index, 2)
        }
