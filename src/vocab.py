#!/usr/bin/python3

import sys

from src import config

sys.path.append(config.PROJECT_PATH)

input_text = input("vocab> ")

print("input given: ", input_text)
