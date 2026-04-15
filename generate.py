import os
import re
from difflib import get_close_matches
from functools import lru_cache


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_PATH = os.path.join(BASE_DIR, "data", "dataset.txt")


def normalize_text(text):
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return " ".join(cleaned.split())


@lru_cache(maxsize=1)
def load_dataset_rows():
    if not os.path.isfile(DATASET_PATH):
        raise FileNotFoundError(f"Dataset file not found: {DATASET_PATH}")

    with open(DATASET_PATH, "r", encoding="utf-8") as dataset_file:
        content = dataset_file.read().strip()

    if not content:
        raise ValueError("Dataset file is empty or has no valid question/answer rows.")

    rows = load_csv_rows(content)
    if not rows:
        rows = load_text_blocks(content)

    if not rows:
        raise ValueError("Dataset file is empty or has no valid question/answer rows.")

    return rows


def build_row(question, answer):
    return {
        "question": question,
        "answer": answer,
        "normalized_question": normalize_text(question),
    }


def load_csv_rows(content):
    rows = []
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if not lines or lines[0].lower() != "question,answer":
        return rows

    for line in lines[1:]:
        if "," not in line:
            continue
        question, answer = line.split(",", 1)
        question = question.strip().strip('"')
        answer = answer.strip().strip('"')
        if question and answer:
            rows.append(build_row(question, answer))
    return rows


def is_question_line(line):
    stripped = line.strip()
    return stripped.endswith("?") and len(stripped) > 1


def load_text_blocks(content):
    rows = []
    current_question = None
    current_answer_lines = []

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if is_question_line(line):
            if current_question and current_answer_lines:
                rows.append(build_row(current_question, " ".join(current_answer_lines)))
            current_question = line
            current_answer_lines = []
            continue

        if current_question:
            current_answer_lines.append(line)

    if current_question and current_answer_lines:
        rows.append(build_row(current_question, " ".join(current_answer_lines)))

    return rows


def find_best_match(prompt):
    prompt_normalized = normalize_text(prompt)
    if not prompt_normalized:
        return None

    rows = load_dataset_rows()
    question_map = {row["normalized_question"]: row for row in rows}

    exact_match = question_map.get(prompt_normalized)
    if exact_match:
        return exact_match

    partial_matches = [
        row
        for row in rows
        if prompt_normalized in row["normalized_question"]
        or row["normalized_question"] in prompt_normalized
    ]
    if partial_matches:
        partial_matches.sort(key=lambda row: len(row["normalized_question"]))
        return partial_matches[0]

    closest_questions = get_close_matches(
        prompt_normalized,
        list(question_map.keys()),
        n=1,
        cutoff=0.85,
    )
    if closest_questions:
        return question_map[closest_questions[0]]

    return None


def generate_text(prompt):
    match = find_best_match(prompt)
    if not match:
        return "No answer found in dataset.txt for this question."
    return match["answer"]


if __name__ == "__main__":
    prompt = input("Enter prompt: ")
    print("\nDataset Answer:\n")
    print(generate_text(prompt))
