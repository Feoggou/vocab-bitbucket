#!/usr/bin/env python3

import sys
import os
import readline
import atexit

from pathlib import Path

PROJECT_PATH = os.path.abspath(os.path.dirname(os.getcwd()))
sys.path.append(PROJECT_PATH)

from vocabulary import config

config.PROJECT_PATH = PROJECT_PATH
config.OUTPUT_JSON_DIR = os.path.join(PROJECT_PATH, "..", "vocab_files")

from vocabulary.application import Application
from vocabulary.errors import *


readline.parse_and_bind("tab: complete")
history_file = os.path.join(os.environ['HOME'], '.vocabhistory')

try:
    readline.read_history_file(history_file)
except IOError:
    pass

atexit.register(readline.write_history_file, history_file)

del history_file, readline

if __name__ != "__main__":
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
            if len(input_text.strip()):
                app.process(input_text)
        except WordNotFoundError as e:
            print("Sorry, word '{}' was not found. You should add it.".format(e.word_name))
        except CommandNotFoundError as e:
            print("Unknown command: '{}'.".format(e.cmd_name))

except KeyboardInterrupt:
    print("\n Application Canceled. It was a sad parting of ways :(")

except QuitException:
    print("\nBye-bye!")

