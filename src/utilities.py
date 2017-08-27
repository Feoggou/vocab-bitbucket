import os
from src import config


def get_vocab_words() -> list:
    return sorted([x.replace(".word", "") for x in os.listdir(config.OUTPUT_JSON_DIR) if x.endswith(".word")])
