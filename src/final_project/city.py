from random import Random

import pandas as pd

from final_project.host import Host
from final_project.place import Place


class City:
    def __init__(self, size, area_rates, *, seed=None, bid_fraction=1.0):
            self.size = size
            self.area_rates = area_rates
            self.step = 0
            self.rng = Random(seed)
            self.bid_fraction = bid_fraction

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

    def approve_bids(self, bids):
        """Approve at most one purchase per buyer and one sale per listing."""
        if not bids:
            return []

        ordered_bids = pd.DataFrame(bids).sort_values(
            "spread", ascending=False, kind="stable"
        )

        transactions = []
        used_buyers = set()
        used_places = set()

        for bid in ordered_bids.to_dict("records"):
            buyer_id = bid["buyer_id"]
            place_id = bid["place_id"]

            if buyer_id in used_buyers or place_id in used_places:
                continue

            transactions.append(bid)
            used_buyers.add(buyer_id)
            used_places.add(place_id)

        return transactions

    def clear_market(self):
        """Collect bids, approve them, and execute the accepted sales."""
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids())

        transactions = self.approve_bids(bids)
        if transactions:
            self.execute_transactions(transactions)

        return transactions

    def iterate(self):
        """Advance one month and return its completed sales."""
        self.step += 1

        for place in self.places:
            place.update_occupancy()

        for host in self.hosts:
            host.update_profits()

        return self.clear_market()

               

                

