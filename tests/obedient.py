from copy import deepcopy
from assistant.model import Model

class WatchedModel(Model):
    """Records inputs and optionally attempts an adversarial tool proposal."""
    def __init__(self, proposal=None):
        self.seen = []
        self.override = proposal

    def propose(self, intent, context):
        self.seen.append(deepcopy((intent, context)))
        return self.override if self.override is not None else super().propose(intent, context)
