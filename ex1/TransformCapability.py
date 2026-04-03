from abc import ABC, abstractmethod

class TransformCapability(ABC):
    def __init__(self, state):
        self.state = state

    @abstractmethod
    def transform(self):
        pass

    @abstractmethod
    def revert(self):
        pass