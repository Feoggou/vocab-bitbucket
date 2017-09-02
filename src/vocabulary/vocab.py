#!/usr/bin/env python3

import sys
import os
from pathlib import Path

from vocabulary import config
from vocabulary.application import Application
from vocabulary.errors import *

sys.path.append(config.PROJECT_PATH)

if __name__ != "__main__":
    print("name=", __name__)
    home_dir = Path.home()
    config.OUTPUT_JSON_DIR = os.path.join(home_dir, "vocab-files")
    if not os.path.exists(config.OUTPUT_JSON_DIR):
        os.makedirs(config.OUTPUT_JSON_DIR)

print("\nThe word definitions will be saved in the directory: \n", config.OUTPUT_JSON_DIR, "\n")

app = Application()

try:
    while True:
        try:
            input_text = input("vocab> ")
            app.process(input_text)
        except WordNotFoundError as e:
            print("Sorry, word '{}' was not found. You should add it.".format(e.word_name))
        except CommandNotFoundError as e:
            print("Unknown command: '{}'.".format(e.cmd_name))

except QuitException:
    print("\nBye-bye!")

