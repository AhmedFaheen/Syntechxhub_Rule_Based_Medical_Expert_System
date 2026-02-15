# 🧠 Syntechxhub - Rule-Based Medical Expert System

## 📌 Overview
This project implements a rule-based medical expert system using real-world symptom data from Kaggle.  
The system automatically extracts diagnostic IF–THEN rules from the dataset and applies score-based inference to predict diseases while providing a transparent reasoning path.

This demonstrates core concepts of:
- Rule-Based Artificial Intelligence
- Knowledge Extraction from Data
- Explainable AI (XAI)
- Score-based reasoning

---

## 🎯 Features
- Automatic rule extraction from real medical dataset
- Score-based rule matching
- Partial symptom matching
- Explainable reasoning trace
- Clean modular project structure

---

## 📂 Dataset
Source: Kaggle – Disease Symptom Prediction Dataset  

Steps to use dataset locally:

1. Download the dataset from Kaggle.
2. Place `Training.csv` inside the `data/` folder.
3. Rename it to:

disease_training.csv

yaml
Copy code

Note: The dataset is not included in this repository due to Kaggle licensing restrictions.

---

## 🛠 Tech Stack
- Python
- Pandas
- Rule-Based AI Logic
- Explainable AI Principles

---

## 📁 Project Structure

data/
└── disease_training.csv

src/
├── rule_generator.py
├── expert_system.py
└── main.py

README.md
requirements.txt
.gitignore

yaml
Copy code

---

## ⚙️ How It Works

1. Load medical symptom dataset.
2. Automatically detect the disease column.
3. Extract top frequent symptoms per disease.
4. Generate IF–THEN rules.
5. Accept user symptoms.
6. Score diseases based on symptom matches.
7. Display prediction and reasoning path.

---

## ▶️ Installation & Run

Install dependencies:

pip install -r requirements.txt

perl
Copy code

Run the system:

python src/main.py

yaml
Copy code

---

## 🧪 Example Output

Predicted Disease: Fungal infection

Reasoning Path:

Fungal infection: matched 3/4 symptoms

Drug Reaction: matched 2/5 symptoms

Chicken pox: matched 2/5 symptoms

yaml
Copy code

---

## 🧠 Key Concepts Demonstrated
- Knowledge-Based Systems
- Automated Rule Mining
- Partial Matching Inference
- Score-Based Decision Ranking
- Explainable AI

---

## 🚀 Future Improvements
- Add confidence percentage output
- Convert to web application (Streamlit)
- Compare with machine learning model
- Store rules in JSON format
- Add CLI interaction mode

---

## 👨‍💻 Author
Nalgar Ahmed Faheen  
Syntechxhub AI Projects
📄 requirements.txt
Create this file separately:

shell
Copy code
pandas>=1.5.0
