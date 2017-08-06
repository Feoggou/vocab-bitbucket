from unittest.mock import MagicMock
from copy import deepcopy


class DeepCopyMock(MagicMock):
    def __call__(self, *args, **kwargs):
        args = deepcopy(args)
        kwargs = deepcopy(kwargs)
        return super(DeepCopyMock, self).__call__(*args, **kwargs)
