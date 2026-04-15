import random
import os

os.makedirs("data", exist_ok=True)

subjects = [
    "Artificial intelligence",
    "Machine learning",
    "Deep learning",
    "Neural networks",
    "Natural language processing",
    "Computer vision",
    "AI systems",
    "Generative models"
]

actions = [
    "improves",
    "enhances",
    "transforms",
    "enables",
    "optimizes",
    "supports",
    "accelerates",
    "revolutionizes"
]

objects = [
    "decision making in industries",
    "data analysis and predictions",
    "automation and productivity",
    "user experience in applications",
    "business intelligence systems",
    "real time data processing",
    "predictive analytics capabilities",
    "scalable machine learning solutions"
]

extra_phrases = [
    "by leveraging large datasets",
    "through advanced algorithms",
    "using deep neural architectures",
    "with improved computational efficiency",
    "by integrating cloud technologies",
    "through continuous learning techniques"
]

output_file = "data/dataset.txt"

with open(output_file, "w", encoding="utf-8") as f:
    for _ in range(1200):
        sentence = f"{random.choice(subjects)} {random.choice(actions)} {random.choice(objects)} {random.choice(extra_phrases)}."
        f.write(sentence + "\n")

print("✅ Dataset generated at:", output_file)