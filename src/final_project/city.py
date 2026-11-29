from random import Random


class City:
    def __init__(self, size, area_rates, *, seed=None):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.rng = Random(seed)

    def initialize(self):
        """Create the listings and their original hosts."""
        raise NotImplementedError("City initialization is still pending.")