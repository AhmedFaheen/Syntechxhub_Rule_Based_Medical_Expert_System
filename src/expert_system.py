class ExpertSystem:
    def __init__(self, rules):
        self.rules = rules
        self.inference_log = []

    def diagnose(self, user_symptoms):
        scores = {}

        user_symptoms = set(user_symptoms)

        for rule in self.rules:
            matched = rule["if"].intersection(user_symptoms)

            if matched:
                disease = rule["then"]
                score = len(matched) / len(rule["if"])

                if disease not in scores:
                    scores[disease] = 0

                scores[disease] += score

                self.inference_log.append(
                    f"{disease}: matched {matched} "
                    f"({len(matched)}/{len(rule['if'])})"
                )

        if not scores:
            return "No matching disease found"

        return max(scores, key=scores.get)

    def explain(self):
        print("\n🧠 Reasoning Path:")
        for step in self.inference_log:
            print("-", step)
