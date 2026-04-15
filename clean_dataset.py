import re

input_file = "data/dataset.txt"
output_file = "data/cleaned_dataset.txt"

def clean_text(text):
    # Remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)
    
    # Remove numbers
    text = re.sub(r"\d+", "", text)
    
    # Remove special characters (keep letters, spaces, and periods)
    text = re.sub(r"[^\w\s.]", "", text)
    
    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)
    
    return text.strip()

cleaned_lines = []

with open(input_file, "r", encoding="utf-8") as f:
    for line in f:
        line = clean_text(line)
        
        # Keep only meaningful sentences
        if len(line) > 40:
            cleaned_lines.append(line)

# Remove duplicates
cleaned_lines = list(set(cleaned_lines))

with open(output_file, "w", encoding="utf-8") as f:
    for line in cleaned_lines:
        f.write(line + "\n")

print(f"✅ Cleaned dataset saved to {output_file}")
print(f"Total lines after cleaning: {len(cleaned_lines)}")