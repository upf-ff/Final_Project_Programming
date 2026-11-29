from random import Random

from final_project.host import Host
from final_project.place import Place


class City:
    def __init__(self, size, area_rates, *, seed=None):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.rng = Random(seed)

    def initialize(self):
        """Create every listing and its original host."""
        self.places = []

        for place_id in range(self.size ** 2):
            place = Place(place_id, place_id, self)
            self.places.append(place)

        for place in self.places:
            place.setup()

        self.hosts = []

        for place in self.places:
            host = Host(place.host_id, place, self)
            self.hosts.append(host)

    def execute_transactions(self, transactions):
        """Transfer money and ownership for each approved sale."""
        for transaction in transactions:
            buyer = self.hosts[transaction["buyer_id"]]
            seller = self.hosts[transaction["seller_id"]]
            place = self.places[transaction["place_id"]]
            bid_price = transaction["bid_price"]

            buyer.profits -= bid_price
            seller.profits += bid_price

            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id

            place.price[self.step] = bid_price
