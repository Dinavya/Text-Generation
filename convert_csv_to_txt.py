import pandas as pd
import os

os.makedirs("data", exist_ok=True)

input_csv = "data/raw_dataset.csv"   # change filename if needed
output_txt = "data/dataset.txt"

df = pd.read_csv(input_csv)

# OPTION 1: If your CSV has a 'text' column (recommended)
if "text" in df.columns:
    lines = df["text"].dropna().astype(str)

# OPTION 2: Otherwise combine all columns
else:
    lines = df.astype(str).apply(lambda row: " ".join(row), axis=1)

with open(output_txt, "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line.strip() + "\n")

print("✅ CSV converted to TXT:", output_txt)
print("Total lines:", len(lines))