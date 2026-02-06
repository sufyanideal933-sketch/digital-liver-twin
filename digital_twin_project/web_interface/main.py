from liver_core.liver_state import LiverTwin
from liver_core.drug import Drug
from ai_engine.liver_ai import LiverAI

# Create liver twin
liver = LiverTwin()

# Create AI brain
ai = LiverAI(liver)

# AI command
ai.apply_condition("hepatitis")

print("AI-modified liver state:")
print(ai.explain_state())

# Inject experimental drug
drug = Drug(
    name="Hypothetical_Liver_Drug",
    dose_mg=120,
    intrinsic_clearance=65,
    hepatotoxicity_score=75
)

result = liver.metabolize_drug(drug)
print("\nDrug simulation result:")
print(result)
