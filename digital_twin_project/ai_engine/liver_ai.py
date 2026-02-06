class LiverAI:
    """
    AI controller that modifies LiverTwin state
    based on disease or user command
    """

    def __init__(self, liver_twin):
        self.liver = liver_twin

    def apply_condition(self, condition_name):
        condition = condition_name.lower()

        if condition == "hepatitis":
            self.liver.ALT = 450
            self.liver.AST = 380
            self.liver.albumin = 2.8
            self.liver.clearance_capacity = 55

            self.liver.CYP3A4 *= 0.6
            self.liver.CYP2D6 *= 0.7
            self.liver.CYP2C9 *= 0.65
            self.liver.CYP2C19 *= 0.7

        elif condition == "cirrhosis":
            self.liver.ALT = 180
            self.liver.AST = 210
            self.liver.albumin = 2.1
            self.liver.clearance_capacity = 35

            self.liver.CYP3A4 *= 0.4
            self.liver.CYP2D6 *= 0.5
            self.liver.CYP2C9 *= 0.45
            self.liver.CYP2C19 *= 0.5

        else:
            raise ValueError("Condition not recognized by AI")

    def explain_state(self):
        return {
            "ALT": self.liver.ALT,
            "AST": self.liver.AST,
            "Albumin": self.liver.albumin,
            "Clearance Capacity": self.liver.clearance_capacity
        }
