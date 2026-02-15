from rule_generator import generate_rules
from expert_system import ExpertSystem
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "..", "data", "disease_training.csv")

rules = generate_rules(csv_path)
system = ExpertSystem(rules)

# Simulated patient symptoms
user_symptoms = [
    "itching",
    "skin_rash",
    "nodal_skin_eruptions"
]

prediction = system.diagnose(user_symptoms)

print("🩺 Predicted Disease:", prediction)
system.explain()
