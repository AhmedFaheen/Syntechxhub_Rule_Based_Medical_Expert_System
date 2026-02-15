import pandas as pd
import os

def generate_rules(csv_path, top_n_symptoms=5):
    df = pd.read_csv(csv_path)

    # Drop unnamed index columns
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    # Find actual disease column (non-numeric, many unique values)
    disease_col = None
    for col in df.columns[::-1]:
        if df[col].dtype == "object" and df[col].nunique() > 1:
            disease_col = col
            break

    if disease_col is None:
        raise ValueError("❌ Could not detect disease column")

    symptom_cols = [c for c in df.columns if c != disease_col]

    # Ensure symptom columns are numeric
    df[symptom_cols] = df[symptom_cols].apply(
        pd.to_numeric, errors="coerce"
    ).fillna(0)

    rules = []

    for disease in df[disease_col].unique():
        group = df[df[disease_col] == disease]

        symptom_freq = group[symptom_cols].mean()

        top_symptoms = (
            symptom_freq
            .sort_values(ascending=False)
            .head(top_n_symptoms)
        )

        selected = top_symptoms[top_symptoms > 0].index.tolist()

        if selected:
            rules.append({
                "if": set(selected),
                "then": disease
            })

    print(f"✔ Disease column detected as: {disease_col}")
    return rules


if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(BASE_DIR, "..", "data", "disease_training.csv")

    print("Loading data from:", csv_path)

    rules = generate_rules(csv_path)

    print(f"\nGenerated {len(rules)} rules\n")
    for r in rules[:5]:
        print(f"IF {r['if']} THEN {r['then']}")
