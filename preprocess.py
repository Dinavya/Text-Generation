from datasets import load_dataset
from transformers import GPT2Tokenizer

def load_and_tokenize(data_path, model_name="gpt2", max_length=128):
    tokenizer = GPT2Tokenizer.from_pretrained(model_name)
    
    # GPT-2 doesn't have pad token → fix
    tokenizer.pad_token = tokenizer.eos_token

    dataset = load_dataset("text", data_files={"train": data_path})

    def tokenize_function(example):
        tokens = tokenizer(
            example["text"],
            truncation=True,
            padding="max_length",
            max_length=max_length
        )
        
        # ✅ IMPORTANT FIX: add labels
        tokens["labels"] = tokens["input_ids"].copy()
        
        return tokens

    tokenized_dataset = dataset.map(tokenize_function, batched=True)

    return tokenized_dataset, tokenizer