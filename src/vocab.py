#!/usr/bin/python3

import sys
import os

from src import config
from src.application import Application

sys.path.append(config.PROJECT_PATH)

############

if not os.path.exists(config.OUTPUT_JSON_DIR):
    os.mkdir(config.OUTPUT_JSON_DIR)

input_text = input("vocab> ")
app = Application()

app.process(input_text)

print("Good bye!")
