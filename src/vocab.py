#!/usr/bin/python3

import sys

from src import config
from src.application import Application

sys.path.append(config.PROJECT_PATH)

input_text = input("vocab> ")
app = Application()

app.process(input_text)

print("Good bye!")
