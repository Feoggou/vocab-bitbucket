import os
import subprocess

from .. import config
from ..errors import *

from ..commands.command import Command


class VimCommand(Command):
    def __init__(self, obj: str, opts: dict=None):
        Command.__init__(self, obj, opts)

    def execute(self):
        file_name = self.object + ".word"
        full_file_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        if not os.path.exists(full_file_name):
            raise WordNotFoundError(self.object)

        subprocess.run(["vim", full_file_name])

        return None
