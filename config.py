import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "models")


MODEL_NAME = "gpt2"
MAX_LENGTH = 128

TRAIN_BATCH_SIZE = 2
EPOCHS = 3
LEARNING_RATE = 5e-5

LOGGING_STEPS = 100
SAVE_STEPS = 500
